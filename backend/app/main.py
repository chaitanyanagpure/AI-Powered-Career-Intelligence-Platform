import os
import json
import logging
import uuid
from typing import List, Optional, Dict
from datetime import datetime, timedelta
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException, status, UploadFile, File, Form, Query, Request
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select

from app.database import init_db, get_session
from app.models import (
    User, UserCreate, UserLogin, UserResponse,
    Resume, CareerAssessment, SkillGap, Roadmap, MockInterview, AgentLog,
    ChatSession, ChatMessage, CareerSnapshot
)
from app.auth import (
    hash_password, verify_password, create_access_token,
    get_current_user, ACCESS_TOKEN_EXPIRE_MINUTES
)
from app.utils.parsers import parse_pdf, parse_docx
from app.agents.orchestrator import AgentOrchestrator

# Logger setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("main")

# Orchestrator instance
orchestrator = AgentOrchestrator()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup hook: initialize database
    init_db()
    yield
    # Shutdown hook

app = FastAPI(
    title="AI Career Intelligence Platform API",
    description="Multi-agent backend coordinating career intelligence processes.",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configurations
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In development, allow all. In production, restrict.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create static directory for uploaded avatars
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(os.path.dirname(BASE_DIR), "static")
os.makedirs(STATIC_DIR, exist_ok=True)
os.makedirs(os.path.join(STATIC_DIR, "avatars"), exist_ok=True)

# Mount static files
from fastapi.staticfiles import StaticFiles
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# ==========================================
# AUTHENTICATION ROUTERS
# ==========================================

@app.post("/api/auth/register", response_model=UserResponse)
def register_user(user_in: UserCreate, session: Session = Depends(get_session)):
    # Check if email exists
    statement = select(User).where(User.email == user_in.email)
    existing_user = session.exec(statement).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered."
        )
        
    hashed = hash_password(user_in.password)
    user = User(
        email=user_in.email,
        hashed_password=hashed,
        full_name=user_in.full_name
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

@app.post("/api/auth/login")
def login_user(user_in: UserLogin, session: Session = Depends(get_session)):
    statement = select(User).where(User.email == user_in.email)
    user = session.exec(statement).first()
    if not user or not verify_password(user_in.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password.",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


class GoogleAuthRequest(BaseModel):
    token: str

@app.post("/api/auth/google")
def google_auth(body: GoogleAuthRequest, session: Session = Depends(get_session)):
    """Verify a Google OAuth access token (from @react-oauth/google implicit flow)
    and create or link a user account, returning our own JWT.
    """
    import requests as http_requests

    info = None

    # Strategy 1: Treat token as an access token — call userinfo endpoint
    try:
        resp = http_requests.get(
            "https://www.googleapis.com/oauth2/v3/userinfo",
            headers={"Authorization": f"Bearer {body.token}"},
            timeout=10
        )
        if resp.status_code == 200:
            info = resp.json()
    except http_requests.exceptions.RequestException:
        pass

    # Strategy 2: Fallback — treat token as an ID token — call tokeninfo endpoint
    if not info:
        try:
            resp = http_requests.get(
                "https://oauth2.googleapis.com/tokeninfo",
                params={"id_token": body.token},
                timeout=10
            )
            if resp.status_code == 200:
                info = resp.json()
        except http_requests.exceptions.RequestException:
            pass

    if not info:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Google authentication failed. Could not verify your token. Please try again."
        )

    email = info.get("email")
    google_id = info.get("sub")
    full_name = info.get("name") or (email.split("@")[0] if email else "User")
    picture = info.get("picture")
    email_verified = info.get("email_verified")

    # userinfo returns boolean; tokeninfo returns string "true"
    if isinstance(email_verified, str):
        email_verified = email_verified.lower() == "true"

    if not email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Could not retrieve your email from Google. Ensure your Google account has a verified email."
        )

    if email_verified is False:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Your Google account email is not verified. Please verify it with Google first."
        )

    # Find existing user by email
    existing = session.exec(select(User).where(User.email == email)).first()

    if existing:
        # Link google_id if not already linked
        if not existing.google_id and google_id:
            existing.google_id = google_id
            existing.auth_provider = "google"
        # Update avatar from Google if user hasn't set a custom one
        if picture and existing.avatar and "/static/avatars/" not in existing.avatar:
            existing.avatar = picture
        session.add(existing)
        session.commit()
        session.refresh(existing)
        user = existing
    else:
        # Create brand new user from Google profile
        user = User(
            email=email,
            hashed_password="",
            full_name=full_name,
            avatar=picture or "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&q=80&w=200",
            auth_provider="google",
            google_id=google_id or "",
        )
        session.add(user)
        session.commit()
        session.refresh(user)

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}



