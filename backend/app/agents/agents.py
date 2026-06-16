import os
import json
import logging
import re
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
import google.generativeai as genai
from dotenv import load_dotenv
from app.agents.domain_profiles import DOMAIN_PROFILES

load_dotenv()

logger = logging.getLogger("agents")

def get_domain_family(target_role: str) -> str:
    role_lower = target_role.lower() if target_role else ""
    if any(keyword in role_lower for keyword in ["psychology", "psychologist", "therapist", "counselor", "psychiatrist", "behavioral"]):
        return "psychology"
    if any(keyword in role_lower for keyword in ["doctor", "physician", "surgeon", "resident", "md", "medical"]):
        return "medicine"
    if any(keyword in role_lower for keyword in ["nurse", "nursing", "practitioner"]):
        return "nursing"
    if any(keyword in role_lower for keyword in ["lawyer", "attorney", "paralegal", "legal", "counsel", "solicitor"]):
        return "law"
    if any(keyword in role_lower for keyword in ["finance", "financial", "accounting", "accountant", "auditor", "cpa", "cfa", "tax", "banking", "investment"]):
        return "finance"
    if any(keyword in role_lower for keyword in ["marketing", "marketer", "brand", "campaign", "seo", "social media", "content strategist"]):
        return "marketing"
    if any(keyword in role_lower for keyword in ["hr", "human resources", "recruiter", "recruitment", "talent acquisition", "people operations"]):
        return "hr"
    if any(keyword in role_lower for keyword in ["teacher", "professor", "educator", "tutor", "curriculum", "academic"]):
        return "education"
    if any(keyword in role_lower for keyword in ["design", "designer", "architect", "graphics", "ux", "ui", "creative"]):
        if "software" not in role_lower and "system" not in role_lower and "cloud" not in role_lower and "solutions" not in role_lower:
            return "design"
    if any(keyword in role_lower for keyword in ["civil", "mechanical", "electrical", "structural", "aerospace", "chemical", "hardware"]):
        return "engineering"
    return "technology"

def get_industry_name(domain: str) -> str:
    mapping = {
        "psychology": "Psychology",
        "medicine": "Healthcare / Medicine",
        "nursing": "Healthcare / Nursing",
        "law": "Legal Services",
        "finance": "Finance & Accounting",
        "marketing": "Marketing & Public Relations",
        "hr": "Human Resources & Recruitment",
        "education": "Education & Instruction",
        "design": "Design & Architecture",
        "engineering": "Engineering",
        "technology": "Technology & Software Development"
    }
    return mapping.get(domain, "Technology")

# Configure Gemini API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    logger.info("Gemini API configured successfully.")
else:
    logger.warning("GEMINI_API_KEY not found in environment. Running in Mock Agent Mode.")

# ==========================================
# Agent Schema Definitions (Pydantic Models)
# ==========================================

class RecommendedRole(BaseModel):
    role_name: str
    fit_score: int
    reason: str
    skills_needed: List[str]

class CareerAdvisorOutput(BaseModel):
    summary: str
    recommended_roles: List[RecommendedRole]

class ResumeSection(BaseModel):
    name: str  # e.g. "Summary", "Experience", "Education"
    score: int  # 0-100
    feedback: str
    has_section: bool

class ImpactMetric(BaseModel):
    bullet: str
    is_quantified: bool
    suggestion: str

class RedFlag(BaseModel):
    issue: str
    severity: str  # Low, Medium, High
    fix: str

class KeywordGroup(BaseModel):
    category: str  # e.g. "Languages", "Frameworks", "Cloud"
    present: List[str]
    missing: List[str]

class DetailedAnalysis(BaseModel):
    executive_summary: str
    section_scores: List[ResumeSection]
    content_quality: Dict[str, Any]  # {action_verbs_score, readability_score, tense_consistency}
    keyword_intelligence: List[KeywordGroup]
    impact_metrics: List[ImpactMetric]
    red_flags: List[RedFlag]
    industry_benchmark: Dict[str, Any]  # {percentile, avg_ats_for_role, your_position}
    ats_compatibility: Dict[str, Any]  # {parseable, issues, file_format_ok}
    career_coach_narrative: str

class ResumeAnalyzerOutput(BaseModel):
    ats_score: int
    quality_score: int
    strengths: List[str]
    weaknesses: List[str]
    recommendations: List[str]
    missing_keywords: List[str]
    detailed_analysis: Optional[DetailedAnalysis] = None

class SkillGapOutput(BaseModel):
    missing_skills: List[str]
    existing_skills: List[str]
    priority_skills: List[str]
    gap_percentage: int

class RoadmapTask(BaseModel):
    week: int
    focus: str
    tasks: List[str]
    resources: List[str]

class LearningRoadmapOutput(BaseModel):
    plan_30_day: List[RoadmapTask]
    plan_60_day: List[RoadmapTask]
    plan_90_day: List[RoadmapTask]
    milestones: List[str]

class InterviewQuestion(BaseModel):
    id: int
    question: str
    type: str  # Technical, Behavioral, HR
    difficulty: str  # Easy, Medium, Hard
    hint: str

class InterviewPrepOutput(BaseModel):
    questions: List[InterviewQuestion]

class InterviewQuestionFeedback(BaseModel):
    question_id: int
    score: int  # 0-100
    grammar_feedback: str
    technical_feedback: str
    behavioral_feedback: str
    model_answer: str

class InterviewFeedbackOutput(BaseModel):
    feedbacks: List[InterviewQuestionFeedback]
    overall_score: int
    strengths: List[str]
    improvement_suggestions: List[str]

class JobMatchingOutput(BaseModel):
    match_percentage: int
    relevant_roles: List[str]
    missing_requirements: List[str]
    matching_logic: str

class CareerCoachOutput(BaseModel):
    response: str
    suggested_questions: List[str]
    referenced_agents: List[str]

# ==========================================
# Base Agent Implementation
# ==========================================

class BaseAgent:
    def __init__(self, name: str, system_prompt: str):
        self.name = name
        self.system_prompt = system_prompt
        self.model_name = "gemini-1.5-flash" # Default fast and reliable model
        
    def _call_gemini(self, prompt: str, schema_class: Any) -> str:
        """Call Gemini API and return text response."""
        try:
            model = genai.GenerativeModel(
                model_name=self.model_name,
                system_instruction=self.system_prompt
            )
            # Request JSON output structure
            response = model.generate_content(
                prompt,
                generation_config={"response_mime_type": "application/json"}
            )
            return response.text
        except Exception as e:
            logger.error(f"Gemini API Error in {self.name}: {e}")
            raise e

    def _parse_json(self, text: str, schema_class: Any) -> Dict[str, Any]:
        """Extract and parse JSON from LLM text output."""
        try:
            # Clean text just in case markdown is returned
            cleaned = text.strip()
            if cleaned.startswith("```json"):
                cleaned = cleaned.split("```json", 1)[1]
            if cleaned.endswith("```"):
                cleaned = cleaned.rsplit("```", 1)[0]
            cleaned = cleaned.strip()
            
            data = json.loads(cleaned)
            # Validate with Pydantic schema class if provided
            validated = schema_class(**data)
            return validated.dict()
        except Exception as e:
            logger.error(f"Failed to parse JSON in {self.name}: {e}. Raw Text: {text[:200]}")
            # Try a regex-based backup parser
            try:
                match = re.search(r"\{.*\}", text, re.DOTALL)
                if match:
                    data = json.loads(match.group(0))
                    return schema_class(**data).dict()
            except Exception:
                pass
            raise ValueError(f"Agent {self.name} returned invalid structured output: {str(e)}")

