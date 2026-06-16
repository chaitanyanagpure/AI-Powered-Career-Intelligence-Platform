import uuid
import logging
import json
from typing import Dict, Any, List, Optional
from sqlmodel import Session, select

from app.models import User, Resume, CareerAssessment, SkillGap, Roadmap, AgentLog
from app.agents.agents import (
    CareerAdvisorAgent,
    ResumeAnalyzerAgent,
    SkillGapAgent,
    LearningRoadmapAgent,
    InterviewPrepAgent,
    JobMatchingAgent,
    CareerCoachAgent
)

logger = logging.getLogger("orchestrator")

class AgentOrchestrator:
    def __init__(self):
        self.advisor = CareerAdvisorAgent()
        self.analyzer = ResumeAnalyzerAgent()
        self.gap_analyzer = SkillGapAgent()
        self.roadmap_gen = LearningRoadmapAgent()
        self.interviewer = InterviewPrepAgent()
        self.matcher = JobMatchingAgent()
        self.coach = CareerCoachAgent()

    def _log_step(
        self, 
        session_id: str, 
        sender: str, 
        receiver: str, 
        action: str, 
        content: Any, 
        user_id: Optional[int], 
        db: Session
    ):
        """Log agent communication event to DB."""
        log_str = json.dumps(content) if isinstance(content, (dict, list)) else str(content)
        log_entry = AgentLog(
            user_id=user_id,
            session_id=session_id,
            sender_agent=sender,
            receiver_agent=receiver,
            action=action,
            log_content=log_str
        )
        db.add(log_entry)
        db.commit()
        logger.info(f"[{sender} -> {receiver}] {action}")

    def run_full_assessment(
        self, 
        user_id: int, 
        skills: List[str], 
        interests: List[str], 
        education: str, 
        goals: str,
        db: Session
    ) -> Dict[str, Any]:
        """Coordinate profile assessment -> advisor -> skill gap -> learning roadmap."""
        session_id = f"assess-{uuid.uuid4().hex[:8]}"
        
        # Fetch user
        user = db.get(User, user_id)
        if not user:
            raise ValueError("User not found")
            
        profile_data = {
            "skills": skills,
            "interests": interests,
            "education": education,
            "goals": goals,
            "target_role": user.target_role or "Software Engineer"
        }
        
        # 1. Trigger Career Advisor Agent
        self._log_step(
            session_id, "System", "CareerAdvisorAgent", 
            "Triggering Career Assessment", profile_data, user_id, db
        )
        advisor_results = self.advisor.analyze(profile_data)
        
        self._log_step(
            session_id, "CareerAdvisorAgent", "System", 
            "Assessment Complete", advisor_results, user_id, db
        )
        
        # Determine target role from recommendations if not set
        primary_role = user.target_role
        if not primary_role and advisor_results.get("recommended_roles"):
            primary_role = advisor_results["recommended_roles"][0]["role_name"]
            user.target_role = primary_role
            db.add(user)
            db.commit()
            
        role_to_check = primary_role or "Software Engineer"
        
        # Save Career Assessment Model
        assessment = CareerAssessment(
            user_id=user_id,
            skills=json.dumps(skills),
            interests=json.dumps(interests),
            education=education,
            goals=goals,
            results=json.dumps(advisor_results)
        )
        db.add(assessment)
        db.commit()
        
        # 2. Handover to Skill Gap Analysis Agent
        self._log_step(
            session_id, "CareerAdvisorAgent", "SkillGapAgent", 
            f"Analyzing Skill Gaps for role: {role_to_check}", 
            {"existing_skills": skills, "target_role": role_to_check}, 
            user_id, db
        )
        
        gap_results = self.gap_analyzer.analyze(skills, role_to_check)
        
        self._log_step(
            session_id, "SkillGapAgent", "CareerAdvisorAgent", 
            "Skill Gap Analysis Completed", gap_results, user_id, db
        )
        
        # Save Skill Gap Model
        skill_gap = SkillGap(
            user_id=user_id,
            target_role=role_to_check,
            missing_skills=json.dumps(gap_results.get("missing_skills", [])),
            existing_skills=json.dumps(gap_results.get("existing_skills", [])),
            priority_skills=json.dumps(gap_results.get("priority_skills", [])),
            gap_percentage=gap_results.get("gap_percentage", 0)
        )
        db.add(skill_gap)
        db.commit()
        
        # 3. Handover to Learning Roadmap Agent
        missing_skills = gap_results.get("missing_skills", [])
        self._log_step(
            session_id, "SkillGapAgent", "LearningRoadmapAgent", 
            "Generating Weekly 90-Day Learning Plan", 
            {"missing_skills": missing_skills, "target_role": role_to_check}, 
            user_id, db
        )
        
        roadmap_results = self.roadmap_gen.generate(missing_skills, role_to_check)
        
        self._log_step(
            session_id, "LearningRoadmapAgent", "System", 
            "Roadmap Generation Completed", roadmap_results, user_id, db
        )
        
        # Save Roadmap Model
        roadmap = Roadmap(
            user_id=user_id,
            target_role=role_to_check,
            plan_30_day=json.dumps(roadmap_results.get("plan_30_day", [])),
            plan_60_day=json.dumps(roadmap_results.get("plan_60_day", [])),
            plan_90_day=json.dumps(roadmap_results.get("plan_90_day", [])),
        )
        db.add(roadmap)
        db.commit()
        
        # Calculate dynamic scores for user dashboard
        # Skill score = 100 - gap_percentage
        skill_score = max(100 - gap_results.get("gap_percentage", 0), 10)
        # Career score is avg of role fit scores
        fit_scores = [r.get("fit_score", 50) for r in advisor_results.get("recommended_roles", [])]
        career_score = int(sum(fit_scores) / len(fit_scores)) if fit_scores else 60
        
        user.skill_score = skill_score
        user.career_score = career_score
        db.add(user)
        db.commit()
        
        return {
            "session_id": session_id,
            "advisor": advisor_results,
            "skill_gap": gap_results,
            "roadmap": roadmap_results,
            "scores": {
                "skill_score": skill_score,
                "career_score": career_score
            }
        }

    def run_resume_analysis(
        self, 
        user_id: int, 
        resume_text: str, 
        filename: str, 
        target_role: Optional[str],
        db: Session
    ) -> Dict[str, Any]:
        """Coordinate resume parsing -> resume analyzer agent -> job matching agent."""
        session_id = f"resume-{uuid.uuid4().hex[:8]}"
        
        user = db.get(User, user_id)
        if not user:
            raise ValueError("User not found")
            
        role = target_role or user.target_role or "Software Engineer"
        
        # 1. Trigger Resume Analyzer Agent
        self._log_step(
            session_id, "System", "ResumeAnalyzerAgent", 
            f"Analyzing resume file: {filename} for target role: {role}", 
            {"filename": filename, "target_role": role}, 
            user_id, db
        )
        
        analysis_results = self.analyzer.analyze(resume_text, role)
        
        self._log_step(
            session_id, "ResumeAnalyzerAgent", "System", 
            "Resume Analysis Completed", analysis_results, user_id, db
        )
        
        # 2. Handover to Job Matching Agent to assess compatibility
        self._log_step(
            session_id, "ResumeAnalyzerAgent", "JobMatchingAgent", 
            "Triggering job matching assessment", 
            {"target_role": role, "ats_score": analysis_results.get("ats_score", 0)}, 
            user_id, db
        )
        
        profile_context = {
            "skills": analysis_results.get("missing_keywords", []), # Just as a contextual parameter
            "resume_text_sample": resume_text[:1000] # Subsegment
        }
        match_results = self.matcher.match(profile_context, role)
        
        self._log_step(
            session_id, "JobMatchingAgent", "System", 
            "Job Match Analysis Completed", match_results, user_id, db
        )
        
        # Save Resume Model (including deep detailed_analysis if available)
        detailed_analysis_raw = analysis_results.get("detailed_analysis")
        resume = Resume(
            user_id=user_id,
            filename=filename,
            raw_text=resume_text,
            ats_score=analysis_results.get("ats_score", 0),
            quality_score=analysis_results.get("quality_score", 0),
            recommendations=json.dumps(analysis_results.get("recommendations", [])),
            missing_keywords=json.dumps(analysis_results.get("missing_keywords", [])),
            detailed_analysis=json.dumps(detailed_analysis_raw) if detailed_analysis_raw else None
        )
        db.add(resume)
        db.commit()
        
        # Update user's score metrics
        user.resume_score = analysis_results.get("ats_score", 0)
        db.add(user)
        db.commit()
        
        return {
            "session_id": session_id,
            "analysis": analysis_results,
            "matching": match_results,
            "resume_id": resume.id
        }

    def run_coach_chat(
        self,
        user_id: int,
        message: str,
        db: Session,
        history: Optional[List[Dict[str, str]]] = None,
        session_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """Process user message using the Career Coach agent."""
        if not session_id:
            session_id = f"chat-{uuid.uuid4().hex[:8]}"
        
        user = db.get(User, user_id)
        if not user:
            raise ValueError("User not found")
            
        # Compile contextual parameters from database if available
        # Find latest resume
        resume = db.exec(
            select(Resume).where(Resume.user_id == user_id).order_by(Resume.analyzed_at.desc())
        ).first()
        # Find latest skill gap
        skill_gap = db.exec(
            select(SkillGap).where(SkillGap.user_id == user_id).order_by(SkillGap.analyzed_at.desc())
        ).first()
        
        context = {
            "target_role": user.target_role or "Software Engineer",
            "experience_level": user.experience_level or "Entry Level",
            "resume_score": resume.ats_score if resume else 0,
            "skill_gap_percentage": skill_gap.gap_percentage if skill_gap else 0,
            "existing_skills": json.loads(skill_gap.existing_skills) if skill_gap else []
        }
        
        self._log_step(
            session_id, "System", "CareerCoachAgent", 
            "User message dispatched to Coach", {"message": message, "history": history}, user_id, db
        )
        
        coach_results = self.coach.chat(message, context, history)
        
        self._log_step(
            session_id, "CareerCoachAgent", "System", 
            "Coach response received", coach_results, user_id, db
        )
        
        return {
            "session_id": session_id,
            "response": coach_results.get("response", ""),
            "suggested_questions": coach_results.get("suggested_questions", []),
            "referenced_agents": coach_results.get("referenced_agents", [])
        }