@app.get("/api/auth/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user

@app.patch("/api/auth/profile", response_model=UserResponse)
def update_profile(
    target_role: Optional[str] = None,
    experience_level: Optional[str] = None,
    full_name: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    if target_role is not None:
        current_user.target_role = target_role
    if experience_level is not None:
        current_user.experience_level = experience_level
    if full_name is not None:
        current_user.full_name = full_name
        
    session.add(current_user)
    session.commit()
    session.refresh(current_user)
    return current_user


@app.post("/api/auth/avatar", response_model=UserResponse)
async def upload_avatar(
    request: Request,
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    import time
    allowed_extensions = {".jpg", ".jpeg", ".png", ".webp"}
    allowed_content_types = {"image/jpeg", "image/png", "image/webp"}

    if not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No file selected."
        )

    file_ext = os.path.splitext(file.filename)[1].lower()
    if file_ext not in allowed_extensions or file.content_type not in allowed_content_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid file type. Only JPG, JPEG, PNG, and WEBP images are allowed."
        )

    # Read file contents and validate file size (max 2MB)
    contents = await file.read()
    max_size = 2 * 1024 * 1024  # 2MB
    if len(contents) > max_size:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File size exceeds the 2MB limit."
        )

    # Create filename and save
    filename = f"avatar_{current_user.id}_{int(time.time())}{file_ext}"
    avatars_dir = os.path.join(STATIC_DIR, "avatars")
    filepath = os.path.join(avatars_dir, filename)

    # Remove old custom avatar file if exists
    if current_user.avatar and "/static/avatars/" in current_user.avatar:
        try:
            old_filename = current_user.avatar.split("/static/avatars/")[-1]
            old_filepath = os.path.join(avatars_dir, old_filename)
            if os.path.exists(old_filepath):
                os.remove(old_filepath)
        except Exception as e:
            logger.error(f"Error removing old avatar: {e}")

    try:
        with open(filepath, "wb") as f:
            f.write(contents)
    except Exception as e:
        logger.error(f"Error writing avatar file: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save avatar image."
        )

    # Update database
    base_url = str(request.base_url).rstrip('/')
    current_user.avatar = f"{base_url}/static/avatars/{filename}"
    session.add(current_user)
    session.commit()
    session.refresh(current_user)
    return current_user


@app.delete("/api/auth/avatar", response_model=UserResponse)
def remove_avatar(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    # If user has custom avatar, delete local file
    if current_user.avatar and "/static/avatars/" in current_user.avatar:
        try:
            filename = current_user.avatar.split("/static/avatars/")[-1]
            filepath = os.path.join(STATIC_DIR, "avatars", filename)
            if os.path.exists(filepath):
                os.remove(filepath)
        except Exception as e:
            logger.error(f"Error deleting avatar file: {e}")

    # Reset to default Unsplash avatar
    current_user.avatar = "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&q=80&w=200"
    session.add(current_user)
    session.commit()
    session.refresh(current_user)
    return current_user


# ==========================================
# RESUME ROUTERS
# ==========================================

@app.post("/api/resumes/upload")
async def upload_resume(
    file: UploadFile = File(...),
    target_role: Optional[str] = Form(None),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    contents = await file.read()
    filename = file.filename
    
    if filename.endswith(".pdf"):
        text = parse_pdf(contents)
    elif filename.endswith(".docx"):
        text = parse_docx(contents)
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unsupported file format. Please upload a PDF or DOCX file."
        )
        
    if not text.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The uploaded file appears to be empty or unreadable."
        )
        
    try:
        # Pass to multi-agent resume orchestrator
        results = orchestrator.run_resume_analysis(
            user_id=current_user.id,
            resume_text=text,
            filename=filename,
            target_role=target_role,
            db=session
        )
        return results
    except Exception as e:
        logger.error(f"Resume Analysis pipeline failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Resume analysis pipeline failed: {str(e)}"
        )

