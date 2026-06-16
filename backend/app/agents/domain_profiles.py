# Domain profiles for CareerPilot AI Domain-Aware Resume Analysis System

DOMAIN_PROFILES = {
    "psychology": {
        "base_ats": 75,
        "base_quality": 78,
        "strengths": [
            "Clear specialization in counseling modalities",
            "Strong academic foundation aligned with licensure tracking",
            "Detailed clinical placement and supervised hour listings"
        ],
        "weaknesses": [
            "Lacks metrics on caseload volumes or patient outcome tracking",
            "Missing specialized credentials like CBT or DSM-5 in skills list",
            "Research publications and presentations are not prominent"
        ],
        "recommendations": [
            "Add a dedicated section for clinical certifications (e.g. CBT, EMDR, PMH-C)",
            "Quantify client interactions (e.g. 'Managed caseload of 25+ weekly patients')",
            "Detail familiarity with diagnostic tools like DSM-5 and WAIS assessments"
        ],
        "missing_keywords": [
            "Cognitive Behavioral Therapy (CBT)",
            "DSM-5 Assessment",
            "Patient Intake",
            "Crisis Intervention",
            "Family Therapy",
            "Treatment Planning",
            "Psychological Testing"
        ],
        "executive_summary": (
            "This resume targets the Psychology field and displays a solid educational and clinical foundation. "
            "To stand out for competitive clinical or counseling roles, the resume should emphasize specific therapeutic "
            "modalities, diagnostic assessment tools, and client demographics, while explicitly listing active licensures."
        ),
        "section_scores": [
            {"name": "Professional Summary", "score": 75, "feedback": "Clearly states therapeutic orientation but should specify target client populations and licensures.", "has_section": True},
            {"name": "Clinical Experience", "score": 68, "feedback": "Clinical experience is listed but lacks details on caseload metrics, demographics, or outcomes.", "has_section": True},
            {"name": "Certifications & Licensure", "score": 35, "feedback": "Missing CBT or state-level psychologist licensure details. Critical for practice.", "has_section": False},
            {"name": "Research & Publications", "score": 60, "feedback": "Academic research is present but could link publications and presentations more clearly.", "has_section": True},
            {"name": "Education", "score": 88, "feedback": "Strong academic foundation with relevant degree and coursework clearly specified.", "has_section": True}
        ],
        "keyword_intelligence": [
            {"category": "Clinical Modalities", "present": ["Counseling"], "missing": ["Cognitive Behavioral Therapy (CBT)", "Dialectical Behavior Therapy (DBT)", "DSM-5 Assessment"]},
            {"category": "Patient Care & Intake", "present": ["Patient Interaction"], "missing": ["Crisis Intervention", "Treatment Planning", "Intake Assessments"]},
            {"category": "Professional Credentials", "present": [], "missing": ["State Psychology Licensure", "CBT Certification"]}
        ],
        "impact_metrics": [
            {"bullet": "Conducted therapy sessions with patients.", "is_quantified": False, "suggestion": "Quantify: 'Conducted 15+ weekly individual therapy sessions utilizing Cognitive Behavioral Therapy (CBT) for diverse adult populations.'"},
            {"bullet": "Conducted intake assessments and wrote reports.", "is_quantified": False, "suggestion": "Quantify: 'Administered 45+ comprehensive psychological assessments annually using Wechsler scales, producing detailed diagnostic reports.'"}
        ],
        "red_flags": [
            {"issue": "No State Licensure status or CBT credentials listed", "severity": "High", "fix": "Clearly display state psychologist license/eligibility or CBT certification in your contact details or header."},
            {"issue": "Lack of caseload size details", "severity": "Medium", "fix": "Provide typical weekly caseload metrics for all clinical positions."}
        ],
        "career_coach_narrative": (
            "Your psychology resume shows excellent foundational theory, but clinical directors want to see clinical readiness. "
            "Make sure you lead with your diagnostic skills, caseload capabilities, and state licensures/certifications (like CBT). "
            "Quantifying patient improvement rates or caseload scale will make this resume outstanding."
        ),
        "skills": [
            "Cognitive Behavioral Therapy (CBT)",
            "DSM-5 Assessment",
            "Patient Intake",
            "Crisis Intervention",
            "Family Counseling",
            "Psychological Testing",
            "Clinical Documentation",
            "Bedside Manner"
        ],
        "adjacent_roles": [
            {"role_name": "Clinical Psychologist", "fit_score": 90, "reason": "Your clinical placement history aligns perfectly with psychologist expectations.", "skills_needed": ["State Psychology Licensure", "DSM-5 Assessment"]},
            {"role_name": "Counseling Psychologist", "fit_score": 82, "reason": "Strong therapeutic foundation. Focuses more on holistic wellness counseling.", "skills_needed": ["Licensed Professional Counselor (LPC)"]},
            {"role_name": "School Counselor", "fit_score": 75, "reason": "Excellent patient counseling foundation; targets educational settings.", "skills_needed": ["School Counselor Certification", "Child Development"]},
            {"role_name": "Behavioral Therapist", "fit_score": 70, "reason": "Matches counseling skills. Focuses on ABA and autism spectrum support.", "skills_needed": ["Board Certified Behavior Analyst (BCBA)"]}
        ],
        "roadmap": {
            "plan_30_day": [
                {"week": 1, "focus": "Foundations of CBT", "tasks": ["Read DSM-5 diagnostic guidelines for anxiety/depression", "Complete CBT foundation training module"], "resources": ["Beck Institute CBT Guides", "DSM-5-TR Manual"]},
                {"week": 2, "focus": "Psychological Testing", "tasks": ["Study Wechsler Adult Intelligence Scale (WAIS-IV) guidelines", "Observe mock diagnostic testing"], "resources": ["Pearson Clinical Assessment Tools"]},
                {"week": 3, "focus": "Clinical Documentation", "tasks": ["Practice writing SOAP note summaries", "Understand HIPAA-compliant record management"], "resources": ["APA Record Keeping Guidelines"]},
                {"week": 4, "focus": "Month 1 Assessment", "tasks": ["Draft a mock treatment plan for a patient case study", "Review state licensure eligibility checklist"], "resources": ["State Licensing Board site"]}
            ],
            "plan_60_day": [
                {"week": 5, "focus": "Crisis Intervention Techniques", "tasks": ["Study crisis de-escalation models", "Complete suicide risk assessment training"], "resources": ["QPR Institute Certification"]},
                {"week": 6, "focus": "Family Counseling Modalities", "tasks": ["Review structural family therapy frameworks", "Practice conflict mediation techniques"], "resources": ["AAMFT Library Resources"]},
                {"week": 7, "focus": "Ethical Legal Guidelines", "tasks": ["Study client confidentiality boundaries", "Review reporting requirements for abuse/neglect"], "resources": ["APA Ethical Principles of Psychologists"]},
                {"week": 8, "focus": "Month 2 Clinical Review", "tasks": ["Conduct a simulated counseling intake session", "Obtain feedback from a licensed supervisor"], "resources": ["Mock Clinical Scenarios Guide"]}
            ],
            "plan_90_day": [
                {"week": 9, "focus": "Specialized Modalities", "tasks": ["Complete Dialectical Behavior Therapy (DBT) workshop", "Learn mindfulness integration in therapy"], "resources": ["Behavioral Tech Linehan Training"]},
                {"week": 10, "focus": "Supervised Placement Prep", "tasks": ["Update clinical resume with supervised hour totals", "Apply to clinical psychology intern sites"], "resources": ["APPIC Matching Portal"]},
                {"week": 11, "focus": "Licensure Exam Prep", "tasks": ["Take EPPP mock practice questions", "Review cognitive and behavioral study materials"], "resources": ["EPPP Test prep resources"]},
                {"week": 12, "focus": "Final Portfolio & Review", "tasks": ["Organize credentials, case logs, and recommendations", "Prepare clinical interview narratives"], "resources": ["APA Practice Guide for Licensure"]}
            ],
            "milestones": [
                "Master core CBT diagnostic and assessment procedures (Week 4)",
                "Complete crisis intervention and family counseling training (Week 8)",
                "File state licensure application or complete internship readiness log (Week 12)"
            ]
        },
        "coaching": {
            "star": (
                "Here is a STAR method breakdown tailored for a Clinical Psychologist:\n\n"
                "• **Situation**: Describe a challenging clinical client (e.g. client showing severe resistance or crisis symptoms during intake).\n"
                "• **Task**: Explain your clinical objective (e.g. de-escalate crisis, perform intake, formulate diagnostic hypothesis).\n"
                "• **Action**: Detail therapeutic actions *you* took (e.g. applied CBT reframing, conducted crisis screening, established safety contract).\n"
                "• **Result**: Quantify outcomes (e.g. client agreed to treatment plan, symptom rating reduced from severe to moderate over 6 sessions).\n\n"
                "**Common Behavioral Questions for Psychology:**\n"
                "1. Tell me about a time you managed a client exhibiting highly resistant behavior.\n"
                "2. Share an experience where you had to make a swift ethical decision under pressure.\n"
                "3. Describe how you coordinated care with an external healthcare provider for a complex case."
            ),
            "challenge": (
                "Here is a clinical case study challenge for an aspiring Psychologist:\n\n"
                "**Scenario**: A 34-year-old client presents with chronic generalized anxiety and reports feeling overwhelmed by work. "
                "How would you approach the first diagnostic intake session? Outline your process for establishing therapeutic alliance, "
                "selecting an assessment scale (e.g. GAD-7), and designing an initial 6-session treatment plan incorporating CBT.\n\n"
                "**Exercise**: Explain how you differentiate between Social Anxiety Disorder and Generalized Anxiety Disorder using DSM-5 criteria."
            ),
            "interview": (
                "Excellent! Let's start a simulated mock interview for a Clinical Psychologist role.\n\n"
                "**Question 1**: Can you walk me through a case where you diagnosed a client with a complex mood disorder? "
                "How did you structure the assessment, what therapeutic modality did you select, and how did you measure progress?\n\n"
                "Format your answer using the STAR structure, and I'll give you feedback!"
            ),
            "bullet": (
                "Here are high-impact resume bullets for a Clinical Psychologist (X-Y-Z formula):\n\n"
                "• 'Designed and executed custom Cognitive Behavioral Therapy (CBT) treatment plans for a weekly caseload of 20+ clients, reducing self-reported anxiety scores by an average of 35% over 12 weeks.'\n"
                "• 'Administered and scored 40+ comprehensive diagnostic assessments (WAIS-IV, MMPI-2) annually, producing detailed reports that optimized psychiatrist medication plans.'"
            ),
            "keywords": (
                "For a Psychologist role, our analyzer found that resumes often miss these vital keywords:\n\n"
                "• **Therapy Modalities**: `Cognitive Behavioral Therapy (CBT)`, `Dialectical Behavior Therapy (DBT)`, `Acceptance & Commitment Therapy (ACT)`.\n"
                "• **Assessments**: `DSM-5 Diagnostics`, `Psychological Testing`, `Patient Intake Assessments`, `Treatment Planning`, `Crisis Intervention`.\n\n"
                "Add these specifically to your clinical experience bullets."
            ),
            "quiz": {
                "question": "Which of the following describes the core cognitive distortion known as 'catastrophizing' in CBT theory?",
                "A": "Filtering out all positive aspects of a situation and focusing only on negatives.",
                "B": "Assuming the absolute worst outcome will happen, regardless of facts or actual likelihood.",
                "C": "Believing others are reacting negatively to you without direct evidence.",
                "D": "Attributing internal blame to oneself for external events outside of one's control.",
                "answer": "B",
                "explanation": "Catastrophizing is a cognitive distortion where an individual projects the worst possible outcome, magnifying small threats into disasters."
            },
            "projects": (
                "To build a strong profile for Clinical Psychology or counseling positions:\n\n"
                "1. **Clinical Log Verification**: Compile a clear registry of supervised hours, client demographic exposure, and modality applications.\n"
                "2. **Case Studies**: Write detailed, anonymous clinical case histories demonstrating assessment, intervention selection, and outcomes.\n"
                "3. **Licensure Focus**: Keep a list of active state licensing registrations and professional liability insurances ready to attach.\n"
                "4. **Community Presentations**: Highlight workshops, crisis hotline volunteering, or mental health awareness talks you led."
            ),
            "resources": (
                "I recommend these structured resources for clinical psychology candidates:\n\n"
                "1. **APA Books**: 'Clinical Psychology Handbooks' (Assessment and treatment standards).\n"
                "2. **Beck Institute**: Courses on CBT Basics and Cognitive Therapy Applications.\n"
                "3. **Pearson Academy**: Training modules for WAIS-IV and MMPI psychological testing.\n"
                "4. **National Center for PTSD**: Clinician courses on trauma-informed care models."
            )
        }
    },
    "medicine": {
        "base_ats": 76,
        "base_quality": 80,
        "strengths": [
            "Comprehensive listing of clinical rotations across hospital units",
            "Clear representation of USMLE step exam milestones",
            "Strong clinical training records at accredited facilities"
        ],
        "weaknesses": [
            "Clinical rotations lack metrics on patient volumes managed",
            "Research publications are not cited in standard AMA/NEJM format",
            "Active state licensures or ACLS/BLS renewal details are omitted"
        ],
        "recommendations": [
            "List specific patient volumes managed during residency or rotations",
            "Format medical publications using standard NEJM or AMA citations",
            "Clearly display active USMLE exam pass status and board eligibility"
        ],
        "missing_keywords": [
            "Clinical Rotations",
            "Patient Diagnostics",
            "Hospital Care",
            "Electronic Health Records (EHR)",
            "USMLE Step 1/2/3",
            "Patient Care",
            "ACLS/BLS Certification",
            "Clinical Trials"
        ],
        "executive_summary": (
            "This resume targets Medicine / Residency roles and demonstrates solid clinical rotations and training. "
            "To stand out to medical board reviewers, the document should detail specific patient volumes, highlight specialized "
            "medical credentials (ACLS/BLS/Board Eligibility), and emphasize Electronic Health Records (EHR) systems proficiency."
        ),
        "section_scores": [
            {"name": "Medical Training", "score": 80, "feedback": "Residency and clinical rotations are present but need clear formatting by clinical department.", "has_section": True},
            {"name": "Certifications & Licensure", "score": 70, "feedback": "USMLE scores or pass status are present. Ensure board eligibility is highlighted.", "has_section": True},
            {"name": "Hospital Experience", "score": 72, "feedback": "Hospital experience is listed. Specify ICU, ER, or outpatient clinics explicitly.", "has_section": True},
            {"name": "Research & Publications", "score": 65, "feedback": "Publications are present. Format using standard AMA citation guidelines.", "has_section": True},
            {"name": "Education", "score": 90, "feedback": "MD or DO medical school credentials and degrees are clearly visible.", "has_section": True}
        ],
        "keyword_intelligence": [
            {"category": "Clinical Specialties", "present": ["Clinical Rotations"], "missing": ["Internal Medicine", "Emergency Medicine", "Pediatrics"]},
            {"category": "Operational Medicine", "present": ["Patient Diagnostics"], "missing": ["Electronic Health Records (EHR)", "EHR Systems (Epic/Cerner)", "Healthcare Compliance"]},
            {"category": "Certifications", "present": ["BLS Certification"], "missing": ["USMLE Step 3", "ACLS Certification", "Board Eligibility"]}
        ],
        "impact_metrics": [
            {"bullet": "Worked in the emergency department treating patients.", "is_quantified": False, "suggestion": "Quantify: 'Managed primary care and diagnostics for 30+ daily emergency patients under senior resident supervision.'"},
            {"bullet": "Assisted in surgeries and procedures.", "is_quantified": False, "suggestion": "Quantify: 'Assisted in 50+ laparoscopic and general surgical procedures, ensuring sterile field compliance and post-op documentation.'"}
        ],
        "red_flags": [
            {"issue": "USMLE status or ECFMG certification status unclear", "severity": "High", "fix": "State your USMLE Step 1/2/3 scores or pass status in a dedicated section at the top of the resume."},
            {"issue": "No EHR system proficiency listed", "severity": "Medium", "fix": "Specify Epic, Cerner, or other EHR system expertise."}
        ],
        "career_coach_narrative": (
            "Medical boards and residency directors look for clinical stamina and certification validity. "
            "Ensure your USMLE status, board eligibility, and EHR proficiency (like Epic) are instantly visible. "
            "Highlight emergency and ICU experience with clear numbers."
        ),
        "skills": [
            "Medical Diagnostics",
            "Clinical Rotations",
            "Electronic Health Records (EHR)",
            "Patient Care",
            "Surgical Assistance",
            "USMLE Preparation",
            "Pharmacology",
            "BLS/ACLS"
        ],
        "adjacent_roles": [
            {"role_name": "Physician", "fit_score": 90, "reason": "Your clinical training and hospital rotations align perfectly with standard medicine practice.", "skills_needed": ["Board Certification", "State Medical Licensure"]},
            {"role_name": "Medical Resident", "fit_score": 85, "reason": "Excellent medical school track record. Ready for MATCH selection.", "skills_needed": ["USMLE Step 2 CS/CK", "Residency Interview"]},
            {"role_name": "Clinical Research Director", "fit_score": 70, "reason": "Strong medical research and publication record. Focuses on clinical trials.", "skills_needed": ["Clinical Trials", "GCP Guidelines"]},
            {"role_name": "Healthcare Administrator", "fit_score": 62, "reason": "Clinical background is useful for managing hospital operations and staff logistics.", "skills_needed": ["Health Informatics", "Budget Management"]}
        ],
        "roadmap": {
            "plan_30_day": [
                {"week": 1, "focus": "Clinical Rotation Prep", "tasks": ["Review medical history guidelines and patient examination protocols", "Practice documenting mock physical exams"], "resources": ["Bates' Guide to Physical Examination"]},
                {"week": 2, "focus": "EHR Software Training", "tasks": ["Complete basic Epic EHR system training modules", "Practice chart entries and prescription routing"], "resources": ["Epic Systems User Portal"]},
                {"week": 3, "focus": "Clinical Diagnostics", "tasks": ["Review lab interpretation charts", "Practice reading ECGs and basic chest X-rays"], "resources": ["Life in the Fast Lane ECG Library"]},
                {"week": 4, "focus": "Month 1 Review", "tasks": ["Perform mock clinical case intake under review", "Register for upcoming USMLE step exams"], "resources": ["FSMB Exam Portal"]}
            ],
            "plan_60_day": [
                {"week": 5, "focus": "USMLE Review", "tasks": ["Complete 10 blocks of UWorld Step 2 questions", "Review high-yield medical pharmacology notes"], "resources": ["UWorld Step 2 QBank"]},
                {"week": 6, "focus": "Emergency Life Support", "tasks": ["Complete ACLS certification renewal course", "Understand emergency room triage criteria"], "resources": ["American Heart Association Course"]},
                {"week": 7, "focus": "Specialty Rotation Studies", "tasks": ["Review high-yield cases for internal medicine and pediatrics", "Study pediatric vaccine schedules"], "resources": ["CDC Vaccine schedules"]},
                {"week": 8, "focus": "Month 2 Clinical Audit", "tasks": ["Review patient cases for diagnostic accuracy with advisor", "Practice presenting patient rounds summary"], "resources": ["Hospital Rounds Guidelines"]}
            ],
            "plan_90_day": [
                {"week": 9, "focus": "Surgical Rotations", "tasks": ["Review surgical scrub protocols", "Study post-operative care and suture techniques"], "resources": ["Surgical Anatomy Manual"]},
                {"week": 10, "focus": "MATCH Preparation", "tasks": ["Draft residency personal statement", "Request letters of recommendation from clinical leads"], "resources": ["ERAS Match Portal"]},
                {"week": 11, "focus": "Mock Residency Interviews", "tasks": ["Practice answering common medical residency interview questions", "Review ethical case scenarios"], "resources": ["MATCH Interview guides"]},
                {"week": 12, "focus": "Final Portfolio", "tasks": ["Submit ERAS application", "Verify ECFMG and USMLE transcripts are linked"], "resources": ["ERAS Dashboard"]}
            ],
            "milestones": [
                "Master clinical exam documentation and Epic EHR chart structures (Week 4)",
                "Obtain ACLS certification and complete USMLE question banks (Week 8)",
                "Complete residency MATCH applications on ERAS (Week 12)"
            ]
        },
        "coaching": {
            "star": (
                "Here is a STAR method breakdown tailored for a Doctor:\n\n"
                "• **Situation**: Describe a high-stakes clinical situation (e.g. diagnosing a patient with ambiguous, life-threatening symptoms in the ER).\n"
                "• **Task**: Explain your clinical objective (e.g. stabilize patient, diagnose source of distress, coordinate surgical response).\n"
                "• **Action**: Specify actions *you* took (e.g. ordered target lab panels, read chest X-ray, administered emergency meds, ran diagnostic protocol).\n"
                "• **Result**: Quantify outcomes (e.g. stabilized patient within 15 minutes, identified acute appendicitis, successfully referred to OR without complications).\n\n"
                "**Common Behavioral Questions for Medicine:**\n"
                "1. Tell me about a time you had to deliver difficult diagnostic news to a patient's family.\n"
                "2. Share a scenario where you disagreed with another resident's diagnosis. How did you resolve it?\n"
                "3. Describe a time you had to manage a heavy workload during a 24-hour clinical shift."
            ),
            "challenge": (
                "Here is a clinical diagnostics case challenge for a Doctor:\n\n"
                "**Scenario**: A 62-year-old male presents with acute substernal chest pain radiating to the left arm, accompanied by diaphoresis. "
                "Outline your immediate diagnostic and treatment protocols. Discuss ECG readings, cardiac enzyme panels, and "
                "therapeutic interventions (mona protocol: morphine, oxygen, nitrates, aspirin) under hospital compliance guidelines.\n\n"
                "**Exercise**: Explain the diagnostic differences on an ECG between a STEMI and NSTEMI."
            ),
            "interview": (
                "Excellent! Let's start a simulated mock interview for a Resident Physician role.\n\n"
                "**Question 1**: Can you walk me through a critical case where you had to manage a patient experiencing acute respiratory distress? "
                "How did you evaluate the patient, what protocols did you trigger, and how did you collaborate with the nursing team?\n\n"
                "Format your answer using the STAR structure, and I'll give you feedback!"
            ),
            "bullet": (
                "Here are high-impact resume bullets for a Doctor (X-Y-Z formula):\n\n"
                "• 'Diagnosed and managed care for 25+ daily acute and chronic care patients during clinical rotations, maintaining 100% accurate Epic EHR records.'\n"
                "• 'Coordinated with a multidisciplinary team of 8 clinicians to manage post-operative care and rehabilitation plans, reducing patient average readmission rates by 12%.'"
            ),
            "keywords": (
                "For a Medicine role, our analyzer found that resumes often miss these vital keywords:\n\n"
                "• **Clinical Specialties**: `Clinical Rotations`, `Patient Diagnostics`, `Internal Medicine`, `Emergency Triage`, `Differential Diagnosis`.\n"
                "• **Operations**: `Electronic Health Records (EHR)`, `Epic Systems`, `Cerner Systems`, `Healthcare Compliance`, `Patient Advocacy`.\n\n"
                "Add these specifically to your rotation summaries."
            ),
            "quiz": {
                "question": "Which of the following is the immediate drug of choice for treating a patient in anaphylactic shock?",
                "A": "Intravenous Diphenhydramine",
                "B": "Intramuscular Epinephrine (1:1000)",
                "C": "Nebulized Albuterol",
                "D": "Intravenous Methylprednisolone",
                "answer": "B",
                "explanation": "Intramuscular Epinephrine is the primary drug of choice to reverse the systemic vasodilation and bronchoconstriction associated with anaphylaxis."
            },
            "projects": (
                "To build a strong portfolio for Medicine or Residency MATCH reviews:\n\n"
                "1. **Clinical Case Reports**: Document interesting or rare clinical cases you observed during rotations (anonymized for privacy).\n"
                "2. **Research Publications**: Compile all published medical literature and citations (include NEJM, PubMed IDs).\n"
                "3. **Grand Rounds Presentations**: List slides and abstracts of presentations delivered during clinical clerkships.\n"
                "4. **Community Health Initiatives**: Detail volunteer clinics, vaccine distribution, or public health campaigns you coordinated."
            ),
            "resources": (
                "I recommend these structured resources for medical candidates:\n\n"
                "1. **NEJM Knowledge+**: Adaptive learning tools and board prep questions.\n"
                "2. **UpToDate**: Peer-reviewed clinical decision support resources.\n"
                "3. **UWorld Test Prep**: Standard practice question banks for USMLE Step 1 and Step 2.\n"
                "4. **Medscape Reference**: Drug guides, clinical calculators, and medical news updates."
            )
        }
    },
    "nursing": {
        "base_ats": 78,
        "base_quality": 82,
        "strengths": [
            "Active state nursing license (RN/NP) clearly visible",
            "Strong clinical rotation hours listed in hospital wards",
            "Clear representation of critical care and patient advocacy"
        ],
        "weaknesses": [
            "Missing specific nurse-to-patient workload ratios (e.g. 1:4)",
            "Lacks mentions of EHR database system proficiencies (Epic/Cerner)",
            "No clear listing of specialized life support credentials (ACLS/PALS)"
        ],
        "recommendations": [
            "Incorporate nurse-to-patient ratios in hospital experience bullets",
            "Add specific EHR system names used during shifts (e.g. Epic)",
            "List nursing certifications like CCRN, PALS, or ACLS explicitly"
        ],
        "missing_keywords": [
            "Registered Nurse (RN)",
            "Patient Care",
            "Clinical Support",
            "Healthcare Compliance",
            "Medication Administration",
            "Patient Advocacy",
            "Triage Operations",
            "ICU / ER Care",
            "Care Plans"
        ],
        "executive_summary": (
            "This resume targets a Nursing role and indicates solid patient care capabilities. "
            "To increase competitiveness in major hospital networks, the candidate should highlight nurse-to-patient ratios, "
            "emphasize specialized critical care certifications (ACLS/CCRN), and detail experience with Electronic Health Records (EHR)."
        ),
        "section_scores": [
            {"name": "Clinical Experience", "score": 74, "feedback": "Clinical experience is listed, but missing typical nurse-to-patient ratios (e.g. 1:4) to demonstrate workload capacity.", "has_section": True},
            {"name": "Licenses & Certifications", "score": 80, "feedback": "RN/NP license is present. Ensure expiration dates are listed.", "has_section": True},
            {"name": "Patient Care", "score": 78, "feedback": "Displays strong bedside manner and patient advocacy. Quantify patient outcomes.", "has_section": True},
            {"name": "Healthcare Systems", "score": 60, "feedback": "EHR database systems familiarity is under-represented. Mention Epic or Cerner.", "has_section": True},
            {"name": "Education", "score": 85, "feedback": "BSN or MSN degree is clearly stated with academic credentials.", "has_section": True}
        ],
        "keyword_intelligence": [
            {"category": "Nursing Practice", "present": ["Patient Care"], "missing": ["Medication Administration", "Triage Operations", "Wound Care"]},
            {"category": "Healthcare Systems", "present": [], "missing": ["Epic EHR", "Healthcare Compliance", "Patient Advocacy"]},
            {"category": "Certifications", "present": ["CPR"], "missing": ["NCLEX-RN", "ACLS Certification", "BLS Certification", "PALS Certification"]}
        ],
        "impact_metrics": [
            {"bullet": "Administered medication to patients in the ward.", "is_quantified": False, "suggestion": "Quantify: 'Administered complex medication regimens for up to 6 acute care patients per shift, maintaining 100% safety record.'"},
            {"bullet": "Participated in patient intake and assessment.", "is_quantified": False, "suggestion": "Quantify: 'Coordinated intake and triage for 20+ patients daily in a high-volume ER setting, optimizing patient flow times by 15%.'"}
        ],
        "red_flags": [
            {"issue": "No nurse-to-patient ratio mentioned", "severity": "Medium", "fix": "Include nurse-to-patient ratio (e.g., 1:5) in your experience section to demonstrate workload capability."},
            {"issue": "License number is not listed in header", "severity": "High", "fix": "Add your state RN License number directly next to your contact info."}
        ],
        "career_coach_narrative": (
            "Hospital recruiters prioritize certifications, safety compliance, and bedside workload stamina. "
            "Include your nurse-to-patient ratio (e.g., 1:2 in ICU, 1:5 in med-surg) and list your NCLEX-RN and ACLS certifications prominently in the header."
        ),
        "skills": [
            "Patient Bedside Care",
            "Medication Administration",
            "Triage Operations",
            "Electronic Health Records (EHR)",
            "Healthcare Compliance",
            "Emergency Response",
            "NCLEX Preparation",
            "Patient Advocacy"
        ],
        "adjacent_roles": [
            {"role_name": "Registered Nurse (RN)", "fit_score": 92, "reason": "Your clinical placement hours and licensing track fit the standard RN requirement.", "skills_needed": ["NCLEX-RN", "State Nursing License"]},
            {"role_name": "Nurse Practitioner", "fit_score": 80, "reason": "Requires advanced nursing degree. Solid foundation in diagnostics and patient counseling.", "skills_needed": ["MSN Degree", "Nurse Practitioner License"]},
            {"role_name": "Clinical Nurse Specialist", "fit_score": 72, "reason": "Focuses on optimizing nursing workflows and patient outcomes in specific wards.", "skills_needed": ["Advanced clinical training", "Healthcare Quality Metrics"]},
            {"role_name": "Health Informatics Nurse", "fit_score": 62, "reason": "Matches nursing clinical experience with database and EHR system management.", "skills_needed": ["Systems Analysis", "EHR Customization"]}
        ],
        "roadmap": {
            "plan_30_day": [
                {"week": 1, "focus": "NCLEX Review", "tasks": ["Complete 200 NCLEX practice questions", "Review pharmacology and drug dosage calculations"], "resources": ["NCLEX RN Practice QBank"]},
                {"week": 2, "focus": "Bedside Care Systems", "tasks": ["Study patient mobility safety protocols", "Practice documenting mock care plans"], "resources": ["AACN Nursing Care Protocols"]},
                {"week": 3, "focus": "EHR Workflows", "tasks": ["Learn Epic EHR clinical charting guidelines", "Practice recording fluid balance charts"], "resources": ["Epic EHR Nursing Training"]},
                {"week": 4, "focus": "Month 1 Review", "tasks": ["Take a full-length NCLEX diagnostic exam", "Submit license application paperwork"], "resources": ["Pearson VUE Nursing Portal"]}
            ],
            "plan_60_day": [
                {"week": 5, "focus": "Life Support Certifications", "tasks": ["Register for BLS and ACLS classroom sessions", "Review adult resuscitation algorithms"], "resources": ["AHA ACLS Student Manual"]},
                {"week": 6, "focus": "Medication Safety", "tasks": ["Study high-alert medication warning signs", "Understand insulin infusion guidelines"], "resources": ["ISMP Medication Safety Guidelines"]},
                {"week": 7, "focus": "Triage & Assessments", "tasks": ["Study Emergency Severity Index (ESI) triage protocols", "Practice physical assessments"], "resources": ["ESI Triage handbook"]},
                {"week": 8, "focus": "Month 2 Clinical Review", "tasks": ["Review acute care simulation feedback", "Audit mock nursing notes for compliance"], "resources": ["ANA Nursing Standards"]}
            ],
            "plan_90_day": [
                {"week": 9, "focus": "Pediatric Critical Care", "tasks": ["Study PALS algorithms for children", "Review pediatric medication differences"], "resources": ["AHA PALS guidelines"]},
                {"week": 10, "focus": "ICU/ER Shadowing", "tasks": ["Shadow a senior ICU or ER nurse on a shift", "Review critical care monitoring devices"], "resources": ["AACN Critical Care Manual"]},
                {"week": 11, "focus": "Job Applications", "tasks": ["Apply to new graduate residency programs", "Conduct mock behavioral nursing interviews"], "resources": ["Nurse.com Job Portal"]},
                {"week": 12, "focus": "Final Portfolio", "tasks": ["Organize state license printouts, ACLS cards, and BSN degree transcripts", "Finalize clinical resume"], "resources": ["Nursing Resume Guidelines"]}
            ],
            "milestones": [
                "Pass the NCLEX-RN licensing exam and complete EHR software training (Week 4)",
                "Obtain ACLS and BLS certifications and master triage metrics (Week 8)",
                "Secure placement in a hospital nurse residency or acute care program (Week 12)"
            ]
        },
        "coaching": {
            "star": (
                "Here is a STAR method breakdown tailored for a Nurse:\n\n"
                "• **Situation**: Describe a challenging clinical or triage situation (e.g. managing a patient whose vital signs deteriorated rapidly during your shift).\n"
                "• **Task**: Explain your objective (e.g. stabilize patient, coordinate with resident physician, adjust care plan).\n"
                "• **Action**: Detail actions *you* took (e.g. adjusted oxygen flow, double-checked IV infusion lines, triggered code response protocol, logged EHR notes).\n"
                "• **Result**: Quantify outcomes (e.g. stabilized vitals in under 5 minutes, successfully transferred patient to ICU with accurate documentation).\n\n"
                "**Common Behavioral Questions for Nursing:**\n"
                "1. Tell me about a time you resolved a conflict with a patient's family member.\n"
                "2. Share a scenario where you noticed a prescription discrepancy and intervened.\n"
                "3. Describe a time you had to manage 5 high-acuity patients simultaneously."
            ),
            "challenge": (
                "Here is a clinical triage challenge for an aspiring Nurse:\n\n"
                "**Scenario**: A patient is admitted to your ward post-op with a PCA (Patient-Controlled Analgesia) pump. "
                "During rounds, you find the patient somnolent with a respiratory rate of 8 breaths/minute. "
                "Outline your immediate response steps. Discuss Naloxone administration protocols, oxygen delivery setups, "
                "and how you communicate the incident to the attending physician.\n\n"
                "**Exercise**: Explain the key parameters measured in a comprehensive GCS (Glasgow Coma Scale) assessment."
            ),
            "interview": (
                "Excellent! Let's start a simulated mock interview for a Registered Nurse (RN) role.\n\n"
                "**Question 1**: Can you walk me through a situation where you had to advocate for a patient's safety "
                "when a medical decision seemed questionable? How did you communicate your concerns and what was the outcome?\n\n"
                "Format your answer using the STAR structure, and I'll give you feedback!"
            ),
            "bullet": (
                "Here are high-impact resume bullets for a Nurse (X-Y-Z formula):\n\n"
                "• 'Administered medications and IV therapies to a weekly average of 30+ acute patients, maintaining 100% compliance with hospital safety guidelines.'\n"
                "• 'Managed a patient load ratio of 1:5 on a busy medical-surgical unit, coordinating discharge care plans that reduced 30-day readmissions by 15%.'"
            ),
            "keywords": (
                "For a Nursing role, our analyzer found that resumes often miss these vital keywords:\n\n"
                "• **Bedside Skills**: `Registered Nurse (RN)`, `Medication Administration`, `Triage Operations`, `Wound Care`, `Care Plans`.\n"
                "• **Systems \u0026 Tech**: `Epic EHR`, `Healthcare Compliance`, `Patient Advocacy`, `Patient Intake`.\n\n"
                "Add these specifically to your nursing duties."
            ),
            "quiz": {
                "question": "What is the primary physiological mechanism of Nitroglycerin when administered to a patient with chest pain?",
                "A": "Vasoconstriction of systemic veins to increase blood pressure.",
                "B": "Systemic vasodilation leading to decreased cardiac preload and myocardial oxygen demand.",
                "C": "Bronchodilation to increase oxygen absorption in the lungs.",
                "D": "Inhibition of platelet aggregation to prevent blood clots.",
                "answer": "B",
                "explanation": "Nitroglycerin acts as a potent vasodilator, particularly relaxing venous smooth muscle. This decreases venous return (preload) to the heart, which lowers myocardial oxygen demand."
            },
            "projects": (
                "To build a strong profile for Nursing or clinical coordinator roles:\n\n"
                "1. **Clinical Placement Log**: List total hours completed in intensive care, pediatric, geriatric, and emergency wards.\n"
                "2. **Safety Certifications**: List all active nursing credentials (CCRN, PALS, ACLS, BLS) with registration numbers.\n"
                "3. **In-service Education**: Detail any educational presentations or safety workshops you delivered to nursing staff.\n"
                "4. **Quality Improvement Plans**: Outline audits or workflow adjustments you participated in to reduce infection rates."
            ),
            "resources": (
                "I recommend these structured resources for nursing candidates:\n\n"
                "1. **Lippincott NursingCenter**: Clinical guidelines, journals, and continuing education courses.\n"
                "2. **ATI Testing**: NCLEX-RN review guides and study dashboards.\n"
                "3. **AACN Academy**: Specialized workshops for critical care nurses.\n"
                "4. **American Journal of Nursing (AJN)**: Read recent peer-reviewed articles to stay updated on clinical standards."
            )
        }
    },
    "law": {
        "base_ats": 72,
        "base_quality": 75,
        "strengths": [
            "Strong academic credentials from an accredited law school",
            "Detailed listing of clerkships or case brief preparation",
            "Clear indication of state Bar admission status"
        ],
        "weaknesses": [
            "Lacks metrics on contract volumes or corporate deal sizes",
            "Missing legal databases (Westlaw/LexisNexis) in the tools section",
            "Does not differentiate between litigation and transactional experience"
        ],
        "recommendations": [
            "Detail the financial scope of contracts or corporate deals handled",
            "Explicitly list legal databases like Westlaw, LexisNexis, or Clio",
            "Position state Bar admission credentials prominently in the header"
        ],
        "missing_keywords": [
            "Legal Research",
            "Litigation",
            "Contract Drafting",
            "Case Preparation",
            "Legal Compliance",
            "Court Representation",
            "Westlaw / LexisNexis",
            "Corporate Governance"
        ],
        "executive_summary": (
            "This resume targets the Legal sector and showcases strong intellectual and clerkship credentials. "
            "To attract top-tier law firms or corporate legal departments, the candidate should highlight active state Bar memberships, "
            "quantify the scale of cases or deals handled, and detail research tool proficiencies."
        ),
        "section_scores": [
            {"name": "Legal Experience", "score": 72, "feedback": "Good case summaries, but should highlight specific litigation or transactional values.", "has_section": True},
            {"name": "Bar Admissions", "score": 85, "feedback": "Bar status is clearly listed. State licensure is verified.", "has_section": True},
            {"name": "Legal Research & Writing", "score": 76, "feedback": "Research accomplishments are mentioned, but missing tool citations like Westlaw/LexisNexis.", "has_section": True},
            {"name": "Education", "score": 90, "feedback": "Strong JD or LLM representation with honors/journals noted.", "has_section": True},
            {"name": "Contract & Deal Sheet", "score": 50, "feedback": "Transactional details or contract management experience is under-represented.", "has_section": True}
        ],
        "keyword_intelligence": [
            {"category": "Legal Practice", "present": ["Case Preparation"], "missing": ["Legal Memoranda", "Contract Drafting", "Motion Practice"]},
            {"category": "Litigation", "present": ["Litigation"], "missing": ["Court Representation", "Depositions", "Discovery Process"]},
            {"category": "Legal Tech", "present": [], "missing": ["Westlaw", "LexisNexis", "Clio Management"]}
        ],
        "impact_metrics": [
            {"bullet": "Researched legal cases and wrote briefs.", "is_quantified": False, "suggestion": "Quantify: 'Drafted 15+ comprehensive legal briefs and motions using Westlaw, contributing to a 90% success rate in motion hearings.'"},
            {"bullet": "Assisted in contract review for clients.", "is_quantified": False, "suggestion": "Quantify: 'Reviewed and negotiated 50+ commercial agreements (up to $5M value), reducing legal liability clauses by 25%.'"}
        ],
        "red_flags": [
            {"issue": "No Bar admission state or number shown", "severity": "High", "fix": "Place your Bar admission status (e.g., 'Admitted to California State Bar, License #12345') at the very top of your resume."},
            {"issue": "No legal research databases listed", "severity": "Medium", "fix": "Add Westlaw and LexisNexis under your technical or professional tools section."}
        ],
        "career_coach_narrative": (
            "Law firms and corporate legal offices look for analytical rigor and practical experience. "
            "Emphasize your Bar admission number, your database skills (Westlaw/LexisNexis), and the financial scope of the cases or commercial transactions you've worked on."
        ),
        "skills": [
            "Legal Research",
            "Litigation Practice",
            "Contract Drafting",
            "Case Preparation",
            "Legal Compliance",
            "Westlaw/LexisNexis",
            "Depositions",
            "Corporate Governance"
        ],
        "adjacent_roles": [
            {"role_name": "Attorney / Lawyer", "fit_score": 90, "reason": "Your JD and Bar admission track fit the standard attorney expectations.", "skills_needed": ["State Bar Admission", "Litigation Experience"]},
            {"role_name": "Paralegal", "fit_score": 82, "reason": "Excellent research and document preparation credentials, matches paralegal requirements.", "skills_needed": ["Clio Management", "Legal Filing"]},
            {"role_name": "Compliance Officer", "fit_score": 75, "reason": "Legal research and compliance background is a great fit for corporate governance roles.", "skills_needed": ["Regulatory compliance", "SOX Audits"]},
            {"role_name": "Legal Advisor", "fit_score": 70, "reason": "Focuses on providing in-house counsel and review of commercial contracts.", "skills_needed": ["Commercial Law", "Contract Negotiation"]}
        ],
        "roadmap": {
            "plan_30_day": [
                {"week": 1, "focus": "Legal Database Search", "tasks": ["Complete Westlaw Advanced Search training module", "Practice running case searches in LexisNexis"], "resources": ["Westlaw User Guides", "LexisNexis Help Center"]},
                {"week": 2, "focus": "Writing Briefs", "tasks": ["Draft a mock memorandum of law for a contract dispute", "Review standard appellate brief structures"], "resources": ["Bluebook Citation Manual"]},
                {"week": 3, "focus": "Contract Reviews", "tasks": ["Study typical commercial lease clauses", "Practice identifying liability exposure in NDAs"], "resources": ["Contract Drafting Guidelines"]},
                {"week": 4, "focus": "Month 1 Review", "tasks": ["Compile a portfolio of mock legal writing samples", "Verify Bar admission status documentation"], "resources": ["State Bar Portal"]}
            ],
            "plan_60_day": [
                {"week": 5, "focus": "Litigation Motions", "tasks": ["Draft a motion for summary judgment", "Review federal rules of civil procedure"], "resources": ["FRCP Reference Book"]},
                {"week": 6, "focus": "Depositions Preparation", "tasks": ["Outline questions for a mock deposition witness", "Review deposition transcript guidelines"], "resources": ["NITA Trial advocacy guides"]},
                {"week": 7, "focus": "Corporate Governance", "tasks": ["Study minutes drafting protocols for board meetings", "Review corporate incorporation forms"], "resources": ["Delaware Corporate Law Manual"]},
                {"week": 8, "focus": "Month 2 Legal Review", "tasks": ["Present a legal case analysis to a senior lawyer", "Review draft agreements for compliance errors"], "resources": ["Legal Compliance Checklists"]}
            ],
            "plan_90_day": [
                {"week": 9, "focus": "Regulatory Compliance", "tasks": ["Study GDPR and HIPAA compliance guidelines", "Draft a corporate privacy policy outline"], "resources": ["IAPP Compliance Guides"]},
                {"week": 10, "focus": "Trial Advocacy", "tasks": ["Prepare an opening statement for a mock trial case", "Review evidence admissibility rules"], "resources": ["Federal Rules of Evidence"]},
                {"week": 11, "focus": "Career Applications", "tasks": ["Apply to corporate legal or law firm associate positions", "Conduct mock legal interviews"], "resources": ["Lawjobs.com Portal"]},
                {"week": 12, "focus": "Final Portfolio", "tasks": ["Organize writing samples, Bar license cards, and legal references", "Finalize legal resume"], "resources": ["Legal Resume Guidelines"]}
            ],
            "milestones": [
                "Master legal research using Westlaw/LexisNexis and complete contract drafting modules (Week 4)",
                "Complete advanced litigation motions and corporate governance studies (Week 8)",
                "Submit legal applications and associate case portfolios to firms (Week 12)"
            ]
        },
        "coaching": {
            "star": (
                "Here is a STAR method breakdown tailored for a Lawyer:\n\n"
                "• **Situation**: Describe a complex legal dispute (e.g. client facing a breach of contract claim with significant liability exposure).\n"
                "• **Task**: Explain your legal objective (e.g. draft motion to dismiss, discover key evidence, negotiate a settlement).\n"
                "• **Action**: Specify actions *you* took (e.g. researched case precedents in Westlaw, drafted memorandum, conducted discovery, identified key loophole in agreement).\n"
                "• **Result**: Quantify outcomes (e.g. motion to dismiss was granted, or negotiated settlement saving the client $450k in potential damages).\n\n"
                "**Common Behavioral Questions for Law:**\n"
                "1. Tell me about a time you identified a critical precedent that changed the strategy of a case.\n"
                "2. Share an experience where you had to manage a demanding client under a tight filing deadline.\n"
                "3. How do you handle ethical dilemmas, such as discovering conflicting evidence during discovery?"
            ),
            "challenge": (
                "Here is a legal research challenge for a Lawyer:\n\n"
                "**Scenario**: A corporate client wants to hire independent contractors in California under a remote model. "
                "How would you evaluate this arrangement under the AB5 worker classification law? Outline your research process "
                "in Westlaw, discuss the ABC test parameters, and draft a 2-page memorandum summarizing risks and recommendations.\n\n"
                "**Exercise**: Explain the difference between a motion for summary judgment and a motion to dismiss."
            ),
            "interview": (
                "Excellent! Let's start a simulated mock interview for an Associate Attorney role.\n\n"
                "**Question 1**: Can you walk me through a case where you had to conduct extensive research "
                "on a highly obscure legal issue? What databases did you search, how did you synthesize your findings, and how did it affect the case outcome?\n\n"
                "Format your answer using the STAR structure, and I'll give you feedback!"
            ),
            "bullet": (
                "Here are high-impact resume bullets for a Lawyer (X-Y-Z formula):\n\n"
                "• 'Drafted 25+ commercial agreements, NDAs, and licensing contracts for technology clients, mitigating contract dispute liabilities by an estimated 20%.'\n"
                "• 'Researched and authored 15+ trial briefs and summary motions using Westlaw, contributing to a 90% success rate in pre-trial motion dismissals.'"
            ),
            "keywords": (
                "For a Legal role, our analyzer found that resumes often miss these vital keywords:\n\n"
                "• **Legal Skills**: `Legal Research`, `Litigation Practice`, `Contract Drafting`, `Case Preparation`, `Corporate Governance`.\n"
                "• **Tools \u0026 Tech**: `Westlaw`, `LexisNexis`, `Clio Management`, `Legal Memoranda`, `Motion Practice`.\n\n"
                "Add these specifically to your professional highlights."
            ),
            "quiz": {
                "question": "Under contract law, what are the three essential elements required to form a legally binding contract?",
                "A": "Agreement, notarization, and written form.",
                "B": "Offer, acceptance, and consideration.",
                "C": "Offer, acceptance, and financial collateral.",
                "D": "Mutual assent, witnesses, and monetary exchange.",
                "answer": "B",
                "explanation": "To form a legally binding contract, there must be a valid offer, acceptance of that offer, and consideration (something of value exchanged between the parties)."
            },
            "projects": (
                "To build a strong profile for Legal Associate or compliance roles:\n\n"
                "1. **Legal Memoranda Library**: Compile redact-protected samples of briefs, memos, or research notes you authored.\n"
                "2. **Deal Sheet**: Outline the sizes and scopes of mergers, real estate deals, or contracts you managed.\n"
                "3. **Law Review Publications**: List academic articles, case reviews, or journal entries you wrote during law school.\n"
                "4. **Pro Bono Experience**: Detail volunteer legal aid, tenant clinics, or community mediation cases you coordinated."
            ),
            "resources": (
                "I recommend these structured resources for legal candidates:\n\n"
                "1. **PLI (Practising Law Institute)**: Continuing legal education seminars and treatises.\n"
                "2. **The Bluebook**: Standard guide for legal citation protocols.\n"
                "3. **Westlaw / LexisNexis Practice Series**: Practice guides for civil procedure and contract drafting.\n"
                "4. **ABA Career Center**: Legal jobs registry and interview preparation guides."
            )
        }
    },
    "finance": {
        "base_ats": 75,
        "base_quality": 78,
        "strengths": [
            "Solid experience in financial statement analysis",
            "Clear demonstration of GAAP and corporate compliance",
            "Accurate financial modeling and DCF terminology"
        ],
        "weaknesses": [
            "Lacks metrics on asset sizes or transaction values managed",
            "Missing specialized ERP or database tools in skills list",
            "No clear progression or enrollment status in CPA/CFA listed"
        ],
        "recommendations": [
            "Include dollar values of portfolios, budgets, or deals managed",
            "List specialized systems like SAP, QuickBooks, NetSuite, or SQL",
            "Highlight CPA or CFA candidacy or section pass status clearly"
        ],
        "missing_keywords": [
            "Financial Modeling",
            "Forecasting",
            "Risk Management",
            "GAAP",
            "Auditing",
            "Financial Reporting",
            "Tax Compliance",
            "Bloomberg Terminal",
            "Excel VBA"
        ],
        "executive_summary": (
            "This resume targets the Finance/Accounting sector and shows solid competency in reporting and bookkeeping. "
            "To compete for corporate finance, auditing, or investment banking roles, the candidate should highlight transaction deal sizes, "
            "database skills (Excel VBA, SQL, ERP), and progress toward CFA/CPA/FRM certifications."
        ),
        "section_scores": [
            {"name": "Financial Analysis", "score": 75, "feedback": "Analytical work is described, but lacks budget size or deal size metrics.", "has_section": True},
            {"name": "Accounting & Auditing", "score": 70, "feedback": "GAAP compliance is mentioned. Auditing details could be expanded.", "has_section": True},
            {"name": "Software & Tools", "score": 65, "feedback": "Excel is mentioned. Needs specific ERP or database tools like NetSuite/SQL.", "has_section": True},
            {"name": "Certifications", "score": 40, "feedback": "No CPA or CFA status listed. This is a significant differentiator.", "has_section": False},
            {"name": "Education", "score": 85, "feedback": "Strong business or finance degree with relevant coursework.", "has_section": True}
        ],
        "keyword_intelligence": [
            {"category": "Financial Modeling", "present": ["Financial Modeling"], "missing": ["DCF Analysis", "Forecasting", "Valuation Models"]},
            {"category": "Controls & Compliance", "present": ["GAAP"], "missing": ["SOX Compliance", "Auditing Standards", "Internal Controls"]},
            {"category": "Financial Tools", "present": ["Excel"], "missing": ["Bloomberg Terminal", "NetSuite ERP", "QuickBooks", "Excel VBA"]}
        ],
        "impact_metrics": [
            {"bullet": "Analyzed financial reports and recommended savings.", "is_quantified": False, "suggestion": "Quantify: 'Analyzed monthly financial reports for a $10M division, identifying inefficiencies and reducing operational expenses by 12%.'"},
            {"bullet": "Worked on tax preparation and filings.", "is_quantified": False, "suggestion": "Quantify: 'Prepared and submitted 80+ corporate and partnership tax returns, ensuring 100% compliance with federal tax guidelines.'"}
        ],
        "red_flags": [
            {"issue": "No CPA or CFA status mentioned", "severity": "Medium", "fix": "Indicate if you are a CPA/CFA candidate, passed exam sections, or hold the active license."},
            {"issue": "Lack of budget sizes or transaction value metrics", "severity": "High", "fix": "Ensure every financial role mentions the dollar value of the budgets, portfolios, or transactions managed."}
        ],
        "career_coach_narrative": (
            "In finance and accounting, size and credentials rule. List the actual dollar value (e.g., $5M budget, $100M AUM) you've worked with, "
            "and clearly state your CPA or CFA credentials. Adding database skills like SQL or ERP systems (NetSuite/SAP) will place you in the top tier."
        ),
        "skills": [
            "Financial Modeling",
            "Financial Forecasting",
            "Risk Management",
            "GAAP Accounting",
            "Corporate Auditing",
            "Excel VBA & Macros",
            "NetSuite ERP",
            "CFA/CPA Preparation"
        ],
        "adjacent_roles": [
            {"role_name": "Financial Analyst", "fit_score": 90, "reason": "Your modeling and forecasting background maps perfectly to standard financial analyst roles.", "skills_needed": ["DCF Analysis", "Bloomberg Terminal"]},
            {"role_name": "Senior Accountant", "fit_score": 80, "reason": "Strong GAAP and financial reporting records. Ready for accounting leadership.", "skills_needed": ["CPA Licensure", "NetSuite ERP"]},
            {"role_name": "Investment Associate", "fit_score": 70, "reason": "Requires advanced financial modeling and valuation depth.", "skills_needed": ["CFA Charter", "Investment Valuation"]},
            {"role_name": "Portfolio Analyst", "fit_score": 60, "reason": "Focuses on analyzing stock portfolios and asset management strategies.", "skills_needed": ["Portfolio Risk Metrics", "Python for Finance"]}
        ],
        "roadmap": {
            "plan_30_day": [
                {"week": 1, "focus": "Excel Modeling Basics", "tasks": ["Master three-statement financial model links in Excel", "Review common Excel financial functions (VLOOKUP, INDEX/MATCH, XLOOKUP)"], "resources": ["Wall Street Prep Excel guides"]},
                {"week": 2, "focus": "GAAP Accounting", "tasks": ["Review revenue recognition guidelines under ASC 606", "Study balance sheet reconciliation templates"], "resources": ["FASB Accounting Standards"]},
                {"week": 3, "focus": "ERP Tools Training", "tasks": ["Complete NetSuite general ledger user courses", "Practice generating trial balance reports"], "resources": ["NetSuite Academy Training"]},
                {"week": 4, "focus": "Month 1 Review", "tasks": ["Build a complete mock 3-statement model for a public firm", "Confirm CPA/CFA registration timeline"], "resources": ["CFA Institute Portal"]}
            ],
            "plan_60_day": [
                {"week": 5, "focus": "DCF Analysis", "tasks": ["Learn Weighted Average Cost of Capital (WACC) calculations", "Build a Discounted Cash Flow (DCF) model outline"], "resources": ["Investopedia Valuation Guides"]},
                {"week": 6, "focus": "Corporate Auditing Standards", "tasks": ["Study PCAOB auditing guidelines", "Review Sox 404 internal controls testing procedures"], "resources": ["PCAOB Standards Library"]},
                {"week": 7, "focus": "Database Querying", "tasks": ["Learn basic SQL queries for extraction of transaction logs", "Connect databases to Excel reporting templates"], "resources": ["SQLBolt tutorial"]},
                {"week": 8, "focus": "Month 2 Model Audit", "tasks": ["Perform a sensitivity analysis on your DCF model", "Audit a mock ledger for entry discrepancies"], "resources": ["Financial Model Auditing Guides"]}
            ],
            "plan_90_day": [
                {"week": 9, "focus": "Risk Metrics", "tasks": ["Study Value at Risk (VaR) models", "Calculate portfolio standard deviations and beta values"], "resources": ["FRM study materials"]},
                {"week": 10, "focus": "CFA/CPA Prep", "tasks": ["Complete 3 practice test sections for CFA Level 1 or CPA FAR", "Review high-yield study flashcards"], "resources": ["Becker CPA Review"]},
                {"week": 11, "focus": "Corporate Presentations", "tasks": ["Build a mock financial deck summarizing quarterly performances", "Practice presenting model findings to senior leadership"], "resources": ["Corporate Finance Pitch Deck Guides"]},
                {"week": 12, "focus": "Final Portfolio", "tasks": ["Compile models, CPA statuses, and financial case studies", "Finalize finance resume"], "resources": ["Finance Resume Builder Guidelines"]}
            ],
            "milestones": [
                "Master three-statement Excel model building and complete ERP training (Week 4)",
                "Complete DCF valuation model and internal controls auditing modules (Week 8)",
                "Submit corporate finance applications with completed practice exam reviews (Week 12)"
            ]
        },
        "coaching": {
            "star": (
                "Here is a STAR method breakdown tailored for a Financial Analyst:\n\n"
                "• **Situation**: Describe a complex financial scenario (e.g. division experiencing budget overruns or sudden margin pressure).\n"
                "• **Task**: Explain your objective (e.g. build forecasting model, analyze expense patterns, recommend cost cuts).\n"
                "• **Action**: Specify actions *you* took (e.g. built a 3-statement sensitivity model, conducted variance analysis, audited expense ledger).\n"
                "• **Result**: Quantify outcomes (e.g. identified $150k in redundant software licenses, saving the division 8% in operational overhead).\n\n"
                "**Common Behavioral Questions for Finance:**\n"
                "1. Tell me about a time you found a critical error in a financial report before it was submitted.\n"
                "2. Share an experience where you had to present complex financial reports to a non-technical manager.\n"
                "3. Describe a time you had to make a forecasting model with highly incomplete or ambiguous data."
            ),
            "challenge": (
                "Here is a financial modeling challenge for a Financial Analyst:\n\n"
                "**Scenario**: A corporate client is evaluating the acquisition of a retail brand for $5M. "
                "How would you build a Discounted Cash Flow (DCF) model to evaluate this opportunity? "
                "Detail how you calculate WACC, projected free cash flows for 5 years, terminal value (using Gordon Growth Method), "
                "and how you structure a sensitivity table for different revenue growth scenarios.\n\n"
                "**Exercise**: Explain the difference between EBITDA and Free Cash Flow (FCF) and why both are used."
            ),
            "interview": (
                "Excellent! Let's start a simulated mock interview for a Financial Analyst role.\n\n"
                "**Question 1**: Can you describe a complex financial model you built recently? "
                "What variables did you evaluate, how did you handle assumptions, and how did the output guide business decisions?\n\n"
                "Format your answer using the STAR structure, and I'll give you feedback!"
            ),
            "bullet": (
                "Here are high-impact resume bullets for a Financial Analyst (X-Y-Z formula):\n\n"
                "• 'Built a Discounted Cash Flow (DCF) model for a $5M acquisition target, providing valuation tables that supported executive purchase decisions.'\n"
                "• 'Analyzed quarterly budget variances for a $12M division, identifying $200k in redundant vendor expenses and optimizing operational margins by 6%.'"
            ),
            "keywords": (
                "For a Finance role, our analyzer found that resumes often miss these vital keywords:\n\n"
                "• **Financial Skills**: `Financial Modeling`, `Financial Forecasting`, `GAAP Accounting`, `Auditing`, `Risk Management`.\n"
                "• **Systems \u0026 Tech**: `Bloomberg Terminal`, `NetSuite ERP`, `Excel VBA`, `DCF Analysis`, `SOX Compliance`.\n\n"
                "Add these specifically to your financial analysis bullets."
            ),
            "quiz": {
                "question": "Which of the following represents the correct formula for calculating the Weighted Average Cost of Capital (WACC)?",
                "A": "WACC = (Cost of Equity * Equity/Total Value) + (Cost of Debt * Debt/Total Value * (1 - Tax Rate))",
                "B": "WACC = (Cost of Equity * Equity/Debt) + (Cost of Debt * Debt/Equity)",
                "C": "WACC = (Operating Income / Total Assets) * (1 - Tax Rate)",
                "D": "WACC = (Risk Free Rate + Beta * Market Risk Premium) * Total Capital",
                "answer": "A",
                "explanation": "WACC measures a company's cost of capital, weighting equity and debt portions of the capital structure. Since interest on debt is tax-deductible, the debt cost is adjusted by (1 - Tax Rate)."
            },
            "projects": (
                "To build a strong profile for Finance or Investment roles:\n\n"
                "1. **Valuation Portfolio**: Compile Excel models (DCF, LBO, comps) you built for target companies (anonymized data).\n"
                "2. **CFA/CPA Progress Registry**: List passed sections or candidacy levels with registration numbers.\n"
                "3. **Corporate Budget Reports**: Outline quarterly financial reviews, slides, and reports you delivered to executives.\n"
                "4. **SQL database extractions**: Highlight analytical reports built by joining SQL transactions logs with financial models."
            ),
            "resources": (
                "I recommend these structured resources for finance candidates:\n\n"
                "1. **Wall Street Prep**: Specialized corporate finance, modeling, and valuation courses.\n"
                "2. **Becker CPA Review**: High-yield study dashboards and mock CPA exams.\n"
                "3. **Bloomberg Market Concepts (BMC)**: Course teaching financial databases and terminal operations.\n"
                "4. **Investopedia**: Reference encyclopedias for financial terms and accounting guidelines."
            )
        }
    },
    "marketing": {
        "base_ats": 72,
        "base_quality": 74,
        "strengths": [
            "Excellent understanding of digital acquisition channels",
            "Creative copy and social media design descriptions",
            "Good representation of content calendar management"
        ],
        "weaknesses": [
            "Lacks quantitative performance metrics (ROI, CPC, Conversion rates)",
            "Missing key analytics tools like Google Analytics in skills list",
            "Campaign descriptions lack budget size or targeted demographic details"
        ],
        "recommendations": [
            "Provide exact ROI percentages and budget sizes for marketing campaigns",
            "Add analytics tools (e.g. Google Analytics 4, HubSpot, SEMrush) to skills list",
            "Highlight search engine optimization (SEO) and A/B testing achievements"
        ],
        "missing_keywords": [
            "Campaign Performance",
            "Brand Management",
            "Digital Marketing",
            "Analytics",
            "Content Strategy",
            "SEO",
            "Conversion Rate Optimization (CRO)",
            "Customer Acquisition",
            "Google Analytics",
            "A/B Testing"
        ],
        "executive_summary": (
            "This resume targets Marketing positions and displays solid creative and channel execution experience. "
            "However, modern marketing is highly quantitative; the resume needs to focus heavily on performance marketing KPIs, "
            "search engine optimization metrics, and analytics tools."
        ),
        "section_scores": [
            {"name": "Campaign Execution", "score": 72, "feedback": "Campaigns are listed, but missing budget details and ROI metrics.", "has_section": True},
            {"name": "Digital Marketing & SEO", "score": 68, "feedback": "Mentions SEO and social media, but lacks traffic or ranking growth numbers.", "has_section": True},
            {"name": "Analytics & Data", "score": 58, "feedback": "Google Analytics or digital tracking tools are not explicitly listed.", "has_section": True},
            {"name": "Brand Strategy", "score": 75, "feedback": "Good branding descriptions and copy samples. Creative skills are clear.", "has_section": True},
            {"name": "Education", "score": 85, "feedback": "Relevant degree or marketing coursework is well represented.", "has_section": True}
        ],
        "keyword_intelligence": [
            {"category": "Growth Marketing", "present": ["Digital Marketing"], "missing": ["Conversion Rate Optimization (CRO)", "Customer Acquisition Cost (CAC)", "LTV / ROI"]},
            {"category": "Channel Optimization", "present": ["Content Strategy"], "missing": ["Search Engine Optimization (SEO)", "PPC Campaigns", "A/B Testing"]},
            {"category": "Marketing Analytics", "present": [], "missing": ["Google Analytics (GA4)", "SEMrush", "HubSpot CRM"]}
        ],
        "impact_metrics": [
            {"bullet": "Managed social media accounts and grew followers.", "is_quantified": False, "suggestion": "Quantify: 'Managed organic social channels, increasing aggregate follower count by 40% (from 10k to 14k) over 6 months.'"},
            {"bullet": "Ran digital ad campaigns to generate leads.", "is_quantified": False, "suggestion": "Quantify: 'Executed $15k/month digital ad campaigns, improving lead generation by 35% while reducing Cost-Per-Lead (CPL) by 18%.'"}
        ],
        "red_flags": [
            {"issue": "No quantified performance metrics (CTR, ROI, Conversion)", "severity": "High", "fix": "Add specific quantitative metrics for every marketing campaign you list."},
            {"issue": "Missing Google Analytics or tracking platform skills", "severity": "Medium", "fix": "Add Google Analytics (GA4), Google Tag Manager, or HubSpot to your skills section."}
        ],
        "career_coach_narrative": (
            "Modern marketing is a numbers game. You must prove you can return value on ad spend. "
            "Quantify your campaign budgets (e.g., $10k/mo budget) and report clear outcomes (e.g., +25% conversion, 4.2x ROAS). "
            "List Google Analytics 4 (GA4) and SEO tools to show you are data-driven."
        ),
        "skills": [
            "Digital Marketing",
            "SEO Strategy",
            "Campaign Optimization",
            "Conversion Rate Optimization (CRO)",
            "Google Analytics (GA4)",
            "Social Media Strategy",
            "HubSpot CRM",
            "A/B Testing"
        ],
        "adjacent_roles": [
            {"role_name": "Digital Marketing Manager", "fit_score": 90, "reason": "Your campaign and channel experience aligns perfectly with standard marketing management.", "skills_needed": ["Google Analytics", "Campaign ROI"]},
            {"role_name": "Content Strategist", "fit_score": 80, "reason": "Excellent copy and content calendar experience. Ideal for brand building.", "skills_needed": ["SEO Strategy", "Content Calendars"]},
            {"role_name": "SEO Specialist", "fit_score": 75, "reason": "Focuses on growing organic website traffic and search engine rankings.", "skills_needed": ["Google Search Console", "SEMrush"]},
            {"role_name": "Brand Operations Lead", "fit_score": 62, "reason": "Matches creative skills. Coordinates brand visuals and stakeholder alignments.", "skills_needed": ["Brand Governance", "Creative Briefs"]}
        ],
        "roadmap": {
            "plan_30_day": [
                {"week": 1, "focus": "Marketing Analytics GA4", "tasks": ["Complete Google Analytics (GA4) certification course", "Practice setting up custom goal events and conversions"], "resources": ["Google Analytics Academy"]},
                {"week": 2, "focus": "SEO Strategies", "tasks": ["Study on-page SEO factors and keyword density protocols", "Audit website using Google Search Console"], "resources": ["Moz Beginner's Guide to SEO"]},
                {"week": 3, "focus": "Social Media Copy", "tasks": ["Review copy styles for Instagram vs LinkedIn campaigns", "Draft a month-long content calendar calendar"], "resources": ["HubSpot Social Media Certification"]},
                {"week": 4, "focus": "Month 1 Review", "tasks": ["Audit a mock website landing page for conversion leaks", "Write 3 copy headlines for an ad test"], "resources": ["CRO Checklists"]}
            ],
            "plan_60_day": [
                {"week": 5, "focus": "Paid Search PPC", "tasks": ["Study Google Ads bidding models and campaign structures", "Practice writing search ads headlines"], "resources": ["Google Ads Certification Center"]},
                {"week": 6, "focus": "A/B Testing Splits", "tasks": ["Learn how to set up landing page split tests in Optimizely", "Calculate statistical significance for ad test results"], "resources": ["VWO A/B Testing Guide"]},
                {"week": 7, "focus": "CRM Workflows", "tasks": ["Learn Salesforce/HubSpot email sequence tools", "Define lead scoring boundaries"], "resources": ["HubSpot CRM Academy"]},
                {"week": 8, "focus": "Month 2 Campaign Audit", "tasks": ["Audit a live ad account dashboard for efficiency", "Recommend budget allocation adjustments"], "resources": ["PPC Audit Checklists"]}
            ],
            "plan_90_day": [
                {"week": 9, "focus": "Conversion Optimization", "tasks": ["Study user scroll mapping reports in Hotjar", "Practice adjusting layout to improve CTA clicks"], "resources": ["CXL Conversion Optimization guides"]},
                {"week": 10, "focus": "Brand Partnerships", "tasks": ["Review influencer sourcing channels", "Draft a influencer partnership agreement brief"], "resources": ["Brand Strategy resources"]},
                {"week": 11, "focus": "Job Applications", "tasks": ["Create a digital portfolio of successful campaigns and reports", "Practice marketing case study interviews"], "resources": ["Marketing Job Portals"]},
                {"week": 12, "focus": "Final Portfolio", "tasks": ["Verify Google Analytics certs and campaign deal metrics are listed", "Finalize marketing resume"], "resources": ["Marketing Resume Guidelines"]}
            ],
            "milestones": [
                "Pass Google Analytics (GA4) certification and complete SEO audit training (Week 4)",
                "Complete Google Ads certifications and master A/B testing math (Week 8)",
                "Launch digital campaign portfolio showing budget and ROI metrics (Week 12)"
            ]
        },
        "coaching": {
            "star": (
                "Here is a STAR method breakdown tailored for a Marketing Manager:\n\n"
                "• **Situation**: Describe a marketing campaign challenge (e.g. ad account experiencing falling CTRs and rising CPLs during a launch).\n"
                "• **Task**: Explain your marketing objective (e.g. lower CPL, optimize ad creatives, improve landing page conversion rates).\n"
                "• **Action**: Specify actions *you* took (e.g. designed new ad copy variations, set up A/B split tests, integrated Google Tag Manager, adjusted bid strategy).\n"
                "• **Result**: Quantify outcomes (e.g. reduced Cost-Per-Lead (CPL) by 25% while increasing conversion rates from 2% to 3.5%, generating 400+ new leads).\n\n"
                "**Common Behavioral Questions for Marketing:**\n"
                "1. Tell me about a campaign that underperformed. How did you diagnose the issue and adapt?\n"
                "2. Share an experience where you had to manage a marketing budget across 3 competing paid channels.\n"
                "3. Describe a scenario where customer research changed your branding strategy."
            ),
            "challenge": (
                "Here is a marketing campaign challenge for a Marketing Manager:\n\n"
                "**Scenario**: You are tasked with launching a paid social media campaign for a new SaaS product with a budget of $5k/month. "
                "How do you design the campaign? Detail your audience targeting metrics, channel selection (LinkedIn vs Facebook), "
                "ad format selections (video vs carousel), and how you track user acquisition cost (CAC) in Google Analytics.\n\n"
                "**Exercise**: Explain the difference between Click-Through Rate (CTR) and Conversion Rate (CVR)."
            ),
            "interview": (
                "Excellent! Let's start a simulated mock interview for a Digital Marketing Manager role.\n\n"
                "**Question 1**: Can you walk me through a digital campaign you executed that achieved high ROI? "
                "What channels did you use, what was the budget scope, and how did you measure success?\n\n"
                "Format your answer using the STAR structure, and I'll give you feedback!"
            ),
            "bullet": (
                "Here are high-impact resume bullets for a Marketing Manager (X-Y-Z formula):\n\n"
                "• 'Executed $20k/month paid search campaigns that delivered a 4.2x Return on Ad Spend (ROAS) and generated 1,500+ SQLs over Q3.'\n"
                "• 'Led SEO audit and content refresh that increased organic search website traffic by 35% and improved target keyword rankings by 12 positions.'"
            ),
            "keywords": (
                "For a Marketing role, our analyzer found that resumes often miss these vital keywords:\n\n"
                "• **Marketing Skills**: `Digital Marketing`, `SEO Strategy`, `Campaign Optimization`, `Conversion Rate Optimization (CRO)`, `Customer Acquisition Cost (CAC)`.\n"
                "• **Tools \u0026 Tech**: `Google Analytics (GA4)`, `Google Ads`, `SEMrush`, `HubSpot CRM`, `A/B Testing`.\n\n"
                "Add these specifically to your campaign bullets."
            ),
            "quiz": {
                "question": "If your ad campaign receives 100,000 impressions, 2,000 clicks, and results in 50 purchases, what is the Click-Through Rate (CTR) and the Conversion Rate (CVR)?",
                "A": "CTR is 2.0%; CVR is 2.5%",
                "B": "CTR is 5.0%; CVR is 2.5%",
                "C": "CTR is 2.0%; CVR is 0.05%",
                "D": "CTR is 0.2%; CVR is 5.0%",
                "answer": "A",
                "explanation": "CTR = (Clicks / Impressions) * 100 = (2,000 / 100,000) * 100 = 2.0%. CVR = (Purchases / Clicks) * 100 = (50 / 2,000) * 100 = 2.5%."
            },
            "projects": (
                "To build a strong profile for Marketing or growth coordinator roles:\n\n"
                "1. **Campaign Case Studies**: Create 1-page reports summarizing past campaigns, listing budget, visual assets, CTR, and final ROI.\n"
                "2. **SEO Audit Portfolios**: Document keyword growth trajectories and link profiles for websites you optimized.\n"
                "3. **Ad Creative Previews**: Compile graphics and copy samples of advertisements you wrote and deployed.\n"
                "4. **Analytics Reports**: Show dashboards you built in Google Analytics or Looker Studio mapping user checkout funnels."
            ),
            "resources": (
                "I recommend these structured resources for marketing candidates:\n\n"
                "1. **CXL Institute**: Advanced conversion optimization, growth marketing, and digital analytics programs.\n"
                "2. **Google Skillshop**: Official certification preparation for Google Ads and GA4.\n"
                "3. **HubSpot Academy**: Standard courses on inbound marketing, email workflows, and CRM systems.\n"
                "4. **SEMrush Academy**: Specialized tutorials for keyword research and search visibility audits."
            )
        }
    },
    "hr": {
        "base_ats": 75,
        "base_quality": 78,
        "strengths": [
            "Clear understanding of employee lifecycle management",
            "Detailed knowledge of local labor law compliance policies",
            "Strong focus on onboarding and employee engagement"
        ],
        "weaknesses": [
            "Lacks metrics on recruitment throughput (time-to-hire)",
            "Missing modern HRIS system proficiencies (Workday, BambooHR)",
            "No clear listing of HR certifications like SHRM-CP or PHR"
        ],
        "recommendations": [
            "Quantify talent sourcing capabilities (e.g. time-to-hire reduction)",
            "Detail HR Information Systems (HRIS) like Workday or BambooHR",
            "Highlight SHRM, PHR, or related professional certifications"
        ],
        "missing_keywords": [
            "Recruitment",
            "Talent Acquisition",
            "Employee Engagement",
            "HR Systems",
            "HRIS",
            "Labor Law Compliance",
            "Performance Management",
            "Onboarding"
        ],
        "executive_summary": (
            "This resume targets the HR/Talent Acquisition field and shows strong organizational and employee relations capabilities. "
            "To optimize for corporate HR roles, the candidate should highlight recruitment funnel metrics, HRIS tool proficiencies, and employee retention outcomes."
        ),
        "section_scores": [
            {"name": "HR Operations", "score": 75, "feedback": "Covers onboarding and operations well, but lacks HRIS system names.", "has_section": True},
            {"name": "Recruitment & Talent", "score": 65, "feedback": "Recruitment is mentioned but lacks funnel details or sourcing metrics.", "has_section": True},
            {"name": "Compliance & Labor Law", "score": 82, "feedback": "Strong labor law compliance exposure. Clearly listed policies.", "has_section": True},
            {"name": "HR Technology", "score": 50, "feedback": "Workday, BambooHR, or modern HRIS systems are missing.", "has_section": True},
            {"name": "Education & Certifications", "score": 80, "feedback": "Education is present. PHR or SHRM certifications would boost score.", "has_section": True}
        ],
        "keyword_intelligence": [
            {"category": "Sourcing & Hiring", "present": ["Recruitment"], "missing": ["Talent Acquisition", "Onboarding Workflows", "Sourcing Funnel"]},
            {"category": "Systems & Operations", "present": [], "missing": ["HRIS Systems", "Workday ERP", "BambooHR Platform"]},
            {"category": "Compliance", "present": ["Labor Law Compliance"], "missing": ["FMLA / EEO Compliance", "Performance Appraisals", "Employee Retention"]}
        ],
        "impact_metrics": [
            {"bullet": "Helped recruit new employees.", "is_quantified": False, "suggestion": "Quantify: 'Managed full-cycle recruitment for 40+ open positions annually using Workday, reducing average time-to-hire by 15%.'"},
            {"bullet": "Organized employee training programs.", "is_quantified": False, "suggestion": "Quantify: 'Coordinated company-wide compliance training for 150+ staff members, achieving 100% completion rate ahead of deadline.'"}
        ],
        "red_flags": [
            {"issue": "No HRIS software tools listed", "severity": "Medium", "fix": "Add Workday, BambooHR, ADP, or other HR Information Systems to your skills section."},
            {"issue": "Lack of recruiting throughput metrics", "severity": "Medium", "fix": "Provide specific hiring volume or retention percentage details in your bullet points."}
        ],
        "career_coach_narrative": (
            "HR recruiters look for tech-savviness and metric-driven execution. Highlight HRIS systems (Workday, BambooHR) "
            "and list metrics like time-to-hire (e.g. 'reduced time-to-hire from 45 to 35 days') or retention gains (+10% retention) to stand out."
        ),
        "skills": [
            "Full-Cycle Recruitment",
            "Talent Acquisition",
            "Employee Onboarding",
            "HRIS (Workday/BambooHR)",
            "Labor Law Compliance",
            "Employee Relations",
            "Performance Appraisals",
            "Conflict Resolution"
        ],
        "adjacent_roles": [
            {"role_name": "HR Generalist", "fit_score": 90, "reason": "Your compliance and onboarding background aligns perfectly with general HR operations.", "skills_needed": ["HRIS Systems", "Employee Relations"]},
            {"role_name": "Talent Acquisition Specialist", "fit_score": 80, "reason": "Focuses heavily on the recruitment funnel and sourcing strategies.", "skills_needed": ["Candidate Sourcing", "Applicant Tracking Systems (ATS)"]},
            {"role_name": "People Operations Manager", "fit_score": 70, "reason": "Requires advanced focus on employee engagement metrics and HRIS workflows.", "skills_needed": ["People Analytics", "Compensation & Benefits"]},
            {"role_name": "Technical Recruiter", "fit_score": 65, "reason": "Requires connecting recruitment skills with software engineering vocabulary.", "skills_needed": ["Technical sourcing", "Boolean search"]}
        ],
        "roadmap": {
            "plan_30_day": [
                {"week": 1, "focus": "HRIS Systems Training", "tasks": ["Complete Workday HR Essentials user training", "Practice updating employee profiles in BambooHR"], "resources": ["Workday Education Portal"]},
                {"week": 2, "focus": "Labor Law Compliance", "tasks": ["Review FMLA and Fair Labor Standards Act (FLSA) updates", "Study state-level EEO reporting rules"], "resources": ["US Department of Labor Portal"]},
                {"week": 3, "focus": "Onboarding Workflows", "tasks": ["Design a structured 30-60-90 onboarding checklist", "Practice entering payroll adjustments"], "resources": ["SHRM onboarding guides"]},
                {"week": 4, "focus": "Month 1 Review", "tasks": ["Audit a mock employee handbook for compliance edits", "Verify SHRM exam registration checklist"], "resources": ["SHRM Certification site"]}
            ],
            "plan_60_day": [
                {"week": 5, "focus": "Recruiting Sourcing", "tasks": ["Practice Boolean search strings in LinkedIn Recruiter", "Learn structured candidate vetting questions"], "resources": ["LinkedIn Recruiter training"]},
                {"week": 6, "focus": "Performance Appraisals", "tasks": ["Review 360-degree appraisal templates", "Complete conflict resolution training module"], "resources": ["BambooHR HR Resources"]},
                {"week": 7, "focus": "Compensation & Benefits", "tasks": ["Study market salary benchmarking data for roles", "Practice health benefit enrollment workflows"], "resources": ["Payscale benchmark reports"]},
                {"week": 8, "focus": "Month 2 Operations Audit", "tasks": ["Audit employee retention statistics for a division", "Recommend employee engagement programs"], "resources": ["HR Analytics guidebooks"]}
            ],
            "plan_90_day": [
                {"week": 9, "focus": "People Analytics", "tasks": ["Complete basic People Analytics analytics course in Excel", "Create charts showing employee turnover drivers"], "resources": ["AIHR People Analytics course"]},
                {"week": 10, "focus": "Employee Investigations", "tasks": ["Study compliance investigation protocols", "Draft an investigation report outline"], "resources": ["SHRM Employee Relations guides"]},
                {"week": 11, "focus": "Career Applications", "tasks": ["Apply to corporate HR or specialist recruiter positions", "Conduct mock HR case interviews"], "resources": ["HRjobs.com Portal"]},
                {"week": 12, "focus": "Final Portfolio", "tasks": ["Compile certifications, HRIS training badges, and reference letters", "Finalize HR resume"], "resources": ["HR Resume Guidelines"]}
            ],
            "milestones": [
                "Complete HRIS software certification and master labor law guidelines (Week 4)",
                "Complete LinkedIn Recruiter sourcing training and master appraisal workflows (Week 8)",
                "Submit corporate HR generalist applications with completed analytics reports (Week 12)"
            ]
        },
        "coaching": {
            "star": (
                "Here is a STAR method breakdown tailored for an HR Specialist:\n\n"
                "• **Situation**: Describe a challenging workplace scenario (e.g. division experiencing sudden turnover spike or employee grievance).\n"
                "• **Task**: Explain your objective (e.g. resolve employee conflict, investigate grievance, improve retention).\n"
                "• **Action**: Specify actions *you* took (e.g. held mediation sessions, audited onboarding surveys, updated compliance policy, ran HRIS reports).\n"
                "• **Result**: Quantify outcomes (e.g. resolved grievance within 4 days, or reduced division turnover rate by 15% through customized retention initiatives).\n\n"
                "**Common Behavioral Questions for HR:**\n"
                "1. Tell me about a time you had to handle a highly sensitive employee relations issue.\n"
                "2. Share an experience where you had to roll out a new HR system or policy to resistant employees.\n"
                "3. Describe a scenario where data guided your employee retention recommendation."
            ),
            "challenge": (
                "Here is an HR case study challenge for an HR Specialist:\n\n"
                "**Scenario**: An engineering department is experiencing a 30% voluntary turnover rate over 12 months. "
                "As the HR Specialist, how would you address this? Detail your analytical steps using HRIS reports, "
                "your exit interview methodologies, and outline a 3-step action plan to improve engagement and retention.\n\n"
                "**Exercise**: Explain the difference between an exempt and non-exempt employee classification under the FLSA."
            ),
            "interview": (
                "Excellent! Let's start a simulated mock interview for an HR Generalist role.\n\n"
                "**Question 1**: Can you walk me through a situation where you had to manage a complex full-cycle "
                "recruitment process for a hard-to-fill role? How did you source candidates, and how did you measure success?\n\n"
                "Format your answer using the STAR structure, and I'll give you feedback!"
            ),
            "bullet": (
                "Here are high-impact resume bullets for an HR Specialist (X-Y-Z formula):\n\n"
                "• 'Managed full-cycle recruitment for 40+ open positions annually using Workday, reducing average time-to-hire by 15%.'\n"
                "• 'Designed and rolled out a new employee onboarding workflow, improving 90-day retention rates by 12% over 6 months.'"
            ),
            "keywords": (
                "For an HR role, our analyzer found that resumes often miss these vital keywords:\n\n"
                "• **HR Competencies**: `Talent Acquisition`, `Employee Onboarding`, `Labor Law Compliance`, `Employee Relations`, `Performance Management`.\n"
                "• **HR Technology**: `HRIS Systems`, `Workday ERP`, `BambooHR Platform`, `Applicant Tracking Systems (ATS)`.\n\n"
                "Add these specifically to your HR operations summaries."
            ),
            "quiz": {
                "question": "Under the Family and Medical Leave Act (FMLA), how many weeks of unpaid, job-protected leave is an eligible employee entitled to per year?",
                "A": "8 weeks",
                "B": "12 weeks",
                "C": "16 weeks",
                "D": "26 weeks",
                "answer": "B",
                "explanation": "The FMLA grants eligible employees up to 12 workweeks of unpaid, job-protected leave per year for specified family and medical reasons."
            },
            "projects": (
                "To build a strong profile for HR or People Operations roles:\n\n"
                "1. **HRIS System Certifications**: List training badges completed for Workday, BambooHR, or ADP databases.\n"
                "2. **Retention Project Reports**: Document summaries of employee engagement initiatives you led, showing turnover drops.\n"
                "3. **Compliance Audits**: Detail safety, FMLA, or EEO audits you managed to ensure regulatory alignments.\n"
                "4. **Onboarding Kits**: Compile wireframes or guides of welcome templates and training slides you authored."
            ),
            "resources": (
                "I recommend these structured resources for HR candidates:\n\n"
                "1. **SHRM (Society for Human Resource Management)**: Practice tools, legal updates, and certification preparation portals.\n"
                "2. **AIHR (Academy to Innovate HR)**: Specialized courses in people analytics, org design, and HR strategy.\n"
                "3. **Workday Community**: Official databases and forums for HRIS system administrators.\n"
                "4. **DOL Blog**: Keep track of federal wage and hour regulations."
            )
        }
    },
    "education": {
        "base_ats": 76,
        "base_quality": 80,
        "strengths": [
            "Strong curriculum and lesson design credentials",
            "Dedicated classroom management methodologies",
            "Active state teaching credentials clearly indicated"
        ],
        "weaknesses": [
            "Lacks quantitative student performance or exam metrics",
            "Missing modern LMS platforms (Canvas, Blackboard) in skills list",
            "Curriculum planning descriptions are abstract without standards alignment"
        ],
        "recommendations": [
            "Quantify student progress metrics (e.g. state exam pass rates)",
            "Explicitly list EdTech tools (Google Classroom, Canvas, Seesaw)",
            "State your active State Educator Certification details in contact header"
        ],
        "missing_keywords": [
            "Teaching",
            "Classroom Management",
            "Curriculum Development",
            "Educational Certifications",
            "Student Outcomes",
            "Lesson Planning",
            "Differentiated Instruction",
            "Canvas LMS"
        ],
        "executive_summary": (
            "This resume targets the Education sector and demonstrates classroom teaching competencies and curriculum planning. "
            "To stand out for major public school districts or private institutions, the candidate should highlight student outcome metrics, "
            "details of EdTech tools, and specialized teaching credentials."
        ),
        "section_scores": [
            {"name": "Instruction & Pedagogy", "score": 80, "feedback": "Classroom instruction is described well. Lesson planning details are strong.", "has_section": True},
            {"name": "Classroom Management", "score": 72, "feedback": "Mentions behavior plans, but lacks specific student class sizes.", "has_section": True},
            {"name": "Curriculum Design", "score": 75, "feedback": "Curriculum mapping is present. Detail outcomes or standard alignments.", "has_section": True},
            {"name": "Educational Technology", "score": 58, "feedback": "Canvas LMS, Blackboard, or Google Classroom are missing.", "has_section": True},
            {"name": "Licenses & Credentials", "score": 85, "feedback": "State teaching credentials are listed. Ensure license numbers are visible.", "has_section": True}
        ],
        "keyword_intelligence": [
            {"category": "Instructional Design", "present": ["Curriculum Development"], "missing": ["Differentiated Instruction", "Lesson Planning", "Individualized Education Program (IEP)"]},
            {"category": "Classroom Operations", "present": ["Classroom Management"], "missing": ["Student Outcomes", "Parent-Teacher Conferences", "Behavioral Interventions"]},
            {"category": "EdTech Systems", "present": [], "missing": ["Canvas LMS", "Google Classroom", "Smart Board Interactive"]}
        ],
        "impact_metrics": [
            {"bullet": "Taught a class of high school students.", "is_quantified": False, "suggestion": "Quantify: 'Instructed classroom of 28+ high school English students, improving standardized reading test scores by 15%.'"},
            {"bullet": "Developed lesson plans for elementary science.", "is_quantified": False, "suggestion": "Quantify: 'Created a hands-on STEM curriculum aligned with NGSS standards, boosting class science engagement by 30%.'"}
        ],
        "red_flags": [
            {"issue": "No classroom size or student grade level specified", "severity": "Medium", "fix": "State the specific grade levels and average class sizes you taught for each role."},
            {"issue": "Missing modern EdTech platform proficiencies", "severity": "Medium", "fix": "Add Google Classroom, Canvas, or other LMS tools to your skills list."}
        ],
        "career_coach_narrative": (
            "School districts look for classroom results and digital adaptation. List your classroom size (e.g. '25+ student classrooms') "
            "and demonstrate student outcome metrics (e.g. +12% state exam pass rate). Also, list your LMS proficiencies (Canvas/Google Classroom) and IEP meeting experience."
        ),
        "skills": [
            "Classroom Teaching",
            "Classroom Management",
            "Curriculum Development",
            "Student Assessments",
            "Lesson Planning",
            "Canvas LMS / Google Classroom",
            "Differentiated Instruction",
            "Special Education (IEP)"
        ],
        "adjacent_roles": [
            {"role_name": "Teacher / Educator", "fit_score": 90, "reason": "Your classroom experience and teaching credentials align perfectly with standard school requirements.", "skills_needed": ["State Teaching Certification", "Classroom management"]},
            {"role_name": "Curriculum Developer", "fit_score": 80, "reason": "Excellent curriculum mapping and lesson planning records. Ideal for content creation.", "skills_needed": ["Instructional Design", "NGSS/Common Core standards"]},
            {"role_name": "Academic Advisor", "fit_score": 70, "reason": "Strong student evaluation and counseling record, targets advising roles.", "skills_needed": ["Student Counsel", "Graduation planning"]},
            {"role_name": "Instructional Designer", "fit_score": 65, "reason": "Requires adapting lesson plan designs into digital training formats.", "skills_needed": ["E-learning tools", "LMS Database Setup"]}
        ],
        "roadmap": {
            "plan_30_day": [
                {"week": 1, "focus": "Lesson Plan Design", "tasks": ["Study lesson plan alignments with Common Core standards", "Draft a week-long unit plan in English or Science"], "resources": ["Common Core guidelines portal"]},
                {"week": 2, "focus": "Classroom Management", "tasks": ["Study positive behavior intervention systems (PBIS)", "Draft a classroom expectations chart"], "resources": ["PBIS World guidelines"]},
                {"week": 3, "focus": "EdTech Platforms", "tasks": ["Complete basic Canvas LMS administrator courses", "Practice setting up assignments in Google Classroom"], "resources": ["Canvas Teacher Training"]},
                {"week": 4, "focus": "Month 1 Review", "tasks": ["Draft a mock student progress assessment scale", "Confirm state license renewal dates"], "resources": ["State Department of Education site"]}
            ],
            "plan_60_day": [
                {"week": 5, "focus": "Differentiated Instruction", "tasks": ["Study differentiated instruction techniques for ELL students", "Review IEP accommodation lists"], "resources": ["Understood.org Teacher resources"]},
                {"week": 6, "focus": "Student Evaluations", "tasks": ["Practice analyzing standardized test scores", "Design rubric for a project presentation"], "resources": ["Rubistar Rubric Generator"]},
                {"week": 7, "focus": "Parent-Teacher Comms", "tasks": ["Draft parent newsletter email templates", "Review protocols for difficult parent conferences"], "resources": ["NEA Teacher advice articles"]},
                {"week": 8, "focus": "Month 2 Pedagogy Audit", "tasks": ["Review lesson plan designs with a mentor teacher", "Assess EdTech integrations for active learning"], "resources": ["Edutopia teaching models"]}
            ],
            "plan_90_day": [
                {"week": 9, "focus": "Special Ed IEPs", "tasks": ["Understand legal boundaries of IDEA and 504 plans", "Participate in a mock IEP review meeting"], "resources": ["Wrightslaw Special Education Law"]},
                {"week": 10, "focus": "Curriculum Mapping", "tasks": ["Create a year-long curriculum pacing guide", "Align assessments with state test blueprints"], "resources": ["Curriculum mapping portals"]},
                {"week": 11, "focus": "Job Applications", "tasks": ["Apply to public school district or private academy jobs", "Practice mock school board interviews"], "resources": ["SchoolSpring Job Portal"]},
                {"week": 12, "focus": "Final Portfolio", "tasks": ["Compile lesson plans, certifications, and student growth charts", "Finalize education resume"], "resources": ["Teacher Resume Guidelines"]}
            ],
            "milestones": [
                "Complete EdTech software credentials and align lesson plans with state standards (Week 4)",
                "Complete differentiated instruction workshops and design assessment rubrics (Week 8)",
                "Submit school district applications with completed student progress charts (Week 12)"
            ]
        },
        "coaching": {
            "star": (
                "Here is a STAR method breakdown tailored for a Teacher:\n\n"
                "• **Situation**: Describe a classroom learning challenge (e.g. 30% of your class failing to grasp a critical algebra concept before an exam).\n"
                "• **Task**: Explain your objective (e.g. improve understanding, adjust lesson plan, help struggling students catch up).\n"
                "• **Action**: Specify actions *you* took (e.g. designed interactive math stations, integrated Google Classroom resources, held peer tutoring groups, adjusted instruction speed).\n"
                "• **Result**: Quantify outcomes (e.g. 95% of students passed the unit exam, average class test score increased from 68% to 82%).\n\n"
                "**Common Behavioral Questions for Education:**\n"
                "1. Tell me about a time you handled a difficult student behavior issue in class.\n"
                "2. Share an experience where you had to adapt your lesson plan on the fly to meet student needs.\n"
                "3. Describe a time you had to deliver critical student progress feedback to a resistant parent."
            ),
            "challenge": (
                "Here is a lesson planning challenge for a Teacher:\n\n"
                "**Scenario**: You are teaching a 5th-grade science class on ecosystems. You have 24 students, "
                "including 3 English Language Learners (ELL) and 2 students with IEPs. "
                "Outline a 50-minute lesson plan detailing your vocabulary accommodations, hands-on activities, "
                "and how you utilize Google Classroom to assess student understanding at the end of class.\n\n"
                "**Exercise**: Explain the difference between formative and summative assessments."
            ),
            "interview": (
                "Excellent! Let's start a simulated mock interview for a Classroom Teacher role.\n\n"
                "**Question 1**: Can you walk me through a unit plan you designed recently? "
                "What standards did you target, how did you accommodate diverse learners, and how did you measure student outcomes?\n\n"
                "Format your answer using the STAR structure, and I'll give you feedback!"
            ),
            "bullet": (
                "Here are high-impact resume bullets for a Teacher (X-Y-Z formula):\n\n"
                "• 'Instructed a classroom of 25+ diverse 8th-grade students, boosting state reading exam pass rates by 18%.'\n"
                "• 'Created a project-based STEM curriculum aligned with NGSS standards, improving quarterly student science assessments by an average of 14%.'"
            ),
            "keywords": (
                "For an Education role, our analyzer found that resumes often miss these vital keywords:\n\n"
                "• **Instructional Skills**: `Curriculum Development`, `Classroom Management`, `Lesson Planning`, `Student Outcomes`, `Differentiated Instruction`.\n"
                "• **Systems \u0026 Tech**: `Canvas LMS`, `Google Classroom`, `Individualized Education Program (IEP)`, `Formative Assessment`.\n\n"
                "Add these specifically to your teaching summaries."
            ),
            "quiz": {
                "question": "Which of the following describes the difference between formative and summative assessment in classroom theory?",
                "A": "Formative is graded; summative is ungraded.",
                "B": "Formative is used to monitor student learning and guide instruction in real-time; summative evaluates student learning at the end of an instructional unit against a standard.",
                "C": "Formative evaluates state standards; summative is used only for classroom homework.",
                "D": "Formative is conducted by external examiners; summative is built by the teacher.",
                "answer": "B",
                "explanation": "Formative assessments (like quizzes, exit tickets) are ongoing evaluations used to adjust teaching. Summative assessments (like final exams, state tests) evaluate overall learning achievements."
            },
            "projects": (
                "To build a strong profile for Education or curriculum designer roles:\n\n"
                "1. **Lesson Plan Library**: Compile 2 or 3 complete unit plans with worksheets, slides, and rubrics.\n"
                "2. **State Credentials Printout**: Keep a clean copy of educator licenses and test scores (like Praxis).\n"
                "3. **EdTech dashboards**: Detail interactive quizzes, slide decks, or Google Classroom modules you created.\n"
                "4. **Student Work Samples**: Provide anonymized work samples showing improvement from initial drafts to final products."
            ),
            "resources": (
                "I recommend these structured resources for education candidates:\n\n"
                "1. **Edutopia**: Teaching strategies, classroom tips, and pedagogical case studies.\n"
                "2. **NEA (National Education Association)**: Professional standards and lesson planning libraries.\n"
                "3. **Canvas Community**: Best practice forums and webinars for LMS users.\n"
                "4. **Class Dojo**: Guides and tools for positive behavior reinforcements."
            )
        }
    },
    "design": {
        "base_ats": 72,
        "base_quality": 74,
        "strengths": [
            "Creative visual descriptions of layout and typography",
            "Good representation of design tools (Figma, Adobe)",
            "Clear understanding of design systems"
        ],
        "weaknesses": [
            "Missing digital portfolio hyperlink in the header",
            "Lacks project scale or client budget metrics",
            "Tool proficiencies are listed without experience context"
        ],
        "recommendations": [
            "Add a prominent clickable portfolio link to your resume header",
            "Include client project values, budget sizes, or audience metrics",
            "Group skills into UI/UX, Print, 3D, or Drafting categories"
        ],
        "missing_keywords": [
            "Typography",
            "Layout",
            "Wireframing",
            "Figma",
            "AutoCAD",
            "Revit",
            "User Interface (UI)",
            "User Experience (UX)",
            "3D Modeling",
            "Design Systems"
        ],
        "executive_summary": (
            "This resume targets the Design/Architecture field and indicates visual capability and tool competency. "
            "To improve placement rates, the resume needs a visible online portfolio link, details on project budget/square footage scopes, and clear tool certifications."
        ),
        "section_scores": [
            {"name": "Portfolio Quality", "score": 50, "feedback": "Missing a clickable portfolio URL in the header. Crucial for design reviews.", "has_section": False},
            {"name": "Creative Execution", "score": 78, "feedback": "Visual design details and CAD modeling are described well.", "has_section": True},
            {"name": "Tool Proficiency", "score": 75, "feedback": "AutoCAD/Figma mentioned. Specify advanced features or certification statuses.", "has_section": True},
            {"name": "Project Scope & Scale", "score": 60, "feedback": "Lacks square footage, project value, or client budget sizes.", "has_section": True},
            {"name": "Education & Certifications", "score": 80, "feedback": "Degree in Fine Arts or Architecture is well represented.", "has_section": True}
        ],
        "keyword_intelligence": [
            {"category": "Design Methodologies", "present": ["Layout"], "missing": ["Typography", "Wireframing", "Design Systems"]},
            {"category": "Professional Tools", "present": ["Figma"], "missing": ["Adobe Creative Suite", "AutoCAD", "Revit Architecture"]},
            {"category": "Project Operations", "present": [], "missing": ["Building Regulations", "Schematic Design", "3D Modeling"]}
        ],
        "impact_metrics": [
            {"bullet": "Designed websites and graphics for clients.", "is_quantified": False, "suggestion": "Quantify: 'Designed 12+ custom responsive website layouts in Figma, increasing client conversion rates by 22%.'"},
            {"bullet": "Drafted building plans for residential projects.", "is_quantified": False, "suggestion": "Quantify: 'Drafted full construction documents in AutoCAD for 5 custom residential projects (up to 8,000 sq ft), ensuring local code compliance.'"}
        ],
        "red_flags": [
            {"issue": "No portfolio link found", "severity": "High", "fix": "Place your online design portfolio (Behance, Dribbble, personal website) in your header details immediately."},
            {"issue": "Lack of client project values or scope scale", "severity": "Medium", "fix": "State the dollar values or square footage of projects you drafted or designed."}
        ],
        "career_coach_narrative": (
            "Design is visual. A resume without a portfolio link is a non-starter. Add a clean Behance, Dribbble, or site link to your header today. "
            "Highlight the scale of your work (e.g. 'managed redesign for 200k MAU app' or 'drafted 10k sq ft commercial building') to show scope capability."
        ),
        "skills": [
            "Typography & Layout",
            "Figma Prototyping",
            "Adobe Creative Suite",
            "UX Research & Wireframing",
            "CAD Drafting (AutoCAD/Revit)",
            "3D Modeling",
            "Design Systems",
            "Portfolio Development"
        ],
        "adjacent_roles": [
            {"role_name": "UI/UX Designer", "fit_score": 90, "reason": "Your Figma and wireframing credentials align perfectly with standard UI/UX design.", "skills_needed": ["Design Systems", "User Testing"]},
            {"role_name": "Graphic Designer", "fit_score": 85, "reason": "Strong layout and typography records. Ready for digital marketing layouts.", "skills_needed": ["Adobe Photoshop/Illustrator", "Branding"]},
            {"role_name": "Architect", "fit_score": 75, "reason": "CAD and Revit drawing skills, targets architectural design firms.", "skills_needed": ["State Architecture License", "Building Regulations"]},
            {"role_name": "Creative Director", "fit_score": 68, "reason": "Requires coordination of designers and managing visual campaigns for clients.", "skills_needed": ["Stakeholder Management", "Project Budgeting"]}
        ],
        "roadmap": {
            "plan_30_day": [
                {"week": 1, "focus": "Figma Prototyping", "tasks": ["Master auto-layout and components in Figma", "Build interactive mockups for a mobile landing page"], "resources": ["Figma Help Center Guides"]},
                {"week": 2, "focus": "Typography & Grid", "tasks": ["Study layout grids and typographic hierarchies", "Analyze typography choices in 3 major design projects"], "resources": ["Thinking with Type book"]},
                {"week": 3, "focus": "Adobe Creative Suite", "tasks": ["Practice creating vector layouts in Illustrator", "Master basic photo retouching in Photoshop"], "resources": ["Adobe Classroom in a Book"]},
                {"week": 4, "focus": "Month 1 Review", "tasks": ["Build 3 separate custom templates in Figma", "Register online design portfolio profile"], "resources": ["Behance/Dribbble guide"]}
            ],
            "plan_60_day": [
                {"week": 5, "focus": "UX Research", "tasks": ["Design a user testing questionnaire", "Conduct user testing on 3 prototypes and catalog results"], "resources": ["Nielsen Norman Group UX articles"]},
                {"week": 6, "focus": "CAD Blueprint Drafting", "tasks": ["Study AutoCAD drawing scale configurations", "Draft a floor plan layout in AutoCAD"], "resources": ["AutoCAD official tutorials"]},
                {"week": 7, "focus": "Revit Architecture", "tasks": ["Learn how to place walls and components in Revit 3D", "Generate a basic building section layout"], "resources": ["Autodesk Revit training guides"]},
                {"week": 8, "focus": "Month 2 Design Review", "tasks": ["Ask a senior designer to critique your Figma/Revit drafts", "Apply modifications based on reviews"], "resources": ["Design critique checklist"]}
            ],
            "plan_90_day": [
                {"week": 9, "focus": "Design Systems", "tasks": ["Create a custom visual library of buttons, forms, and icons", "Define spacing guidelines for developer handoff"], "resources": ["Design Systems Repo"]},
                {"week": 10, "focus": "Building Codes", "tasks": ["Study ADA accessibility requirements for layouts or sites", "Check local height limits for site blueprints"], "resources": ["ICC Building codes library"]},
                {"week": 11, "focus": "Portfolio Sourcing", "tasks": ["Curate 3 complete case studies with sketches, outlines, and final assets", "Apply to design studio jobs"], "resources": ["Dribbble Jobs Portal"]},
                {"week": 12, "focus": "Final Resume Upload", "tasks": ["Add your Behance/Dribbble link to contact details and PDF header", "Finalize design resume"], "resources": ["Design Resume templates"]}
            ],
            "milestones": [
                "Master Figma components and setup Behance/Dribbble portfolio accounts (Week 4)",
                "Complete AutoCAD drafting and Revit 3D modeling workshops (Week 8)",
                "Publish a curated design portfolio showing detailed case studies (Week 12)"
            ]
        },
        "coaching": {
            "star": (
                "Here is a STAR method breakdown tailored for a Designer:\n\n"
                "• **Situation**: Describe a visual or layout challenge (e.g. client app experiencing a 40% bounce rate on registration page).\n"
                "• **Task**: Explain your objective (e.g. redesign user flow, improve visual hierarchy, design responsive templates).\n"
                "• **Action**: Specify actions *you* took (e.g. conducted UX research, drew wireframes, built interactive Figma prototypes, ran user tests, updated typography layouts).\n"
                "• **Result**: Quantify outcomes (e.g. registration completion rates increased by 28% and user ratings improved over Q3).\n\n"
                "**Common Behavioral Questions for Design:**\n"
                "1. Tell me about a time a client rejected your design concepts. How did you respond?\n"
                "2. Share an experience where you had to collaborate with developer teams to hand off assets.\n"
                "3. Describe a scenario where user testing data changed your entire layout strategy."
            ),
            "challenge": (
                "Here is a design case challenge for a Designer:\n\n"
                "**Scenario**: A fintech client wants to redesign their bank statement dashboard. "
                "How do you approach the redesign? Detail your user research steps, wireframing iterations, "
                "typographic choices, and how you establish a reusable design system in Figma for cards and tables.\n\n"
                "**Exercise**: Explain the difference between serif and sans-serif typography and when to use each."
            ),
            "interview": (
                "Excellent! Let's start a simulated mock interview for a UI/UX Designer role.\n\n"
                "**Question 1**: Can you walk me through a case study in your portfolio? "
                "What was the user problem, how did you iterate on the designs, and how did you measure final effectiveness?\n\n"
                "Format your answer using the STAR structure, and I'll give you feedback!"
            ),
            "bullet": (
                "Here are high-impact resume bullets for a Designer (X-Y-Z formula):\n\n"
                "• 'Designed new mobile app interfaces in Figma, reducing registration bounce rates by 22% over 3 months.'\n"
                "• 'Drafted construction documents for 5 residential architecture projects in Revit, ensuring 100% compliance with local building regulations.'"
            ),
            "keywords": (
                "For a Design role, our analyzer found that resumes often miss these vital keywords:\n\n"
                "• **Design Skills**: `Typography`, `Visual Layout`, `Wireframing`, `Design Systems`, `3D Modeling`.\n"
                "• **Tools \u0026 Tech**: `Figma`, `AutoCAD`, `Revit`, `Adobe Creative Suite`, `User Interface (UI)`, `User Experience (UX)`.\n\n"
                "Add these specifically to your project bullets."
            ),
            "quiz": {
                "question": "In visual design, what does the term 'white space' refer to and why is it used?",
                "A": "Printing layouts with white ink to reduce cost.",
                "B": "The negative or empty space between visual elements, used to improve readability and focus.",
                "C": "Creating borders around images to align them on the page.",
                "D": "Ensuring all text uses white color fonts on dark backgrounds.",
                "answer": "B",
                "explanation": "White space (or negative space) is the empty area around elements. It provides breathing room, reduces cognitive overload, and guides the viewer's focus."
            },
            "projects": (
                "To build a strong profile for Design or Architecture roles:\n\n"
                "1. **Digital Portfolio Link**: Ensure Behance, Dribbble, or a personal website link is clickable in your header.\n"
                "2. **Case Histories**: Structure projects showing: Sketches -> Wireframes -> Prototypes -> User Feedback -> Final Design.\n"
                "3. **CAD drawings collections**: Include PDF printouts of floor plans or building elevations (scale metrics visible).\n"
                "4. **Interactive prototypes**: Link directly to active Figma prototype sharing links."
            ),
            "resources": (
                "I recommend these structured resources for design candidates:\n\n"
                "1. **Nielsen Norman Group**: Standard reports and articles on user experience research.\n"
                "2. **Interaction Design Foundation (IxDF)**: Courses on design thinking and UI guidelines.\n"
                "3. **Figma Academy**: Advanced tutorials for building component-based libraries.\n"
                "4. **Autodesk University**: Free video tutorials for AutoCAD and Revit operators."
            )
        }
    },
    "engineering": {
        "base_ats": 75,
        "base_quality": 78,
        "strengths": [
            "Clear focus on industrial safety and OSHA guidelines",
            "Detailed CAD drafting and mechanical/civil structures details",
            "Strong mathematical modeling and physical testing records"
        ],
        "weaknesses": [
            "Lacks project budget metrics or infrastructure sizes",
            "Missing hardware modeling software (SolidWorks, ANSYS) in skills list",
            "No clear listing of FE/PE licensing credentials"
        ],
        "recommendations": [
            "Include dollar values of project budgets and physical dimensions",
            "Add specialized simulation software (SolidWorks, MATLAB, ANSYS)",
            "Clearly display FE (Fundamentals of Engineering) or PE exam status"
        ],
        "missing_keywords": [
            "CAD Design",
            "Structural Analysis",
            "System Testing",
            "Thermodynamics",
            "MATLAB",
            "FEA",
            "Circuit Design",
            "Project Management",
            "SolidWorks",
            "ANSYS"
        ],
        "executive_summary": (
            "This resume targets Civil, Mechanical, or Electrical Engineering roles and shows core scientific capability. "
            "To attract top manufacturing or construction firms, the candidate should highlight FE/PE licensure, "
            "quantify physical project scales and budgets, and detail specific software simulation packages."
        ),
        "section_scores": [
            {"name": "Engineering Core", "score": 78, "feedback": "Structural or mechanical fundamentals are well-described.", "has_section": True},
            {"name": "Simulation & Modeling", "score": 70, "feedback": "SolidWorks or CAD present, but missing finite element analysis (FEA).", "has_section": True},
            {"name": "Certifications & Licensure", "score": 45, "feedback": "FE (Fundamentals of Engineering) or PE exam status is missing.", "has_section": False},
            {"name": "Project Management", "score": 65, "feedback": "Lacks team size or budget size for engineering projects.", "has_section": True},
            {"name": "Education", "score": 88, "feedback": "BS in Mechanical/Civil/Electrical Engineering from accredited school.", "has_section": True}
        ],
        "keyword_intelligence": [
            {"category": "Core Engineering", "present": ["System Testing"], "missing": ["CAD Design", "Structural Analysis", "Thermodynamics"]},
            {"category": "Analysis Software", "present": ["MATLAB"], "missing": ["SolidWorks", "ANSYS (FEA)", "AutoCAD Electrical"]},
            {"category": "Professional Certs", "present": [], "missing": ["FE Exam Pass", "PE License", "Six Sigma Green Belt"]}
        ],
        "impact_metrics": [
            {"bullet": "Created 3D models for mechanical parts.", "is_quantified": False, "suggestion": "Quantify: 'Developed 3D models for 15+ mechanical components in SolidWorks, reducing production defects by 12%.'"},
            {"bullet": "Supervised construction site activities.", "is_quantified": False, "suggestion": "Quantify: 'Coordinated site operations for a $5M wastewater facility upgrade, managing 8 contractors and maintaining 100% OSHA compliance.'"}
        ],
        "red_flags": [
            {"issue": "Missing FE/PE licensure status", "severity": "High", "fix": "Add your EIT (Engineer-in-Training) or PE license status next to your name or in your summary."},
            {"issue": "Lack of simulation software details (ANSYS, MATLAB, SolidWorks)", "severity": "Medium", "fix": "Add specialized engineering simulation tools to your skills list."}
        ],
        "career_coach_narrative": (
            "Industrial recruiters check for physical scale and safety compliance. State if you are EIT certified or PE licensed. "
            "Detail the modeling software you use (like SolidWorks, ANSYS) and list the physical dimensions or budgets (e.g., '$3M project scale') of your projects."
        ),
        "skills": [
            "CAD Modeling (SolidWorks)",
            "Finite Element Analysis (FEA)",
            "Structural Analysis",
            "System Testing & Diagnostics",
            "MATLAB Programming",
            "OSHA Safety Compliance",
            "Project Engineering",
            "FE Exam Preparation"
        ],
        "adjacent_roles": [
            {"role_name": "Mechanical Engineer", "fit_score": 90, "reason": "Your modeling and CAD foundation matches mechanical design positions.", "skills_needed": ["SolidWorks CAD", "Finite Element Analysis (FEA)"]},
            {"role_name": "CAD Designer / Engineer", "fit_score": 82, "reason": "Requires high drafting volume and drawing control management.", "skills_needed": ["AutoCAD 2D/3D", "GD&T Standards"]},
            {"role_name": "Project Engineer", "fit_score": 75, "reason": "Coordination of construction or assembly logistics, matches project records.", "skills_needed": ["Project Schedules", "Vendor Auditing"]},
            {"role_name": "Operations Safety Engineer", "fit_score": 62, "reason": "Focuses on safety compliance (OSHA) and reducing plant incident rates.", "skills_needed": ["OSHA Certifications", "Root Cause Analysis"]}
        ],
        "roadmap": {
            "plan_30_day": [
                {"week": 1, "focus": "SolidWorks Modeling", "tasks": ["Master advanced sketching and parts modeling in SolidWorks", "Model 5 custom structural parts with tight tolerances"], "resources": ["SolidWorks Essentials Course"]},
                {"week": 2, "focus": "Geometric Dimensioning", "tasks": ["Study GD&T guidelines and symbols", "Practice drafting drawings showing dimensional tolerances"], "resources": ["ASME Y14.5 GD&T handbook"]},
                {"week": 3, "focus": "FE Exam Prep", "tasks": ["Review engineering math and ethics questions for FE Exam", "Practice calculator speed runs"], "resources": ["NCEES FE Exam practice manual"]},
                {"week": 4, "focus": "Month 1 Review", "tasks": ["Draft construction drawings for a custom bracket", "Review local engineering licensing rules"], "resources": ["NCEES Board site"]}
            ],
            "plan_60_day": [
                {"week": 5, "focus": "ANSYS Simulations", "tasks": ["Learn basic mesh generation in ANSYS FEA", "Run structural stress simulations on a parts design"], "resources": ["ANSYS Academic Learning Portal"]},
                {"week": 6, "focus": "MATLAB Scripts", "tasks": ["Write MATLAB scripts to solve physics equations", "Generate plots showing design parameters"], "resources": ["MathWorks MATLAB Academy"]},
                {"week": 7, "focus": "OSHA Regulations", "tasks": ["Review OSHA 1910 safety guidelines for factories", "Draft a mock site hazard report"], "resources": ["OSHA Safety Library"]},
                {"week": 8, "focus": "Month 2 Design Review", "tasks": ["Run sensitivity testing on stress simulations", "Audit CAD files for assembly clashes"], "resources": ["Clash detection guides"]}
            ],
            "plan_90_day": [
                {"week": 9, "focus": "Project Scheduling", "tasks": ["Learn how to build Gantt chart schedules in MS Project", "Draft budget projections for a mechanical build"], "resources": ["PMI Project Scheduling guides"]},
                {"week": 10, "focus": "Manufacturing Methods", "tasks": ["Study sheet metal forming and CNC programming rules", "Design parts tailored for CNC processing"], "resources": ["Machinery's Handbook"]},
                {"week": 11, "focus": "Associate Job Hunt", "tasks": ["Apply to engineering firms or manufacturing plant jobs", "Practice mock technical engineering cases"], "resources": ["Engineeringjobs.com Portal"]},
                {"week": 12, "focus": "Final Portfolio", "tasks": ["Organize CAD renders, FE mock scores, and project sheets", "Finalize engineering resume"], "resources": ["Engineering Resume guidelines"]}
            ],
            "milestones": [
                "Master SolidWorks parts modeling and register for the FE Exam (Week 4)",
                "Complete ANSYS structural stress modeling and MATLAB scripting modules (Week 8)",
                "Submit engineering applications with detailed CAD case study reports (Week 12)"
            ]
        },
        "coaching": {
            "star": (
                "Here is a STAR method breakdown tailored for a Mechanical/Civil Engineer:\n\n"
                "• **Situation**: Describe a structural or physical failure challenge (e.g. key bracket cracking during system stress tests).\n"
                "• **Task**: Explain your objective (e.g. redesign part, reduce stress, maintain weight, coordinate safety audit).\n"
                "• **Action**: Specify actions *you* took (e.g. ran ANSYS FEA simulations, identified stress hotspots, updated material specifications, modeled new bracket in SolidWorks).\n"
                "• **Result**: Quantify outcomes (e.g. reduced peak stress by 35% while keeping weight neutral, parts successfully passed following testing cycles).\n\n"
                "**Common Behavioral Questions for Engineering:**\n"
                "1. Tell me about a time you noticed an engineering safety hazard on site. How did you react?\n"
                "2. Share a scenario where you had to adjust a design to accommodate tight manufacturing budgets.\n"
                "3. Describe a time you had to coordinate workflows with external fabrication contractors."
            ),
            "challenge": (
                "Here is a mechanical engineering challenge for an aspiring Engineer:\n\n"
                "**Scenario**: You are designing a load-bearing aluminum bracket for a physical assembly. "
                "The bracket faces a cyclic load of 5kN. How do you design it? "
                "Detail your material selection (e.g. Al 6061-T6 vs steel), Wöhler fatigue curves, "
                "how you model the bracket in SolidWorks, and how you set up meshing parameters in ANSYS for a static stress test.\n\n"
                "**Exercise**: Explain the difference between yield strength and ultimate tensile strength."
            ),
            "interview": (
                "Excellent! Let's start a simulated mock interview for a Mechanical Design Engineer role.\n\n"
                "**Question 1**: Can you walk me through a physical product you designed? "
                "What were the structural constraints, how did you model and simulate performance, and how did you verify the final build?\n\n"
                "Format your answer using the STAR structure, and I'll give you feedback!"
            ),
            "bullet": (
                "Here are high-impact resume bullets for an Engineer (X-Y-Z formula):\n\n"
                "• 'Modeled 20+ mechanical components in SolidWorks for a physical assembly, reducing parts failure rates by 18% during stress testing.'\n"
                "• 'Coordinated site construction logistics for a $2M civil drainage project, managing 6 sub-contractors and maintaining 100% safety standards.'"
            ),
            "keywords": (
                "For an Engineering role, our analyzer found that resumes often miss these vital keywords:\n\n"
                "• **Engineering Skills**: `CAD Design`, `Structural Analysis`, `Thermodynamics`, `System Testing`, `Project Management`.\n"
                "• **Software \u0026 Tech**: `SolidWorks`, `MATLAB`, `ANSYS (FEA)`, `OSHA Compliance`, `GD\u0026T`.\n\n"
                "Add these specifically to your project bullets."
            ),
            "quiz": {
                "question": "In material science, what is the significance of the yield point on a stress-strain curve?",
                "A": "It represents the point where the material breaks completely.",
                "B": "It marks the transition from elastic deformation (reversible) to plastic deformation (permanent).",
                "C": "It is the point of maximum stress the material can support.",
                "D": "It represents the point where thermal expansion begins.",
                "answer": "B",
                "explanation": "The yield point indicates where elastic behavior ends. Any stress beyond this point causes permanent, plastic deformation of the material."
            },
            "projects": (
                "To build a strong profile for Engineering or manufacturing roles:\n\n"
                "1. **CAD Modeling Portfolio**: Create a slide deck showing 3D renders, drawings, and stress simulation plots.\n"
                "2. **FE Exam status**: List your EIT (Engineer-in-Training) certificate details and registration numbers.\n"
                "3. **OSHA certifications**: Add 10-hour or 30-hour OSHA safety credentials to your resume summary.\n"
                "4. **Assembly Guidelines**: Write step-by-step setup guides or SOP sheets showing how to assemble parts you designed."
            ),
            "resources": (
                "I recommend these structured resources for engineering candidates:\n\n"
                "1. **ASME Learning**: Professional development seminars and mechanical code updates.\n"
                "2. **ANSYS Innovation Courses**: Free video training on physics simulations and meshing.\n"
                "3. **NCEES Portal**: Practice tests and guidelines for the FE and PE examinations.\n"
                "4. **Machinery's Handbook**: Standard reference manual for dimensioning, tolerances, and thread details."
            )
        }
    },
    "technology": {
        "base_ats": 72,
        "base_quality": 74,
        "strengths": [
            "Clear professional structure",
            "Core skills explicitly detailed",
            "No critical parsing errors detected"
        ],
        "weaknesses": [
            "Lacks strong action-oriented metrics (e.g., improved load times by X%)",
            "Missing critical keywords for the target position",
            "Project descriptions are too brief and technology stacks aren't explicit"
        ],
        "recommendations": [
            "Rewrite project bullet points using the STAR method (Situation, Task, Action, Result).",
            "Incorporate missing industry keywords to pass target screening filters.",
            "Add a dedicated 'Tools & Methodologies' section specifying Git, Agile/Scrum, and Docker."
        ],
        "missing_keywords": [
            "CI/CD Pipelines",
            "TypeScript",
            "Docker",
            "System Design",
            "RESTful APIs",
            "Unit Testing"
        ],
        "executive_summary": (
            "This resume targets the technology role and demonstrates a foundational technical profile. "
            "The document structure is readable but lacks quantified achievements and advanced role-specific keywords. "
            "With targeted optimizations — particularly around measurable impact statements and expanded toolchain depth — "
            "this resume can significantly improve its ATS pass rate and recruiter recall."
        ),
        "section_scores": [
            {"name": "Professional Summary", "score": 72, "feedback": "Present and clearly written, but could be more concise and role-targeted with direct impact claims.", "has_section": True},
            {"name": "Work Experience", "score": 65, "feedback": "Experience listed but most bullets use passive voice. Rewrite using strong action verbs (e.g., 'Architected', 'Scaled', 'Reduced') with specific outcomes.", "has_section": True},
            {"name": "Education", "score": 85, "feedback": "Well-structured with degree, institution, and dates clearly present. Consider adding relevant coursework or GPA if above 3.5.", "has_section": True},
            {"name": "Projects", "score": 60, "feedback": "Projects are listed but descriptions are too generic. Add tech stacks used and link to GitHub repositories.", "has_section": True},
            {"name": "Skills", "score": 78, "feedback": "Good breadth of skills listed. Consider grouping by category (Languages, Frameworks, Tools) for faster scanning.", "has_section": True},
            {"name": "Certifications", "score": 30, "feedback": "No certifications detected. Adding relevant industry certificates (e.g., AWS, GCP, or Coursera ML) significantly boosts credibility.", "has_section": False}
        ],
        "keyword_intelligence": [
            {"category": "Programming Languages", "present": ["Python"], "missing": ["TypeScript", "Go"]},
            {"category": "Frameworks & Libraries", "present": ["React", "FastAPI"], "missing": ["Next.js", "GraphQL"]},
            {"category": "DevOps & Cloud", "present": ["Git"], "missing": ["Docker", "Kubernetes", "Terraform"]},
            {"category": "System Design", "present": ["RESTful APIs"], "missing": ["System Design", "CI/CD Pipelines", "Unit Testing"]}
        ],
        "impact_metrics": [
            {"bullet": "Developed a web application that improved user retention.", "is_quantified": False, "suggestion": "Quantify: 'Developed React dashboard reducing user churn by 18% (from 340 to 278 MAU over Q3 2024).'"},
            {"bullet": "Worked on backend API integrations for third-party services.", "is_quantified": False, "suggestion": "Quantify: 'Integrated 6 third-party REST APIs (Stripe, Twilio, SendGrid), reducing manual ops workflows by 40%.'"},
            {"bullet": "Collaborated with a cross-functional team to deliver features on schedule.", "is_quantified": False, "suggestion": "Strengthen: 'Coordinated with 4-person Agile team (2-week sprints) to ship 12 features, achieving 97% on-time delivery rate.'"}
        ],
        "red_flags": [
            {"issue": "No GitHub or portfolio URL found", "severity": "High", "fix": "Add a GitHub link in your header. Hiring managers for tech roles expect a code portfolio."},
            {"issue": "Generic skills section — no skill grouping or proficiency level", "severity": "Medium", "fix": "Group skills by category: Languages (Python, JS), Frameworks (React, FastAPI), Tools (Docker, Git)."},
            {"issue": "No quantified achievements detected in experience bullets", "severity": "High", "fix": "Apply the XYZ formula: Accomplished [X] as measured by [Y] by doing [Z]."}
        ],
        "career_coach_narrative": (
            "Your resume shows genuine potential for a technology role, but it currently reads as a list of responsibilities rather than a story of impact. "
            "Recruiters spend 7 seconds on an initial scan — your first 3 bullets must immediately signal value. "
            "I recommend you: (1) Lead every bullet with a quantified outcome, (2) Add your GitHub to the header today, "
            "(3) Create a targeted 'Skills' section grouped by category, and (4) Add one strong certification. "
            "These 4 changes alone could move you from 62nd to 85th percentile in ATS rankings for your target market."
        ),
        "skills": [
            "Python Programming",
            "System Design",
            "Cloud Infrastructure (AWS/GCP)",
            "Docker Containerization",
            "CI/CD Pipelines",
            "Git Version Control",
            "RESTful APIs",
            "SQL & Databases"
        ],
        "adjacent_roles": [
            {"role_name": "Software Engineer", "fit_score": 90, "reason": "Your coding and version control foundation matches software engineer positions.", "skills_needed": ["System Design", "Cloud Infrastructure (AWS/GCP)"]},
            {"role_name": "AI Engineer", "fit_score": 80, "reason": "Requires connecting software engineering with model deployments and vector stores.", "skills_needed": ["Vector Databases", "LangChain", "Gemini API"]},
            {"role_name": "DevOps Engineer", "fit_score": 75, "reason": "Focuses on build automations and cloud server orchestrations.", "skills_needed": ["Docker", "Kubernetes", "CI/CD Pipelines"]},
            {"role_name": "Full-Stack Developer", "fit_score": 85, "reason": "Strong backend and database skills, targets responsive web applications.", "skills_needed": ["TypeScript", "React", "Node.js"]}
        ],
        "roadmap": {
            "plan_30_day": [
                {"week": 1, "focus": "Foundations", "tasks": ["Read official guides", "Build syntax exercises"], "resources": ["Official documentation"]},
                {"week": 2, "focus": "Core Libraries", "tasks": ["Configure environments", "Develop mini-projects using libraries"], "resources": ["Interactive coding tutorials"]},
                {"week": 3, "focus": "Advanced Syntax", "tasks": ["Implement performance enhancements", "Run local test suites"], "resources": ["Advanced guides"]},
                {"week": 4, "focus": "Milestone Showcase", "tasks": ["Compile all concepts into a showcase app", "Upload code to GitHub"], "resources": ["GitHub portfolio guidelines"]}
            ],
            "plan_60_day": [
                {"week": 5, "focus": "Databases", "tasks": ["Understand schema design", "Write queries and configurations"], "resources": ["SQLBolt interactive tutorial"]},
                {"week": 6, "focus": "API Integrations", "tasks": ["Build REST API connecting the modules", "Handle form validations"], "resources": ["FastAPI documentation"]},
                {"week": 7, "focus": "Authentication", "tasks": ["Implement token-based auth", "Configure user registration validations"], "resources": ["Auth security guides"]},
                {"week": 8, "focus": "Deployment", "tasks": ["Deploy full-stack app to a hosting service", "Run integration tests"], "resources": ["Deploy guides"]}
            ],
            "plan_90_day": [
                {"week": 9, "focus": "Containers", "tasks": ["Write dockerfiles", "Define volume storage binds"], "resources": ["Docker guides"]},
                {"week": 10, "focus": "CI/CD Pipelines", "tasks": ["Configure GitHub Actions workflows", "Implement automated code linters"], "resources": ["GitHub Actions documentation"]},
                {"week": 11, "focus": "System Design", "tasks": ["Review MVC, PubSub patterns", "Draw system architecture diagrams"], "resources": ["System design primer"]},
                {"week": 12, "focus": "Capstone Review", "tasks": ["Finalize capstone build", "Prepare resume details"], "resources": ["Resume optimization sheets"]}
            ],
            "milestones": [
                "Master core competencies in syntax and basic styling (Week 4)",
                "Successfully build and deploy database-backed web applications (Week 8)",
                "Package and containerize applications with automated build pipelines (Week 12)"
            ]
        },
        "coaching": {
            "star": (
                "Here is a STAR method breakdown tailored for a Software Engineer:\n\n"
                "• **Situation**: Describe a challenging technical system issue (e.g. critical API endpoint experiencing severe latency spikes under peak load).\n"
                "• **Task**: Explain your objective (e.g. diagnose bottleneck, refactor code, optimize DB query, reduce load).\n"
                "• **Action**: Specify actions *you* took (e.g. ran EXPLAIN ANALYZE on slow queries, added Redis caching, refactored endpoint loops, added indices).\n"
                "• **Result**: Quantify outcomes (e.g. reduced response times from 3.2s to 150ms, decreased CPU utilization by 40%, and supported 10k additional MAU).\n\n"
                "**Common Behavioral Questions for Tech:**\n"
                "1. Tell me about a time you had to resolve a critical production bug under pressure.\n"
                "2. Share an experience where you had to coordinate a complex refactor with multiple team developers.\n"
                "3. Describe a scenario where a technology limitation forced you to adapt your system design plans."
            ),
            "challenge": (
                "Here is a systems design challenge for a Software Engineer:\n\n"
                "• **Problem**: Design a highly available URL shortening service like bit.ly.\n"
                "• **Requirements**: Discuss hash generation (base62), database selection (SQL vs NoSQL), scaling strategy, redirect latency caching, and metrics analytics.\n\n"
                "• **Exercise**: Explain how a distributed lock works using Redis and why it is used to avoid race conditions."
            ),
            "interview": (
                "Excellent! Let's start a simulated mock interview for a Software Engineer role.\n\n"
                "**Question 1**: Can you walk me through a complex technical system you engineered recently? "
                "Describe the architecture, discuss trade-offs you made, and explain how you measured performance.\n\n"
                "Format your answer using the STAR structure, and I'll give you feedback!"
            ),
            "bullet": (
                "Here are high-impact resume bullets for a Software Engineer (X-Y-Z formula):\n\n"
                "• 'Re-architected monolithic API endpoints into asynchronous Node.js microservices, boosting throughput from 2k to 15k requests/sec while reducing latency by 60%.'\n"
                "• 'Configured automated CI/CD deployment pipelines on AWS using GitHub Actions, cutting release deployment cycles from 4 days to 15 minutes.'"
            ),
            "keywords": (
                "For a Technology role, our analyzer found that resumes often miss these vital keywords:\n\n"
                "• **Coding \u0026 Design**: `System Design`, `Microservices`, `RESTful APIs`, `Databases`, `Unit Testing`.\n"
                "• **Tools \u0026 DevOps**: `Docker`, `Kubernetes`, `CI/CD Pipelines`, `AWS / GCP`, `Git Version Control`.\n\n"
                "Add these specifically to your project bullets."
            ),
            "quiz": {
                "question": "Which of the following database isolation levels offers the highest level of protection against concurrency anomalies?",
                "A": "Read Uncommitted",
                "B": "Read Committed",
                "C": "Repeatable Read",
                "D": "Serializable",
                "answer": "D",
                "explanation": "Serializable isolation level is the highest level. It guarantees that the concurrent execution of transactions produces the same state as if they were run serially (one after another)."
            },
            "projects": (
                "To build a strong profile for Software Engineering or Developer roles:\n\n"
                "1. **Code Repository**: Link directly to a clean GitHub profile containing active project repositories.\n"
                "2. **Testing Coverage**: Provide unit testing suites showing high test coverage (aim for 80%+).\n"
                "3. **Production Deployments**: Highlight live, accessible URLs where reviewers can interact with your applications.\n"
                "4. **Detailed Readmes**: Include system flowcharts, database diagrams, and simple installation instructions."
            ),
            "resources": (
                "I recommend these structured resources for technology candidates:\n\n"
                "1. **freeCodeCamp**: Free interactive certifications for coding stacks.\n"
                "2. **Frontend Masters / Udemy**: Advanced workshops for web developers.\n"
                "3. **ByteByteGo / System Design Primer**: Detailed guides for system design interviews.\n"
                "4. **LeetCode**: Practice problems for algorithm and data structure speed runs."
            )
        }
    }
}