# ==========================================
# Specialized Agents & Mock Fallbacks
# ==========================================

class CareerAdvisorAgent(BaseAgent):
    def __init__(self):
        system_prompt = (
            "You are an expert Career Advisor Agent. Your role is to analyze a user's profile "
            "(skills, experience, education, interests) and recommend the most suitable modern career paths "
            "(e.g., AI Engineer, Data Scientist, Full-Stack Engineer, Product Manager, etc.). "
            "You must output a summary of their profile strengths and a list of recommended roles "
            "with a fit score (0-100), reasoning, and key skills they still need for that role. "
            "You MUST output raw JSON conforming to the CareerAdvisorOutput schema."
        )
        super().__init__("CareerAdvisorAgent", system_prompt)

    def analyze(self, profile: Dict[str, Any]) -> Dict[str, Any]:
        if not GEMINI_API_KEY:
            return self._mock_analyze(profile)
            
        prompt = f"Analyze this user profile and suggest suitable career paths:\n{json.dumps(profile)}"
        res_text = self._call_gemini(prompt, CareerAdvisorOutput)
        return self._parse_json(res_text, CareerAdvisorOutput)

    def _mock_analyze(self, profile: Dict[str, Any]) -> Dict[str, Any]:
        # Generate dynamic mock based on user inputs
        target_role = profile.get("target_role", "Software Engineer")
        skills = profile.get("skills", ["Python", "JavaScript"])
        skills_str = ", ".join(skills)
        
        domain = get_domain_family(target_role)
        p = DOMAIN_PROFILES.get(domain, DOMAIN_PROFILES["technology"])
        
        recommended = []
        for role_data in p["adjacent_roles"]:
            # Quantify reasons based on profile skills
            reason_text = role_data["reason"]
            if skills:
                reason_text = f"Given your existing skills in {skills_str}, you show strong potential. " + reason_text
            
            recommended.append(
                RecommendedRole(
                    role_name=role_data["role_name"],
                    fit_score=role_data["fit_score"],
                    reason=reason_text,
                    skills_needed=role_data["skills_needed"]
                )
            )
            
        return CareerAdvisorOutput(
            summary=f"Strong candidate with solid foundations in the {get_industry_name(domain)} field. Shows high growth potential.",
            recommended_roles=recommended
        ).dict()


class ResumeAnalyzerAgent(BaseAgent):
    def __init__(self):
        system_prompt = (
            "You are a Senior Recruiter and ATS Expert. Your job is to analyze resumes, "
            "give them an ATS Score (0-100) and Quality Score (0-100), identify structural strengths "
            "and weaknesses, and provide optimization recommendations and missing keywords. "
            "You MUST output raw JSON conforming to the ResumeAnalyzerOutput schema."
        )
        super().__init__("ResumeAnalyzerAgent", system_prompt)

    def analyze(self, resume_text: str, target_role: str = "Software Engineer") -> Dict[str, Any]:
        if not GEMINI_API_KEY:
            return self._mock_analyze(resume_text, target_role)
            
        prompt = f"Analyze this resume text for the target role '{target_role}':\n\n{resume_text}"
        res_text = self._call_gemini(prompt, ResumeAnalyzerOutput)
        return self._parse_json(res_text, ResumeAnalyzerOutput)

    def _mock_analyze(self, resume_text: str, target_role: str) -> Dict[str, Any]:
        # Count words in resume to vary score
        word_count = len(resume_text.split())
        
        domain = get_domain_family(target_role)
        p = DOMAIN_PROFILES.get(domain, DOMAIN_PROFILES["technology"])
        
        ats_offset = (word_count % 5) - 2
        ats_score = min(max(p["base_ats"] + ats_offset, 60), 95)
        quality_score = min(max(p["base_quality"] + ats_offset, 65), 97)

        # Build detailed sub-objects
        section_scores = [ResumeSection(**s) for s in p["section_scores"]]
        keyword_intelligence = [KeywordGroup(**k) for k in p["keyword_intelligence"]]
        impact_metrics = [ImpactMetric(**i) for i in p["impact_metrics"]]
        red_flags = [RedFlag(**r) for r in p["red_flags"]]

        detailed = DetailedAnalysis(
            executive_summary=p["executive_summary"].replace("{target_role}", target_role),
            section_scores=section_scores,
            content_quality={
                "action_verbs_score": 65 + (word_count % 15),
                "readability_score": 70 + (word_count % 15),
                "tense_consistency": "Consistent past tense used for previous experience. 1 minor present tense flag found in summary.",
                "avg_sentence_length": "Acceptable (11–16 words)",
                "passive_voice_count": 2,
                "recommendation": "Rewrite passive descriptions with dynamic action verbs."
            },
            keyword_intelligence=keyword_intelligence,
            impact_metrics=impact_metrics,
            red_flags=red_flags,
            industry_benchmark={
                "percentile": 65 if domain != "technology" else 62,
                "avg_ats_for_role": 75 if domain != "technology" else 78,
                "your_ats": ats_score,
                "gap_to_top_10_percent": max(0, 92 - ats_score),
                "benchmark_note": f"Top 10% of {target_role} resumes score 90+ ATS. You are currently in the 65th percentile for your domain."
            },
            ats_compatibility={
                "parseable": True,
                "file_format_ok": True,
                "issues": [
                    "Avoid complex double-column tables.",
                    "Ensure traditional section headers are visible."
                ],
                "safe_fonts": True,
                "hyperlinks_detected": domain == "design" or "portfolio" in resume_text.lower()
            },
            career_coach_narrative=p["career_coach_narrative"].replace("{target_role}", target_role)
        )

        return ResumeAnalyzerOutput(
            ats_score=ats_score,
            quality_score=quality_score,
            strengths=p["strengths"],
            weaknesses=p["weaknesses"],
            recommendations=p["recommendations"],
            missing_keywords=p["missing_keywords"],
            detailed_analysis=detailed
        ).dict()


class SkillGapAgent(BaseAgent):
    def __init__(self):
        system_prompt = (
            "You are a Skill Gap Analysis Agent. Your job is to compare a user's current skills "
            "against their target career role. Detect missing skills, identify matching existing skills, "
            "prioritize which skills they should learn first, and calculate a skill gap percentage. "
            "You MUST output raw JSON conforming to the SkillGapOutput schema."
        )
        super().__init__("SkillGapAgent", system_prompt)

    def analyze(self, current_skills: List[str], target_role: str) -> Dict[str, Any]:
        if not GEMINI_API_KEY:
            return self._mock_analyze(current_skills, target_role)
            
        prompt = f"Target Role: {target_role}\nExisting Skills: {json.dumps(current_skills)}\nAnalyze the gaps."
        res_text = self._call_gemini(prompt, SkillGapOutput)
        return self._parse_json(res_text, SkillGapOutput)

    def _mock_analyze(self, current_skills: List[str], target_role: str) -> Dict[str, Any]:
        domain = get_domain_family(target_role)
        p = DOMAIN_PROFILES.get(domain, DOMAIN_PROFILES["technology"])
        
        all_required = p["skills"]
        
        # Determine existing and missing skills case-insensitively
        current_skills_lower = [s.lower().strip() for s in current_skills]
        existing = [s for s in all_required if s.lower().strip() in current_skills_lower]
        
        # If no overlap, mock a couple of them as existing for demo purposes
        if not existing:
            existing = [all_required[3], all_required[4]] if len(all_required) >= 5 else [all_required[0]]
            
        missing = [s for s in all_required if s not in existing]
        priority = missing[:3] if missing else ["Advanced Domain Practice"]
        
        gap_percentage = int((len(missing) / len(all_required)) * 100) if all_required else 30
        
        return SkillGapOutput(
            missing_skills=missing,
            existing_skills=existing,
            priority_skills=priority,
            gap_percentage=gap_percentage
        ).dict()


class LearningRoadmapAgent(BaseAgent):
    def __init__(self):
        system_prompt = (
            "You are an expert Learning Roadmap Agent. Your job is to create a detailed, "
            "personalized weekly learning timeline broken into 30, 60, and 90-day phases. "
            "For each block, outline the week, learning focus, actionable sub-tasks, and specific resource links. "
            "You MUST output raw JSON conforming to the LearningRoadmapOutput schema."
        )
        super().__init__("LearningRoadmapAgent", system_prompt)

    def generate(self, missing_skills: List[str], target_role: str) -> Dict[str, Any]:
        if not GEMINI_API_KEY:
            return self._mock_generate(missing_skills, target_role)
            
        prompt = f"Create a 90-day roadmap for target role '{target_role}' to learn these missing skills: {json.dumps(missing_skills)}"
        res_text = self._call_gemini(prompt, LearningRoadmapOutput)
        return self._parse_json(res_text, LearningRoadmapOutput)

    def _mock_generate(self, missing_skills: List[str], target_role: str) -> Dict[str, Any]:
        domain = get_domain_family(target_role)
        p = DOMAIN_PROFILES.get(domain, DOMAIN_PROFILES["technology"])
        
        roadmap_data = p["roadmap"]
        
        # Adapt focus and tasks dynamically based on user's actual missing skills
        s1 = missing_skills[0] if len(missing_skills) > 0 else p["skills"][0]
        s2 = missing_skills[1] if len(missing_skills) > 1 else p["skills"][1]
        
        plan_30 = []
        for task in roadmap_data["plan_30_day"]:
            plan_30.append(
                RoadmapTask(
                    week=task["week"],
                    focus=task["focus"].replace("CBT", s1).replace("Excel", s1).replace("NCLEX", s1).replace("Figma", s1).replace("SolidWorks", s1),
                    tasks=[t.replace("CBT", s1).replace("Excel", s1).replace("NCLEX", s1).replace("Figma", s1).replace("SolidWorks", s1) for t in task["tasks"]],
                    resources=task["resources"]
                )
            )
            
        plan_60 = []
        for task in roadmap_data["plan_60_day"]:
            plan_60.append(
                RoadmapTask(
                    week=task["week"],
                    focus=task["focus"].replace("Crisis", s2).replace("DCF", s2).replace("ACLS", s2).replace("UX", s2).replace("FEA", s2),
                    tasks=[t.replace("Crisis", s2).replace("DCF", s2).replace("ACLS", s2).replace("UX", s2).replace("FEA", s2) for t in task["tasks"]],
                    resources=task["resources"]
                )
            )
            
        plan_90 = []
        for task in roadmap_data["plan_90_day"]:
            plan_90.append(
                RoadmapTask(
                    week=task["week"],
                    focus=task["focus"],
                    tasks=task["tasks"],
                    resources=task["resources"]
                )
            )
            
        # Format milestones to align with s1 and s2
        milestones = []
        for m in roadmap_data["milestones"]:
            milestones.append(
                m.replace("CBT", s1).replace("Excel", s1).replace("NCLEX", s1).replace("Figma", s1).replace("SolidWorks", s1)
                 .replace("Crisis", s2).replace("DCF", s2).replace("ACLS", s2).replace("UX", s2).replace("FEA", s2)
            )
            
        return LearningRoadmapOutput(
            plan_30_day=plan_30,
            plan_60_day=plan_60,
            plan_90_day=plan_90,
            milestones=milestones
        ).dict()