@app.get("/api/resumes/history")
def get_resume_history(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    statement = select(Resume).where(Resume.user_id == current_user.id).order_by(Resume.analyzed_at.desc())
    resumes = session.exec(statement).all()
    # Serialize JSON strings
    serialized = []
    for r in resumes:
        # Parse detailed_analysis if stored as JSON string
        detailed = None
        if hasattr(r, 'detailed_analysis') and r.detailed_analysis:
            try:
                detailed = json.loads(r.detailed_analysis) if isinstance(r.detailed_analysis, str) else r.detailed_analysis
            except Exception:
                detailed = None
        serialized.append({
            "id": r.id,
            "filename": r.filename,
            "ats_score": r.ats_score,
            "quality_score": r.quality_score,
            "analyzed_at": r.analyzed_at,
            "recommendations": json.loads(r.recommendations) if isinstance(r.recommendations, str) else r.recommendations,
            "missing_keywords": json.loads(r.missing_keywords) if isinstance(r.missing_keywords, str) else r.missing_keywords,
            "detailed_analysis": detailed,
        })
    return serialized

@app.get("/api/resumes/{resume_id}")
def get_resume_detail(
    resume_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    resume = session.get(Resume, resume_id)
    if not resume or resume.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Resume not found")
        
    detailed = None
    if hasattr(resume, 'detailed_analysis') and resume.detailed_analysis:
        try:
            detailed = json.loads(resume.detailed_analysis) if isinstance(resume.detailed_analysis, str) else resume.detailed_analysis
        except Exception:
            detailed = None

    return {
        "id": resume.id,
        "filename": resume.filename,
        "raw_text": resume.raw_text,
        "ats_score": resume.ats_score,
        "quality_score": resume.quality_score,
        "analyzed_at": resume.analyzed_at,
        "recommendations": json.loads(resume.recommendations),
        "missing_keywords": json.loads(resume.missing_keywords),
        "detailed_analysis": detailed
    }


# ==========================================
# CAREER ASSESSMENT & ROADMAP ROUTERS
# ==========================================

@app.post("/api/careers/assess")
def run_career_assessment(
    skills: List[str] = Query(..., description="List of current skills"),
    interests: List[str] = Query(..., description="List of interests"),
    education: str = Query(...),
    goals: str = Query(...),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    try:
        results = orchestrator.run_full_assessment(
            user_id=current_user.id,
            skills=skills,
            interests=interests,
            education=education,
            goals=goals,
            db=session
        )
        return results
    except Exception as e:
        logger.error(f"Career Assessment pipeline failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Career assessment pipeline failed: {str(e)}"
        )

@app.get("/api/careers/assessment-status")
def get_latest_assessment(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    assess = session.exec(
        select(CareerAssessment)
        .where(CareerAssessment.user_id == current_user.id)
        .order_by(CareerAssessment.assessed_at.desc())
    ).first()
    
    if not assess:
        return {"assessed": False}
        
    return {
        "assessed": True,
        "id": assess.id,
        "skills": json.loads(assess.skills),
        "interests": json.loads(assess.interests),
        "education": assess.education,
        "goals": assess.goals,
        "results": json.loads(assess.results),
        "assessed_at": assess.assessed_at
    }

@app.get("/api/careers/skill-gap")
def get_latest_skill_gap(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    gap = session.exec(
        select(SkillGap)
        .where(SkillGap.user_id == current_user.id)
        .order_by(SkillGap.analyzed_at.desc())
    ).first()
    
    if not gap:
        return {"exists": False}
        
    return {
        "exists": True,
        "id": gap.id,
        "target_role": gap.target_role,
        "missing_skills": json.loads(gap.missing_skills),
        "existing_skills": json.loads(gap.existing_skills),
        "priority_skills": json.loads(gap.priority_skills),
        "gap_percentage": gap.gap_percentage,
        "analyzed_at": gap.analyzed_at
    }

@app.get("/api/careers/roadmap")
def get_latest_roadmap(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    roadmap = session.exec(
        select(Roadmap)
        .where(Roadmap.user_id == current_user.id)
        .order_by(Roadmap.created_at.desc())
    ).first()
    
    if not roadmap:
        return {"exists": False}
        
    return {
        "exists": True,
        "id": roadmap.id,
        "target_role": roadmap.target_role,
        "plan_30_day": json.loads(roadmap.plan_30_day),
        "plan_60_day": json.loads(roadmap.plan_60_day),
        "plan_90_day": json.loads(roadmap.plan_90_day),
        "created_at": roadmap.created_at
    }


# ==========================================
# INTERVIEW SIMULATOR ROUTERS
# ==========================================

@app.get("/api/interviews/generate")
def generate_interview_session(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    role = current_user.target_role or "Software Engineer"
    exp = current_user.experience_level or "Entry Level"
    
    # Run interview agent questions generator
    questions_data = orchestrator.interviewer.generate_questions(role, exp)
    questions_list = questions_data.get("questions", [])
    
    interview = MockInterview(
        user_id=current_user.id,
        role=role,
        questions=json.dumps(questions_list)
    )
    session.add(interview)
    session.commit()
    session.refresh(interview)
    
    return {
        "interview_id": interview.id,
        "role": role,
        "questions": questions_list
    }

@app.post("/api/interviews/{interview_id}/submit")
def submit_answers(
    interview_id: int,
    answers: List[Dict[str, str]], # list of {"question_id": "1", "answer": "user text"}
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    interview = session.get(MockInterview, interview_id)
    if not interview or interview.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Interview session not found.")
        
    # Get standard questions list from database
    db_questions = json.loads(interview.questions)
    
    # Map questions and user answers together
    eval_payload = []
    for q in db_questions:
        q_id = q["id"]
        # Find user answer
        user_ans = ""
        for ans in answers:
            if int(ans.get("question_id", 0)) == q_id:
                user_ans = ans.get("answer", "")
                break
        eval_payload.append({
            "question_id": q_id,
            "question": q["question"],
            "answer": user_ans
        })
        
    # Evaluate answers using agent
    eval_results = orchestrator.interviewer.evaluate_answers(interview.role, eval_payload)
    
    # Update interview session record
    interview.answers = json.dumps(answers)
    interview.feedback = json.dumps(eval_results.get("feedbacks", []))
    interview.score = eval_results.get("overall_score", 0)
    session.add(interview)
    
    # Update user's mock readiness rating
    current_user.interview_score = eval_results.get("overall_score", 0)
    session.add(current_user)
    session.commit()
    
    return {
        "interview_id": interview.id,
        "overall_score": interview.score,
        "feedbacks": eval_results.get("feedbacks", []),
        "strengths": eval_results.get("strengths", []),
        "improvement_suggestions": eval_results.get("improvement_suggestions", [])
    }

@app.get("/api/interviews/history")
def get_interview_history(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    statement = select(MockInterview).where(MockInterview.user_id == current_user.id).order_by(MockInterview.created_at.desc())
    interviews = session.exec(statement).all()
    
    serialized = []
    for iv in interviews:
        serialized.append({
            "id": iv.id,
            "role": iv.role,
            "score": iv.score,
            "created_at": iv.created_at,
            "questions": json.loads(iv.questions),
            "answers": json.loads(iv.answers) if iv.answers else [],
            "feedback": json.loads(iv.feedback) if iv.feedback else []
        })
    return serialized


# ==========================================
# COACH CHAT ROUTERS
# ==========================================

# Helper for automatic title generation
def generate_chat_title(first_message: str) -> str:
    msg = first_message.strip()
    msg_lower = msg.lower()
    if "skill gap" in msg_lower:
        return "Skill Gap Analysis"
    elif "roadmap" in msg_lower:
        return "Learning Roadmap"
    elif "resume" in msg_lower or "cv" in msg_lower:
        return "Resume Review Session"
    elif "interview" in msg_lower or "practice" in msg_lower:
        return "Interview Preparation"
    elif "resource" in msg_lower or "course" in msg_lower:
        return "Learning Resources"
    else:
        words = msg.split()
        if len(words) > 5:
            return " ".join(words[:5]) + "..."
        return msg[:40]


@app.get("/api/chat/sessions")
def get_chat_sessions(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    statement = select(ChatSession).where(ChatSession.user_id == current_user.id).order_by(ChatSession.updated_at.desc())
    sessions = session.exec(statement).all()
    
    serialized = []
    for s in sessions:
        last_msg_stmt = select(ChatMessage).where(ChatMessage.session_id == s.id).order_by(ChatMessage.timestamp.desc()).limit(1)
        last_msg = session.exec(last_msg_stmt).first()
        
        all_msgs_stmt = select(ChatMessage).where(ChatMessage.session_id == s.id)
        all_msgs = session.exec(all_msgs_stmt).all()
        agents_used = set()
        for m in all_msgs:
            if m.agent_logs:
                try:
                    agents = json.loads(m.agent_logs)
                    if isinstance(agents, list):
                        for a in agents:
                            agents_used.add(a)
                except:
                    pass
                    
        serialized.append({
            "id": s.id,
            "title": s.title,
            "created_at": s.created_at,
            "updated_at": s.updated_at,
            "last_message_preview": last_msg.text[:60] + "..." if last_msg and len(last_msg.text) > 60 else (last_msg.text if last_msg else ""),
            "agents_used": list(agents_used)
        })
    return serialized


@app.post("/api/chat/sessions")
def create_chat_session(
    title: Optional[str] = Form(None),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    session_id = f"chat-{uuid.uuid4().hex[:8]}"
    db_session = ChatSession(
        id=session_id,
        user_id=current_user.id,
        title=title or "New Career Discussion",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    session.add(db_session)
    session.commit()
    session.refresh(db_session)
    return {
        "id": db_session.id,
        "title": db_session.title,
        "created_at": db_session.created_at,
        "updated_at": db_session.updated_at,
        "last_message_preview": "",
        "agents_used": []
    }


@app.get("/api/chat/sessions/{session_id}/messages")
def get_chat_session_messages(
    session_id: str,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    db_session = session.get(ChatSession, session_id)
    if not db_session or db_session.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Chat session not found")
        
    statement = select(ChatMessage).where(ChatMessage.session_id == session_id).order_by(ChatMessage.timestamp.asc())
    messages = session.exec(statement).all()
    
    serialized = []
    for m in messages:
        suggested = []
        if m.suggested_questions:
            try:
                suggested = json.loads(m.suggested_questions)
            except:
                pass
        
        agents = []
        if m.agent_logs:
            try:
                agents = json.loads(m.agent_logs)
            except:
                pass
                
        serialized.append({
            "sender": m.sender,
            "text": m.text,
            "suggestedQuestions": suggested,
            "referencedAgents": agents,
            "timestamp": m.timestamp
        })
    return serialized


@app.put("/api/chat/sessions/{session_id}")
def rename_chat_session(
    session_id: str,
    title: str = Form(...),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    db_session = session.get(ChatSession, session_id)
    if not db_session or db_session.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Chat session not found")
        
    db_session.title = title
    db_session.updated_at = datetime.utcnow()
    session.add(db_session)
    session.commit()
    session.refresh(db_session)
    return {
        "id": db_session.id,
        "title": db_session.title,
        "updated_at": db_session.updated_at
    }


@app.delete("/api/chat/sessions/{session_id}")
def delete_chat_session(
    session_id: str,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    db_session = session.get(ChatSession, session_id)
    if not db_session or db_session.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Chat session not found")
        
    statement = select(ChatMessage).where(ChatMessage.session_id == session_id)
    messages = session.exec(statement).all()
    for m in messages:
        session.delete(m)
        
    session.delete(db_session)
    session.commit()
    return {"success": True, "message": "Chat session and messages deleted successfully"}


@app.post("/api/chat/message")
def send_chat_message(
    message: str = Form(...),
    session_id: Optional[str] = Form(None),
    history: Optional[str] = Form(None),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    try:
        parsed_history = []
        if history:
            try:
                parsed_history = json.loads(history)
            except Exception as e:
                logger.error(f"Failed to parse chat history JSON: {e}")

        # Determine history context and session_id
        history_to_use = []
        if session_id:
            db_session = session.get(ChatSession, session_id)
            if not db_session or db_session.user_id != current_user.id:
                raise HTTPException(status_code=404, detail="Chat session not found")
            
            # Load messages from DB for history context
            hist_stmt = select(ChatMessage).where(ChatMessage.session_id == session_id).order_by(ChatMessage.timestamp.asc())
            hist_msgs = session.exec(hist_stmt).all()
            history_to_use = [{"sender": m.sender, "text": m.text} for m in hist_msgs][-10:]
        else:
            session_id = f"chat-{uuid.uuid4().hex[:8]}"
            db_session = ChatSession(
                id=session_id,
                user_id=current_user.id,
                title=generate_chat_title(message),
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            )
            session.add(db_session)
            session.commit()
            
            if parsed_history:
                history_to_use = parsed_history

        # Coordinate via coach chat handler
        results = orchestrator.run_coach_chat(
            user_id=current_user.id,
            message=message,
            db=session,
            history=history_to_use,
            session_id=session_id
        )

        # Get logs generated during this orchestrator turn
        log_stmt = select(AgentLog).where(AgentLog.session_id == session_id).order_by(AgentLog.timestamp.asc())
        turn_logs = session.exec(log_stmt).all()
        
        formatted_logs = []
        for tl in turn_logs:
            formatted_logs.append({
                "sender_agent": tl.sender_agent,
                "receiver_agent": tl.receiver_agent,
                "action": tl.action
            })

        # Save messages to database
        user_msg = ChatMessage(
            session_id=session_id,
            sender="user",
            text=message,
            timestamp=datetime.utcnow()
        )
        session.add(user_msg)

        coach_msg = ChatMessage(
            session_id=session_id,
            sender="coach",
            text=results.get("response", ""),
            suggested_questions=json.dumps(results.get("suggested_questions", [])),
            agent_logs=json.dumps(formatted_logs),
            timestamp=datetime.utcnow()
        )
        session.add(coach_msg)

        # Update session timestamp
        db_session = session.get(ChatSession, session_id)
        if db_session:
            db_session.updated_at = datetime.utcnow()
            session.add(db_session)
        session.commit()

        return {
            "session_id": session_id,
            "title": db_session.title if db_session else "Chat Session",
            "response": results.get("response", ""),
            "suggested_questions": results.get("suggested_questions", []),
            "referenced_agents": results.get("referenced_agents", [])
        }
    except HTTPException as he:
        raise he
    except Exception as e:
        logger.error(f"Coach Chat Agent failed: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Coach Chat Agent error: {str(e)}"
        )


# ==========================================
# SYSTEM AGENT LOGS MONITOR
# ==========================================

@app.get("/api/logs", response_model=List[AgentLog])
def get_agent_logs(
    session_id: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    statement = select(AgentLog).where(AgentLog.user_id == current_user.id)
    if session_id:
        statement = statement.where(AgentLog.session_id == session_id)
    statement = statement.order_by(AgentLog.timestamp.desc())
    
    logs = session.exec(statement).all()
    return logs


# ==========================================
# CAREER JOURNEY RESET & HISTORICAL TRACKING
# ==========================================

@app.post("/api/career/reset")
def reset_career_progress(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    try:
        # 1. Count current snapshots for journey numbering
        count_stmt = select(CareerSnapshot).where(CareerSnapshot.user_id == current_user.id)
        existing_snapshots = session.exec(count_stmt).all()
        journey_num = len(existing_snapshots) + 1
        journey_name = f"Career Journey #{journey_num}"
        
        # 2. Get active career resources to snapshot
        resume = session.exec(
            select(Resume).where(Resume.user_id == current_user.id).order_by(Resume.analyzed_at.desc())
        ).first()
        
        skill_gap = session.exec(
            select(SkillGap).where(SkillGap.user_id == current_user.id).order_by(SkillGap.analyzed_at.desc())
        ).first()
        
        roadmap = session.exec(
            select(Roadmap).where(Roadmap.user_id == current_user.id).order_by(Roadmap.created_at.desc())
        ).first()
        
        assessment = session.exec(
            select(CareerAssessment).where(CareerAssessment.user_id == current_user.id).order_by(CareerAssessment.assessed_at.desc())
        ).first()
        
        interviews = session.exec(
            select(MockInterview).where(MockInterview.user_id == current_user.id).order_by(MockInterview.created_at.desc())
        ).all()
        
        # 3. Create Career Journey Snapshot
        snapshot = CareerSnapshot(
            user_id=current_user.id,
            journey_name=journey_name,
            target_role=current_user.target_role,
            experience_level=current_user.experience_level,
            career_score=current_user.career_score,
            resume_score=current_user.resume_score,
            skill_score=current_user.skill_score,
            interview_score=current_user.interview_score,
            profile_data=json.dumps({
                "full_name": current_user.full_name,
                "email": current_user.email,
                "avatar": current_user.avatar
            }),
            resume_data=json.dumps({
                "filename": resume.filename,
                "ats_score": resume.ats_score,
                "quality_score": resume.quality_score,
                "recommendations": resume.recommendations,
                "missing_keywords": resume.missing_keywords,
                "detailed_analysis": resume.detailed_analysis,
                "analyzed_at": resume.analyzed_at.isoformat() if resume.analyzed_at else None
            }) if resume else "{}",
            skill_gap_data=json.dumps({
                "target_role": skill_gap.target_role,
                "missing_skills": skill_gap.missing_skills,
                "existing_skills": skill_gap.existing_skills,
                "priority_skills": skill_gap.priority_skills,
                "gap_percentage": skill_gap.gap_percentage,
                "analyzed_at": skill_gap.analyzed_at.isoformat() if skill_gap.analyzed_at else None
            }) if skill_gap else "{}",
            roadmap_data=json.dumps({
                "target_role": roadmap.target_role,
                "plan_30_day": roadmap.plan_30_day,
                "plan_60_day": roadmap.plan_60_day,
                "plan_90_day": roadmap.plan_90_day,
                "created_at": roadmap.created_at.isoformat() if roadmap.created_at else None
            }) if roadmap else "{}",
            assessment_data=json.dumps({
                "skills": assessment.skills,
                "interests": assessment.interests,
                "education": assessment.education,
                "goals": assessment.goals,
                "results": assessment.results,
                "assessed_at": assessment.assessed_at.isoformat() if assessment.assessed_at else None
            }) if assessment else "{}",
            interview_data=json.dumps([
                {
                    "role": i.role,
                    "questions": i.questions,
                    "answers": i.answers,
                    "feedback": i.feedback,
                    "score": i.score,
                    "created_at": i.created_at.isoformat() if i.created_at else None
                } for i in interviews
            ]),
            dashboard_metrics=json.dumps({
                "career_score": current_user.career_score,
                "resume_score": current_user.resume_score,
                "skill_score": current_user.skill_score,
                "interview_score": current_user.interview_score
            }),
            archived_at=datetime.utcnow()
        )
        session.add(snapshot)
        
        # 4. Clear active tables
        if resume:
            resumes_del = session.exec(select(Resume).where(Resume.user_id == current_user.id)).all()
            for r in resumes_del:
                session.delete(r)
        if skill_gap:
            gaps_del = session.exec(select(SkillGap).where(SkillGap.user_id == current_user.id)).all()
            for g in gaps_del:
                session.delete(g)
        if roadmap:
            roadmaps_del = session.exec(select(Roadmap).where(Roadmap.user_id == current_user.id)).all()
            for rm in roadmaps_del:
                session.delete(rm)
        if assessment:
            assessments_del = session.exec(select(CareerAssessment).where(CareerAssessment.user_id == current_user.id)).all()
            for a in assessments_del:
                session.delete(a)
        for i in interviews:
            session.delete(i)
            
        # 5. Reset User targets and scores
        current_user.target_role = None
        current_user.experience_level = None
        current_user.career_score = 0
        current_user.resume_score = 0
        current_user.skill_score = 0
        current_user.interview_score = 0
        session.add(current_user)
        
        session.commit()
        session.refresh(current_user)
        
        return {
            "success": True, 
            "message": f"Successfully reset career progress and archived workspace data under {journey_name}.",
            "user": current_user
        }
    except Exception as e:
        logger.error(f"Failed to reset career progress: {e}")
        session.rollback()
        raise HTTPException(status_code=500, detail=f"Reset progress failed: {str(e)}")

@app.get("/api/career/history")
def get_career_history(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    stmt = select(CareerSnapshot).where(CareerSnapshot.user_id == current_user.id).order_by(CareerSnapshot.archived_at.desc())
    snapshots = session.exec(stmt).all()
    return snapshots

@app.get("/api/career/history/{snapshot_id}")
def get_career_snapshot(
    snapshot_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    snapshot = session.get(CareerSnapshot, snapshot_id)
    if not snapshot or snapshot.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Career Snapshot not found")
    return snapshot

from fastapi.responses import Response
import csv
import io

@app.get("/api/career/history/{snapshot_id}/export")
def export_career_snapshot(
    snapshot_id: int,
    format: str = "json",  # "json" or "csv"
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    snapshot = session.get(CareerSnapshot, snapshot_id)
    if not snapshot or snapshot.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Career Snapshot not found")
        
    if format == "csv":
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["Career Snapshot Report", snapshot.journey_name])
        writer.writerow(["Archived Date", snapshot.archived_at.strftime("%Y-%m-%d %H:%M:%S")])
        writer.writerow([])
        writer.writerow(["Target Role", snapshot.target_role or "Not Set"])
        writer.writerow(["Experience Level", snapshot.experience_level or "Not Set"])
        writer.writerow([])
        writer.writerow(["Metrics", "Score"])
        writer.writerow(["Career Readiness Fit", f"{snapshot.career_score}%"])
        writer.writerow(["Resume ATS Score", f"{snapshot.resume_score}/100"])
        writer.writerow(["Skill Coverage", f"{snapshot.skill_score}%"])
        writer.writerow(["Interview Evaluation", f"{snapshot.interview_score}%"])
        writer.writerow([])
        
        try:
            gap_data = json.loads(snapshot.skill_gap_data)
            if gap_data:
                writer.writerow(["Verified Existing Skills", gap_data.get("existing_skills", "[]")])
                writer.writerow(["Identified Missing Skills", gap_data.get("missing_skills", "[]")])
        except Exception:
            pass
            
        csv_content = output.getvalue()
        output.close()
        
        filename = f"{snapshot.journey_name.lower().replace(' ', '_')}_report.csv"
        return Response(
            content=csv_content,
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )
    else:
        snapshot_dict = snapshot.dict()
        if "archived_at" in snapshot_dict and isinstance(snapshot_dict["archived_at"], datetime):
            snapshot_dict["archived_at"] = snapshot_dict["archived_at"].isoformat()
        for field in ["profile_data", "resume_data", "skill_gap_data", "roadmap_data", "assessment_data", "interview_data", "dashboard_metrics"]:
            try:
                snapshot_dict[field] = json.loads(snapshot_dict[field])
            except Exception:
                pass
        
        json_content = json.dumps(snapshot_dict, indent=2)
        filename = f"{snapshot.journey_name.lower().replace(' ', '_')}_report.json"
        return Response(
            content=json_content,
            media_type="application/json",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )

