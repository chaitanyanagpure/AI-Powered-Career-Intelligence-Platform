from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    hashed_password: str = Field(default="")
    auth_provider: str = Field(default="email")  # "email" | "google"
    google_id: Optional[str] = Field(default=None, index=True)
    full_name: str
    avatar: Optional[str] = "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&q=80&w=200"
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Career targets
    target_role: Optional[str] = None
    experience_level: Optional[str] = None # e.g. Entry, Mid, Senior
    
    # Scores (0-100)
    career_score: int = Field(default=0)
    resume_score: int = Field(default=0)
    skill_score: int = Field(default=0)
    interview_score: int = Field(default=0)

class UserCreate(SQLModel):
    email: str
    password: str
    full_name: str

class UserLogin(SQLModel):
    email: str
    password: str

class UserResponse(SQLModel):
    id: int
    email: str
    full_name: str
    avatar: Optional[str]
    target_role: Optional[str]
    experience_level: Optional[str]
    career_score: int
    resume_score: int
    skill_score: int
    interview_score: int
    auth_provider: str = "email"
    created_at: datetime

class Resume(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    filename: str
    raw_text: str
    ats_score: int = Field(default=0)
    quality_score: int = Field(default=0)
    recommendations: str = Field(default="[]")  # JSON string
    missing_keywords: str = Field(default="[]")  # JSON string
    detailed_analysis: str = Field(default="{}")  # Full structured JSON analysis report
    analyzed_at: datetime = Field(default_factory=datetime.utcnow)

class CareerAssessment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    skills: str = Field(default="[]")        # JSON string of current skills
    interests: str = Field(default="[]")     # JSON string of interests
    education: str = Field(default="")        # String description
    goals: str = Field(default="")            # String description
    results: str = Field(default="[]")        # JSON string: list of suggested roles and fit levels
    assessed_at: datetime = Field(default_factory=datetime.utcnow)

class SkillGap(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    target_role: str
    missing_skills: str = Field(default="[]")   # JSON string
    existing_skills: str = Field(default="[]")  # JSON string
    priority_skills: str = Field(default="[]")  # JSON string of skills to learn first
    gap_percentage: int = Field(default=0)
    analyzed_at: datetime = Field(default_factory=datetime.utcnow)

class Roadmap(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    target_role: str
    plan_30_day: str = Field(default="[]")  # JSON string of items
    plan_60_day: str = Field(default="[]")  # JSON string
    plan_90_day: str = Field(default="[]")  # JSON string
    created_at: datetime = Field(default_factory=datetime.utcnow)

class MockInterview(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    role: str
    questions: str = Field(default="[]")   # JSON string of questions
    answers: str = Field(default="[]")     # JSON string of user answers
    feedback: str = Field(default="[]")    # JSON string of feedback for each answer
    score: int = Field(default=0)
    created_at: datetime = Field(default_factory=datetime.utcnow)

class AgentLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: Optional[int] = Field(default=None, foreign_key="user.id", index=True, nullable=True)
    session_id: str = Field(index=True)
    sender_agent: str
    receiver_agent: str
    action: str
    log_content: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class ChatSession(SQLModel, table=True):
    id: str = Field(primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    title: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class ChatMessage(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    session_id: str = Field(foreign_key="chatsession.id", index=True)
    sender: str  # "user" or "coach"
    text: str
    suggested_questions: str = Field(default="[]")  # JSON list
    agent_logs: str = Field(default="[]")           # JSON list of AgentLog-like items
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class CareerSnapshot(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    journey_name: str
    target_role: Optional[str] = None
    experience_level: Optional[str] = None
    career_score: int = Field(default=0)
    resume_score: int = Field(default=0)
    skill_score: int = Field(default=0)
    interview_score: int = Field(default=0)
    profile_data: str = Field(default="{}")       # JSON string (name, email, avatar)
    resume_data: str = Field(default="{}")        # JSON string of latest resume record
    skill_gap_data: str = Field(default="{}")     # JSON string of latest skill gap record
    roadmap_data: str = Field(default="{}")       # JSON string of latest roadmap
    assessment_data: str = Field(default="{}")    # JSON string of latest assessment
    interview_data: str = Field(default="[]")     # JSON list of mock interview records
    dashboard_metrics: str = Field(default="{}")  # JSON string of summary metrics
    archived_at: datetime = Field(default_factory=datetime.utcnow)