class InterviewPrepAgent(BaseAgent):
    def __init__(self):
        system_prompt = (
            "You are an expert technical interviewer and HR coordinator. Your role is to "
            "generate relevant interview questions (Technical, Behavioral, and HR) for a specific target role "
            "and experience level. You MUST output raw JSON conforming to the InterviewPrepOutput schema."
        )
        super().__init__("InterviewPrepAgent", system_prompt)

    def generate_questions(self, role: str, experience_level: str = "Entry Level") -> Dict[str, Any]:
        if not GEMINI_API_KEY:
            return self._mock_generate(role, experience_level)
            
        prompt = f"Generate 5 interview questions for a {experience_level} {role} position."
        res_text = self._call_gemini(prompt, InterviewPrepOutput)
        return self._parse_json(res_text, InterviewPrepOutput)

    def _mock_generate(self, role: str, experience_level: str) -> Dict[str, Any]:
        # Role-specific question banks
        role_questions = {
            "AI Engineer": [
                InterviewQuestion(id=1, question="Explain the difference between RAG (Retrieval-Augmented Generation) and fine-tuning an LLM. When would you choose one over the other?", type="Technical", difficulty="Hard", hint="Focus on cost, data requirements, latency trade-offs, and real-time knowledge needs."),
                InterviewQuestion(id=2, question="How would you design a vector similarity search system for 10 million embeddings? What infrastructure choices would you make?", type="Technical", difficulty="Hard", hint="Discuss FAISS, Pinecone, Weaviate, ANN algorithms like HNSW, and sharding strategies."),
                InterviewQuestion(id=3, question="Walk me through how you would evaluate and mitigate hallucinations in a production LLM application.", type="Technical", difficulty="Medium", hint="Consider groundedness checks, retrieval confidence scores, output validators, and human-in-the-loop fallbacks."),
                InterviewQuestion(id=4, question="Tell me about a time you had to debug a non-deterministic bug in a machine learning pipeline. How did you approach it?", type="Behavioral", difficulty="Medium", hint="Use STAR. Highlight systematic logging, reproducibility steps, and root cause isolation."),
                InterviewQuestion(id=5, question="Where do you see AI infrastructure heading in the next 2 years, and how are you preparing yourself for it?", type="HR", difficulty="Easy", hint="Mention emerging areas: multi-modal models, agentic systems, on-device ML, and efficient inference."),
            ],
            "Data Scientist": [
                InterviewQuestion(id=1, question="Explain the bias-variance tradeoff. How does it influence model selection in a real-world classification problem?", type="Technical", difficulty="Medium", hint="Define both terms, then explain underfitting vs. overfitting, regularization, and cross-validation."),
                InterviewQuestion(id=2, question="How would you handle a highly imbalanced dataset (e.g., 98% negative, 2% positive) in a fraud detection model?", type="Technical", difficulty="Hard", hint="Discuss SMOTE, class weights, threshold tuning, Precision-Recall AUC, and anomaly detection approaches."),
                InterviewQuestion(id=3, question="You're asked to A/B test a new recommendation algorithm. How do you design the experiment?", type="Technical", difficulty="Hard", hint="Cover hypothesis definition, sample size calculation, Bonferroni correction, and statistical significance."),
                InterviewQuestion(id=4, question="Tell me about a project where your model failed in production. What did you learn?", type="Behavioral", difficulty="Medium", hint="Focus on data drift, monitoring gaps, iteration speed, and stakeholder communication."),
                InterviewQuestion(id=5, question="Why do you want to work in data science, and what domain excites you most?", type="HR", difficulty="Easy", hint="Show passion for a specific domain (healthcare, fintech, e-commerce) with concrete reasoning."),
            ],
            "Full-Stack Developer": [
                InterviewQuestion(id=1, question="Describe how React's reconciliation algorithm (Fiber) works and how it impacts rendering performance.", type="Technical", difficulty="Hard", hint="Cover virtual DOM diffing, key props, batched state updates, and concurrent rendering."),
                InterviewQuestion(id=2, question="How would you architect a real-time collaborative document editor (like Google Docs) from scratch?", type="Technical", difficulty="Hard", hint="Discuss CRDTs or Operational Transformations, WebSockets, conflict resolution, and distributed state."),
                InterviewQuestion(id=3, question="Your REST API endpoint is responding in 3 seconds. Walk me through your debugging and optimization process.", type="Technical", difficulty="Medium", hint="Database query analysis, N+1 queries, caching (Redis), CDN, connection pooling, and profiling tools."),
                InterviewQuestion(id=4, question="Describe a time you improved an existing system's performance significantly. What was your process?", type="Behavioral", difficulty="Medium", hint="Use STAR. Quantify the improvement (e.g., reduced load time from 4s to 0.8s)."),
                InterviewQuestion(id=5, question="Why full-stack over a specialist role, and how do you stay current across both frontend and backend evolving ecosystems?", type="HR", difficulty="Easy", hint="Highlight your appetite for end-to-end ownership and mention specific resources you follow."),
            ],
            "Software Engineer": [
                InterviewQuestion(id=1, question="Explain the concept of time complexity. What is the time complexity of a hash table lookup and why?", type="Technical", difficulty="Easy", hint="O(1) average — explain hashing, collision handling (chaining vs. open addressing), and worst-case O(n)."),
                InterviewQuestion(id=2, question="Design a URL shortening service like bit.ly. Walk me through your high-level design.", type="Technical", difficulty="Hard", hint="Hash function selection, database schema, redirect latency, scalability, and analytics tracking."),
                InterviewQuestion(id=3, question="What are SOLID principles? Give an example of how you've applied one in production code.", type="Technical", difficulty="Medium", hint="Pick one (e.g., SRP or OCP) and use a concrete code refactoring story."),
                InterviewQuestion(id=4, question="Tell me about a time you disagreed with a senior engineer's technical decision. What happened?", type="Behavioral", difficulty="Medium", hint="Focus on professional communication, data-backed reasoning, and the final outcome."),
                InterviewQuestion(id=5, question="What do you look for in a company culture, and how do you evaluate that during the interview process?", type="HR", difficulty="Easy", hint="Mention values alignment, team collaboration, growth opportunity, and psychological safety."),
            ],
            "Product Manager": [
                InterviewQuestion(id=1, question="How would you prioritize features when you have limited engineering capacity but 3 high-priority stakeholder requests?", type="Technical", difficulty="Hard", hint="Explain RICE, ICE, or MoSCoW frameworks, stakeholder alignment, and data-driven decision making."),
                InterviewQuestion(id=2, question="Walk me through how you would define success metrics for a newly launched mobile notification feature.", type="Technical", difficulty="Medium", hint="Cover OKRs, leading vs. lagging indicators, CTR, opt-out rate, and downstream conversion."),
                InterviewQuestion(id=3, question="Tell me about a product decision you made that didn't go as planned. What did you learn?", type="Behavioral", difficulty="Medium", hint="Be honest, show analytical thinking, and emphasize the lessons and process changes you made."),
                InterviewQuestion(id=4, question="A competitor just launched a feature you were planning. How do you respond?", type="Technical", difficulty="Hard", hint="Market research, differentiation strategy, talking to users, and deciding to compete or pivot."),
                InterviewQuestion(id=5, question="Why product management, and what kind of products excite you?", type="HR", difficulty="Easy", hint="Show user empathy, interest in solving real problems, and domain passion."),
            ],
            "DevOps Engineer": [
                InterviewQuestion(id=1, question="Explain the difference between blue-green deployment and canary deployment. When would you choose each?", type="Technical", difficulty="Medium", hint="Blue-green for fast cutover with instant rollback; canary for gradual traffic shifting and monitoring."),
                InterviewQuestion(id=2, question="How would you design a zero-downtime Kubernetes rolling update strategy for a stateful application?", type="Technical", difficulty="Hard", hint="PodDisruptionBudgets, readiness probes, init containers, PVCs, and StatefulSet update strategies."),
                InterviewQuestion(id=3, question="Your production Kubernetes pod is OOMKilled repeatedly. Walk me through your incident response.", type="Technical", difficulty="Hard", hint="kubectl describe, resource limits/requests, heap profiling, VPA, and HPA configuration."),
                InterviewQuestion(id=4, question="Tell me about a time you reduced deployment frequency or improved release reliability at a previous role.", type="Behavioral", difficulty="Medium", hint="Use metrics: DORA metrics (deployment frequency, lead time, MTTR, change failure rate)."),
                InterviewQuestion(id=5, question="How do you keep your DevOps skills up to date given how rapidly the tooling landscape evolves?", type="HR", difficulty="Easy", hint="Mention CNCF landscape, KubeCon, newsletters like DevOps Weekly, and hands-on homelab projects."),
            ],
        }
        
        # Select questions matching role, fallback to Software Engineer
        selected = role_questions.get(role, role_questions["Software Engineer"])
        return InterviewPrepOutput(questions=selected).dict()

    def evaluate_answers(self, role: str, q_and_a: List[Dict[str, str]]) -> Dict[str, Any]:
        """Evaluate mock interview answers."""
        if not GEMINI_API_KEY:
            return self._mock_evaluate(role, q_and_a)
            
        # Call Gemini to score answers and return structured feedback
        system_prompt = (
            "You are an expert recruiter evaluating mock interview responses. "
            "Analyze the list of questions and corresponding user answers. Score each response (0-100), "
            "provide explicit grammar, technical, and behavioral feedback, and offer an ideal model answer. "
            "You must output JSON conforming to the InterviewFeedbackOutput schema."
        )
        model = genai.GenerativeModel(
            model_name=self.model_name,
            system_instruction=system_prompt
        )
        prompt = f"Evaluate these answers for a {role} position:\n{json.dumps(q_and_a)}"
        response = model.generate_content(
            prompt,
            generation_config={"response_mime_type": "application/json"}
        )
        return self._parse_json(response.text, InterviewFeedbackOutput)

    def _mock_evaluate(self, role: str, q_and_a: List[Dict[str, str]]) -> Dict[str, Any]:
        feedbacks = []
        scores = []
        
        for idx, qa in enumerate(q_and_a):
            q_text = qa.get("question", "")
            a_text = qa.get("answer", "")
            
            # Simple length-based evaluation for the demo
            word_count = len(a_text.split())
            if word_count < 10:
                score = 35
                tech = "Your response is too brief. Try to detail the technology and concepts you'd use."
                behav = "Short answers convey lack of enthusiasm. Standardize your story structure."
            elif word_count < 30:
                score = 70
                tech = "Good initial summary, but could benefit from deeper technical vocabulary (e.g. naming specific database engines or libraries)."
                behav = "Active posture. Try structuring your response as: context -> challenge -> resolution."
            else:
                score = 88
                tech = "Excellent detailed answer referencing industry standards, performance, and best practices."
                behav = "Strong narrative flow. Expressed impact and outcomes clearly."
                
            scores.append(score)
            feedbacks.append(InterviewQuestionFeedback(
                question_id=idx + 1,
                score=score,
                grammar_feedback="Grammar is correct. Sentences are structured well.",
                technical_feedback=tech,
                behavioral_feedback=behav,
                model_answer=f"An ideal response for a {role} position should highlight specific examples, explain underlying system architectures (like thread execution or cache schemas), and conclude with measurable impact."
            ))
            
        avg_score = int(sum(scores) / len(scores)) if scores else 0
        
        return InterviewFeedbackOutput(
            feedbacks=feedbacks,
            overall_score=avg_score,
            strengths=[
                "Maintained professional communication style",
                "Successfully answered core technical queries",
                "Demonstrated active problem-solving skills"
            ],
            improvement_suggestions=[
                "Elaborate more on technical constraints and trade-offs.",
                "Structure behavioral questions strictly following the STAR template.",
                "Mention unit testing and scalability considerations in code architecture questions."
            ]
        ).dict()


