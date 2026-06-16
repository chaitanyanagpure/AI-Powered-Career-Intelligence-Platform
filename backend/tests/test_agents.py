import pytest
from app.agents.agents import (
    CareerAdvisorAgent,
    ResumeAnalyzerAgent,
    SkillGapAgent,
    LearningRoadmapAgent,
    InterviewPrepAgent
)

def test_career_advisor_agent():
    agent = CareerAdvisorAgent()
    profile = {
        "skills": ["Python", "Machine Learning"],
        "interests": ["Artificial Intelligence"],
        "education": "BS in CS",
        "goals": "Become an AI Engineer",
        "target_role": "AI Engineer"
    }
    
    result = agent.analyze(profile)
    assert "summary" in result
    assert "recommended_roles" in result
    assert len(result["recommended_roles"]) > 0
    assert result["recommended_roles"][0]["role_name"] == "AI Engineer"

def test_resume_analyzer_agent():
    agent = ResumeAnalyzerAgent()
    text = "John Doe. Senior Software Developer. Experience with Python, JavaScript, and Docker."
    
    result = agent.analyze(text, "Software Engineer")
    assert "ats_score" in result
    assert "quality_score" in result
    assert "strengths" in result
    assert "weaknesses" in result
    assert "recommendations" in result
    assert "missing_keywords" in result
    assert result["ats_score"] > 0

def test_skill_gap_agent():
    agent = SkillGapAgent()
    skills = ["Python", "SQL"]
    
    result = agent.analyze(skills, "AI Engineer")
    assert "missing_skills" in result
    assert "existing_skills" in result
    assert "priority_skills" in result
    assert "gap_percentage" in result

def test_roadmap_agent():
    agent = LearningRoadmapAgent()
    missing = ["PyTorch", "Docker"]
    
    result = agent.generate(missing, "AI Engineer")
    assert "plan_30_day" in result
    assert "plan_60_day" in result
    assert "plan_90_day" in result
    assert "milestones" in result
    assert len(result["plan_30_day"]) > 0

def test_interview_agent():
    agent = InterviewPrepAgent()
    questions_data = agent.generate_questions("AI Engineer", "Entry Level")
    
    assert "questions" in questions_data
    assert len(questions_data["questions"]) > 0
    assert questions_data["questions"][0]["type"] in ["Technical", "Behavioral", "HR"]
    
    # Test evaluation
    q_and_a = [
        {"question": "What is Python?", "answer": "Python is a programming language."}
    ]
    eval_data = agent.evaluate_answers("AI Engineer", q_and_a)
    assert "feedbacks" in eval_data
    assert "overall_score" in eval_data