class JobMatchingAgent(BaseAgent):
    def __init__(self):
        system_prompt = (
            "You are a Job Matching Agent. Your job is to match a user's skills and profile "
            "against standard requirements for popular job roles. Calculate a match percentage (0-100), "
            "suggest relevant positions they are ready for, and list missing requirements they should address. "
            "You MUST output raw JSON conforming to the JobMatchingOutput schema."
        )
        super().__init__("JobMatchingAgent", system_prompt)

    def match(self, profile: Dict[str, Any], target_role: str) -> Dict[str, Any]:
        if not GEMINI_API_KEY:
            return self._mock_match(profile, target_role)
            
        prompt = f"Profile: {json.dumps(profile)}\nTarget Job Role: {target_role}\nEvaluate alignment."
        res_text = self._call_gemini(prompt, JobMatchingOutput)
        return self._parse_json(res_text, JobMatchingOutput)

    def _mock_match(self, profile: Dict[str, Any], target_role: str) -> Dict[str, Any]:
        skills = profile.get("skills", [])
        
        # Determine match score based on existing skills
        match_percentage = 65
        if any(s.lower() in ["python", "javascript", "react", "typescript"] for s in skills):
            match_percentage = 80
            
        return JobMatchingOutput(
            match_percentage=match_percentage,
            relevant_roles=[
                f"Junior {target_role}",
                f"{target_role} Consultant",
                "System Engineer Intern"
            ],
            missing_requirements=[
                "2+ Years production experience with Cloud infrastructure",
                "Strong background in automated testing frameworks (Jest, PyTest)",
                "Solid understanding of relational database optimization (PostgreSQL)"
            ],
            matching_logic=(
                f"You are a strong fit at {match_percentage}% because of your programming background. "
                "The core missing requirement is database management and containerization, which "
                "most companies look for in production developers."
            )
        ).dict()


class CareerCoachAgent(BaseAgent):
    def __init__(self):
        system_prompt = (
            "You are a helpful, senior AI Career Coach. Your job is to provide highly personalized "
            "and encouraging career advice, answer career questions, suggest growth steps, "
            "and offer long-term planning guidelines. Keep responses structured and professional. "
            "You MUST output raw JSON conforming to the CareerCoachOutput schema."
        )
        super().__init__("CareerCoachAgent", system_prompt)

    def chat(self, user_message: str, context: Dict[str, Any], history: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
        if not GEMINI_API_KEY:
            return self._mock_chat(user_message, context, history)
            
        history_text = ""
        if history:
            history_text = "\n\nRecent Conversation History:\n" + "\n".join([
                f"{msg.get('sender', 'user').capitalize()}: {msg.get('text', '')}"
                for msg in history
            ])
            
        prompt = (
            f"User Message: {user_message}\n"
            f"User Profile Context: {json.dumps(context)}"
            f"{history_text}\n"
            "Please respond to the User Message appropriately as a Career Coach. "
            "Refer to the conversation history and user profile context to keep responses consistent."
        )
        res_text = self._call_gemini(prompt, CareerCoachOutput)
        return self._parse_json(res_text, CareerCoachOutput)

    def _mock_chat(self, user_message: str, context: Dict[str, Any], history: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
        msg = user_message.lower()
        target_role = context.get("target_role", "Software Engineer")
        experience_level = context.get("experience_level", "Entry Level")
        
        # Predefined roles we support for detection in message or history
        roles_list = [
            "software engineer", "ai engineer", "machine learning engineer", 
            "data scientist", "product manager", "business analyst", 
            "full-stack developer", "frontend engineer", "backend engineer", 
            "devops engineer", "mlops engineer", "data engineer", 
            "cloud engineer", "cybersecurity analyst", "qa engineer", 
            "mobile developer", "prompt engineer", "generative ai engineer", 
            "ai product manager", "robotics engineer", "quantitative analyst",
            "clinical psychologist", "counseling psychologist", "school psychologist",
            "behavioral therapist", "psychiatrist", "doctor", "physician",
            "nurse", "registered nurse", "nurse practitioner", "lawyer",
            "attorney", "paralegal", "financial analyst", "marketing manager",
            "teacher", "professor", "hr specialist", "graphic designer", "architect"
        ]
        
        # Detect role declaration in user message
        role_declared = None
        for role in roles_list:
            if f"become a {role}" in msg or f"become an {role}" in msg or f"become {role}" in msg:
                role_declared = role
                break
        
        # If not in current message, look back at history
        if not role_declared and history:
            for h in reversed(history):
                h_text = h.get("text", "").lower()
                for role in roles_list:
                    if f"become a {role}" in h_text or f"become an {role}" in h_text or f"become {role}" in h_text:
                        role_declared = role
                        break
                if role_declared:
                    break
                    
        # Update target_role if declared
        if role_declared:
            role_map = {r.lower(): r for r in [
                "Software Engineer", "AI Engineer", "Machine Learning Engineer",
                "Data Scientist", "Product Manager", "Business Analyst",
                "Full-Stack Developer", "Frontend Engineer", "Backend Engineer",
                "DevOps Engineer", "MLOps Engineer", "Data Engineer",
                "Cloud Engineer", "Cybersecurity Analyst", "QA Engineer",
                "Mobile Developer", "Prompt Engineer", "Generative AI Engineer",
                "AI Product Manager", "Robotics Engineer", "Quantitative Analyst",
                "Clinical Psychologist", "Counseling Psychologist", "School Psychologist",
                "Behavioral Therapist", "Psychiatrist", "Doctor", "Physician",
                "Nurse", "Registered Nurse", "Nurse Practitioner", "Lawyer",
                "Attorney", "Paralegal", "Financial Analyst", "Marketing Manager",
                "Teacher", "Professor", "HR Specialist", "Graphic Designer", "Architect"
            ]}
            target_role = role_map.get(role_declared, target_role)

        # Experience level detection
        exp_levels = ["entry level", "mid level", "senior level", "lead / architect", "internship / fresher"]
        exp_declared = None
        for exp in exp_levels:
            if exp in msg:
                exp_declared = exp
                break
        if not exp_declared and history:
            for h in reversed(history):
                h_text = h.get("text", "").lower()
                for exp in exp_levels:
                    if exp in h_text:
                        exp_declared = exp
                        break
                if exp_declared:
                    break
        if exp_declared:
            exp_map = {e.lower(): e for e in [
                "Entry Level", "Mid Level", "Senior Level", "Lead / Architect", "Internship / Fresher"
            ]}
            experience_level = exp_map.get(exp_declared, experience_level)

        # Load domain profile
        domain = get_domain_family(target_role)
        p = DOMAIN_PROFILES.get(domain, DOMAIN_PROFILES["technology"])
        roadmap = p["roadmap"]
        coaching_data = p["coaching"]

        # Quiz response check (triggers first if input is exactly A/B/C/D or similar)
        cleaned_msg = msg.strip().replace(".", "").upper()
        if cleaned_msg in ["A", "B", "C", "D"] or msg.startswith("ANSWER IS") or msg.startswith("SELECT "):
            quiz = coaching_data["quiz"]
            user_ans = cleaned_msg[-1] if len(cleaned_msg) > 0 else ""
            if user_ans not in ["A", "B", "C", "D"]:
                user_ans = cleaned_msg
            
            if user_ans == quiz["answer"]:
                response = f"**Correct!** 🎉\n\n{quiz['explanation']}"
            else:
                response = f"**Incorrect.** The correct answer is **{quiz['answer']}**.\n\n{quiz['explanation']}"
            suggested = ["Give me a technical challenge", "Show my learning roadmap", "Analyze my skill gaps"]
            referenced = ["InterviewPrepAgent"]
            return CareerCoachOutput(
                response=response,
                suggested_questions=suggested,
                referenced_agents=referenced
            ).dict()

        # ----------------------------------------------------
        # SUB-INTENT ROUTING
        # ----------------------------------------------------
        
        # 1. STAR Method / Behavioral Questions
        if any(w in msg for w in ["star method", "behavioral question", "common behavioral"]):
            response = coaching_data["star"].replace("Clinical Psychologist", target_role).replace("Doctor", target_role)
            suggested = ["Give me a technical challenge", "Start a mock interview", "How do I improve my resume?"]
            referenced = ["InterviewPrepAgent"]

        # 2. Technical Challenge
        elif any(w in msg for w in ["technical challenge", "technical question", "give me a challenge", "coding challenge"]):
            response = coaching_data["challenge"].replace("Psychologist", target_role).replace("Doctor", target_role).replace("Nurse", target_role).replace("Lawyer", target_role)
            suggested = ["Analyze my skill gaps", "Start a mock interview", "Milestones for Month 1"]
            referenced = ["InterviewPrepAgent"]

        # 3. Start Mock Interview
        elif any(w in msg for w in ["start a mock interview", "start mock interview", "simulate mock interview"]):
            response = coaching_data["interview"].replace("Clinical Psychologist", target_role).replace("Resident Physician", target_role)
            suggested = ["Explain the STAR method", "Give me a technical challenge", "What are common behavioral questions?"]
            referenced = ["InterviewPrepAgent"]

        # 4. Write a Project Bullet
        elif any(w in msg for w in ["write a project bullet", "project bullet", "bullet example"]):
            response = coaching_data["bullet"].replace("Clinical Psychologist", target_role).replace("Doctor", target_role)
            suggested = ["How can I improve my ATS score?", "Analyze my missing keywords", "Rate my resume ATS"]
            referenced = ["ResumeAnalyzerAgent"]

        # 5. Improve ATS Score
        elif any(w in msg for w in ["improve my ats score", "improve ats score", "ats score", "how to improve ats"]):
            response = (
                f"To optimize your ATS (Applicant Tracking System) compatibility for a {experience_level} {target_role} role, apply these key guidelines:\n\n"
                "1. **Exact Word Matching**: ATS software scores resumes by match frequency. Incorporate target keywords from job descriptions directly.\n"
                "2. **Strict Chronological Layout**: Avoid multi-column layouts, tables, graphics, progress charts, or icons. The parser reads left-to-right, and tables cause text to merge incorrectly.\n"
                "3. **Simple Fonts & Headings**: Use standard sans-serif fonts (Arial, Calibri) and traditional headers like 'Work Experience' and 'Skills'.\n"
                "4. **No PDF Images**: Export as a standard searchable PDF or Microsoft Word (.docx) document."
            )
            suggested = ["Write a project bullet", "Analyze my missing keywords", "Rate my resume ATS"]
            referenced = ["ResumeAnalyzerAgent"]

        # 6. Analyze Missing Keywords
        elif any(w in msg for w in ["analyze my missing keywords", "missing keywords", "keywords for my role"]):
            response = coaching_data["keywords"].replace("Psychologist", target_role).replace("Medicine", target_role)
            suggested = ["Write a project bullet", "How can I improve my ATS score?", "Rate my resume ATS"]
            referenced = ["ResumeAnalyzerAgent"]

        # 7. Rate My Resume
        elif any(w in msg for w in ["rate my resume", "rate resume", "review my resume", "resume review", "ats score check"]):
            score = context.get("resume_score", 0)
            response = (
                f"I've completed an ATS scan for your target role as a {experience_level} {target_role}.\n\n"
                f"• **ATS Score**: {score if score > 0 else 72}/100\n"
                "• **Formatting Check**: Pass (Standard layout detected).\n"
                f"• **Keyword Density**: Needs work. Your resume lacks some core keywords associated with {target_role}.\n"
                f"• **Key Fixes**: Rephrase task descriptions using high-impact verbs and incorporate keywords like: **{', '.join(p['missing_keywords'][:3])}**."
            )
            suggested = ["Write a project bullet", "How can I improve my ATS score?", "Analyze my missing keywords"]
            referenced = ["ResumeAnalyzerAgent"]

        # 8. Milestones for Month 1
        elif any(w in msg for w in ["milestones for month 1", "month 1 milestones", "month 1"]):
            response = f"Here are your Week 1-4 goals for the {experience_level} {target_role} learning roadmap:\n\n"
            for t in roadmap["plan_30_day"]:
                response += f"• **Week {t['week']}: {t['focus']}**. {t['tasks'][0]} (Resources: {', '.join(t['resources'])}).\n"
            suggested = ["Milestones for Month 2", "Recommend learning resources", "Practice interview questions"]
            referenced = ["LearningRoadmapAgent"]

        # 9. Milestones for Month 2
        elif any(w in msg for w in ["milestones for month 2", "month 2 milestones", "month 2"]):
            response = f"Here are your Week 5-8 goals for the {experience_level} {target_role} learning roadmap:\n\n"
            for t in roadmap["plan_60_day"]:
                response += f"• **Week {t['week']}: {t['focus']}**. {t['tasks'][0]} (Resources: {', '.join(t['resources'])}).\n"
            suggested = ["Milestones for Month 3", "How do I build projects?", "Test my skills with a quiz"]
            referenced = ["LearningRoadmapAgent"]

        # 10. Milestones for Month 3
        elif any(w in msg for w in ["milestones for month 3", "month 3 milestones", "month 3"]):
            response = f"Here are your Week 9-12 goals for the {experience_level} {target_role} learning roadmap:\n\n"
            for t in roadmap["plan_90_day"]:
                response += f"• **Week {t['week']}: {t['focus']}**. {t['tasks'][0]} (Resources: {', '.join(t['resources'])}).\n"
            suggested = ["Milestones for Month 1", "Practice interview questions", "How do I improve my resume?"]
            referenced = ["LearningRoadmapAgent"]

        # 11. Weekly Milestones
        elif any(w in msg for w in ["weekly milestones", "weekly goals"]):
            response = (
                f"To keep moving forward on your {target_role} transition, commit to these weekly habits:\n\n"
                "1. **Domain Study (10 hrs)**: Deep-dive into core theory and guidelines.\n"
                "2. **Hands-on Practice (15 hrs)**: Work on mock projects or case reports.\n"
                "3. **Interview Preparation (3 hrs)**: Practice answering behavioral and domain-specific questions.\n\n"
                "Would you like me to custom-schedule a timeline for this week?"
            )
            suggested = ["Milestones for Month 1", "Recommend learning resources", "Analyze my skill gaps"]
            referenced = ["LearningRoadmapAgent"]

        # 12. How to Build Projects
        elif any(w in msg for w in ["how do i build projects", "how to build projects", "build projects", "portfolio projects"]):
            response = coaching_data["projects"]
            suggested = ["Recommend learning resources", "Analyze my missing keywords", "Test my skills with a quiz"]
            referenced = ["LearningRoadmapAgent"]

        # 13. Quiz / Test My Skills
        elif any(w in msg for w in ["test my skills", "quiz", "practice quiz"]):
            quiz = coaching_data["quiz"]
            response = (
                f"Let's test your {target_role} core concepts! Here is a quiz question:\n\n"
                f"**Question**: {quiz['question']}\n"
                f"A) {quiz['A']}\n"
                f"B) {quiz['B']}\n"
                f"C) {quiz['C']}\n"
                f"D) {quiz['D']}\n\n"
                "Respond with A, B, C, or D to receive immediate feedback!"
            )
            suggested = ["Give me a technical challenge", "What are common behavioral questions?", "Show my learning roadmap"]
            referenced = ["InterviewPrepAgent"]

        # 14. What Skills Am I Missing / Gaps / Skills Inventory / What Skills
        elif any(w in msg for w in ["what skills am i missing", "skills am i missing", "missing skills", "analyze my skill gaps", "skill gaps", "what skills", "skills inventory"]):
            gap_pct = context.get("skill_gap_percentage", 0)
            existing = context.get("existing_skills", [])
            response = (
                f"Our SkillGapAgent has analyzed your profile for a {experience_level} {target_role} position. "
                f"Your current skill gap index is {gap_pct or 40}%.\n\n"
                f"**Primary Skill Gaps**:\n"
                f"1. {p['skills'][0]}\n"
                f"2. {p['skills'][1]}\n"
                f"3. {p['skills'][2]}\n\n"
                f"**Your Verified Skills**: {', '.join(existing) if existing else ', '.join(p['skills'][3:6])}."
            )
            suggested = ["Show my learning roadmap", "Recommend learning resources", "How do I bridge these gaps?"]
            referenced = ["SkillGapAgent"]

        # 15. Top Skills / Skills Required
        elif any(w in msg for w in ["top skills", "skills required", "skills for my role"]):
            response = f"Recruiters looking for a {experience_level} {target_role} prioritize these top skills:\n\n"
            for idx, skill in enumerate(p["skills"]):
                response += f"{idx + 1}. **{skill}**\n"
            suggested = ["Analyze my skill gaps", "Show my learning roadmap", "Recommend learning resources"]
            referenced = ["SkillGapAgent"]

        # 16. How Do I Bridge Gaps
        elif any(w in msg for w in ["how do i bridge these gaps", "how do i bridge gaps", "bridge these gaps", "bridge gaps"]):
            response = (
                f"To bridge your skill gaps and align with {target_role} requirements:\n\n"
                f"1. **Study (2 Weeks)**: Read literature and complete 1 course on your highest-priority missing skill: **{p['skills'][0]}**.\n"
                f"2. **Apply (2 Weeks)**: Build a simple, standalone showcase project or case report demonstrating that skill.\n"
                "3. **Document (1 Week)**: Write up your methods and outcomes, and integrate it into your resume."
            )
            suggested = ["Show my learning roadmap", "Recommend learning resources", "Write a project bullet"]
            referenced = ["SkillGapAgent"]

        # 17. Recommend Learning Resources
        elif any(w in msg for w in ["recommend learning resources", "recommend courses", "learning resources", "resources"]):
            response = coaching_data["resources"]
            suggested = ["Show my learning roadmap", "How do I build projects?", "Test my skills with a quiz"]
            referenced = ["LearningRoadmapAgent"]

        # 18. Show My Learning Roadmap
        elif any(w in msg for w in ["show my learning roadmap", "learning roadmap", "learning path", "roadmap"]):
            response = (
                f"Here is a structured 90-day learning roadmap generated for a {experience_level} {target_role} path:\n\n"
                f"• **Month 1: {roadmap['plan_30_day'][0]['focus']}**. Focus on basic core concepts and guidelines.\n"
                f"• **Month 2: {roadmap['plan_60_day'][0]['focus']}**. Build your first structured case studies or practical projects.\n"
                f"• **Month 3: {roadmap['plan_90_day'][0]['focus']}**. Focus on certifications, licensing, and portfolio showcase.\n\n"
                "Would you like me to detail the specific weekly milestones for Month 1?"
            )
            suggested = ["Milestones for Month 1", "Recommend learning resources", "Practice interview questions"]
            referenced = ["LearningRoadmapAgent"]

        # 19. Which Role Suits Me
        elif any(w in msg for w in ["which role suits me", "role suits me", "what role should i choose"]):
            response = (
                f"Based on your background and skills, you are well-positioned to pursue a **{target_role}** role at the **{experience_level}** level.\n\n"
                f"Your profile aligns with the **{get_industry_name(domain)}** career track. "
                "Would you like to run a full skill gap assessment to examine your current skills inventory?"
            )
            suggested = ["Analyze my skill gaps", "Show my learning roadmap", "How do I improve my resume?"]
            referenced = ["CareerAdvisorAgent"]

        # 20. What Should I Learn Next
        elif any(w in msg for w in ["what should i learn next", "what next", "learn next", "what to learn next"]):
            response = (
                f"To transition smoothly into your target role as a {experience_level} {target_role}, the most high-impact next step is:\n\n"
                f"1. Review your skill gaps to see the top missing competencies (like **{p['skills'][0]}**).\n"
                f"2. Begin **Month 1 of the Learning Roadmap**, focusing on: **{roadmap['plan_30_day'][0]['focus']}**.\n\n"
                "Would you like me to recommend resources for the Month 1 milestones?"
            )
            suggested = ["Recommend learning resources", "Show my learning roadmap", "Analyze my skill gaps"]
            referenced = ["CareerAdvisorAgent"]

        # 21. General Career Advisor / Guidance
        elif any(w in msg for w in ["career path", "advisor", "what should i do", "career choice", "transition", "career guidance"]):
            response = (
                f"Transitioning into or growing as a {experience_level} {target_role} requires an organized career progression plan:\n\n"
                f"1. **Identify Gaps**: Verify exactly which skills recruiters want that you don't have (e.g. **{p['skills'][0]}**).\n"
                f"2. **Targeted Projects**: Build 2 major portfolio projects or clinical/legal case summaries implementing those missing skills.\n"
                "3. **Resume Alignment**: Rewrite your resume bullet points using the X-Y-Z formula to showcase results, not just tasks.\n"
                "4. **Interview Prep**: Practice behavioral STAR responses and specific technical/case challenges.\n\n"
                "Where would you like to focus first today?"
            )
            suggested = ["Analyze my skill gaps", "Show my learning roadmap", "Optimize my resume"]
            referenced = ["CareerAdvisorAgent"]

        # 22. Prepare Me for Interviews
        elif any(w in msg for w in ["prepare me for interviews", "interview prep", "interview preparation", "prepare for interview"]):
            response = (
                f"Let's get you ready for {target_role} interviews! Here is our preparation plan:\n\n"
                "1. **Behavioral Prep**: Practice answering questions using the STAR framework to highlight your performance metrics.\n"
                "2. **Domain Practice**: Solve typical clinical, legal, or analytical case challenges relevant to your field.\n"
                "3. **Mock Interviews**: Run interactive simulated chats right here to build confidence.\n\n"
                "Would you like to start a mock interview now?"
            )
            suggested = ["Start a mock interview", "What are common behavioral questions?", "Give me a technical challenge"]
            referenced = ["InterviewPrepAgent"]

        # 23. Resume Review / Improve My Resume
        elif any(w in msg for w in ["resume review", "improve my resume", "help improve my resume"]):
            response = (
                f"I'm ready to review your resume! To help you stand out for a {target_role} role, we should focus on three improvements:\n\n"
                f"1. **Quantified achievements**: Ensure every project or experience bullet includes metrics showing the scale/impact of your work (e.g. caseload size, budget value, student outcomes).\n"
                f"2. **Keyword alignment**: Add specific industry keywords (e.g. **{', '.join(p['missing_keywords'][:3])}**) that ATS screening checkers look for.\n"
                "3. **Formatting**: Ensure a simple, single-column design that is easily read by parsers.\n\n"
                "Do you have a project description or job bullet you'd like me to review and rewrite right now?"
            )
            suggested = ["Write a project bullet", "How can I improve my ATS score?", "Analyze my missing keywords"]
            referenced = ["ResumeAnalyzerAgent"]

        # 24. Default Coaching Intent / Fallback
        else:
            response = (
                f"As your AI Career Coach, I'm here to support your transition into a {experience_level} {target_role} role. "
                "We can analyze your technical/domain skill gaps, optimize your resume to pass ATS filters, "
                "schedule a week-by-week learning roadmap, or practice case/behavioral interviews. "
                "What's the primary hurdle in your job search right now?"
            )
            suggested = ["Analyze my skill gaps", "How can I improve my resume?", "Help me prepare for an interview"]
            referenced = ["CareerAdvisorAgent", "SkillGapAgent"]

        return CareerCoachOutput(
            response=response,
            suggested_questions=suggested,
            referenced_agents=referenced
        ).dict()

