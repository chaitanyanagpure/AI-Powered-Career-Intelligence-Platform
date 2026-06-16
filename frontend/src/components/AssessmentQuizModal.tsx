import React, { useState } from 'react';
import {
  X, ChevronRight, ChevronLeft, Sparkles, RefreshCw,
  Brain, Target, BookOpen, Zap, CheckCircle2, Plus
} from 'lucide-react';
import API from '../utils/api';

// ─── Constants ────────────────────────────────────────────────────────────────

const SKILL_OPTIONS: Record<string, string[]> = {
  'Languages': ['Python', 'JavaScript', 'TypeScript', 'Java', 'C++', 'Go', 'Rust', 'SQL', 'R'],
  'Frontend': ['React', 'Next.js', 'Vue', 'Angular', 'HTML/CSS', 'Tailwind CSS', 'Redux'],
  'Backend': ['Node.js', 'FastAPI', 'Django', 'Flask', 'Spring Boot', 'Express', 'GraphQL'],
  'AI / ML': ['Machine Learning', 'Deep Learning', 'PyTorch', 'TensorFlow', 'LangChain', 'OpenAI API', 'RAG', 'Vector Databases'],
  'DevOps & Cloud': ['Docker', 'Kubernetes', 'AWS', 'GCP', 'Azure', 'CI/CD', 'Terraform', 'GitHub Actions'],
  'Data': ['Pandas', 'NumPy', 'SQL', 'Spark', 'Tableau', 'Power BI', 'dbt'],
  'Tools': ['Git', 'Linux', 'Postman', 'Figma', 'Jira', 'Agile/Scrum'],
};

const ROLE_OPTIONS = [
  'Software Engineer', 'AI Engineer', 'Machine Learning Engineer',
  'Data Scientist', 'Full-Stack Developer', 'DevOps Engineer',
  'Product Manager', 'Business Analyst', 'Backend Engineer', 'Frontend Engineer',
];

const EDUCATION_OPTIONS = [
  'High School Diploma',
  'Associate Degree',
  "Bachelor's Degree (Computer Science / Engineering)",
  "Bachelor's Degree (Other)",
  "Master's Degree (CS / AI / Data Science)",
  "Master's Degree (Other)",
  'PhD',
  'Bootcamp / Self-Taught',
];

const INTEREST_OPTIONS = [
  'Building AI / LLM Applications', 'Full-Stack Web Development', 'Cloud Infrastructure & DevOps',
  'Data Analysis & Visualization', 'Mobile App Development', 'Open Source Contribution',
  'System Design & Architecture', 'Machine Learning Research', 'Product Strategy',
  'Cybersecurity', 'Blockchain / Web3', 'Game Development',
];

// ─── Sub-components ───────────────────────────────────────────────────────────

const StepDot = ({ active, done, idx }: { active: boolean; done: boolean; idx: number }) => (
  <div className={`w-7 h-7 rounded-full flex items-center justify-center font-bold text-xs transition-all duration-300
    ${done ? 'bg-emerald-500 text-white' : active ? 'bg-brand-600 text-white ring-2 ring-brand-400/40 ring-offset-2 ring-offset-zinc-950' : 'bg-white/5 text-zinc-500 border border-white/10'}`}>
    {done ? <CheckCircle2 size={14} /> : idx + 1}
  </div>
);

const SkillChip = ({
  label, selected, onClick
}: { label: string; selected: boolean; onClick: () => void }) => (
  <button
    type="button"
    onClick={onClick}
    className={`px-3 py-1.5 rounded-lg text-xs font-semibold border transition-all duration-200 ${
      selected
        ? 'bg-brand-500/20 border-brand-500/40 text-brand-300 shadow-sm shadow-brand-500/10'
        : 'bg-white/3 border-white/8 text-zinc-400 hover:border-brand-500/30 hover:text-zinc-200'
    }`}
  >
    {selected && <span className="mr-1">✓</span>}{label}
  </button>
);

// ─── Main Modal ───────────────────────────────────────────────────────────────

interface AssessmentQuizModalProps {
  onClose: () => void;
  onComplete: () => void; // callback to reload parent data
}

export default function AssessmentQuizModal({ onClose, onComplete }: AssessmentQuizModalProps) {
  const [step, setStep] = useState(0);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState(false);

  // Form state
  const [selectedSkills, setSelectedSkills] = useState<string[]>([]);
  const [customSkill, setCustomSkill] = useState('');
  const [selectedInterests, setSelectedInterests] = useState<string[]>([]);
  const [targetRole, setTargetRole] = useState('Software Engineer');
  const [education, setEducation] = useState("Bachelor's Degree (Computer Science / Engineering)");
  const [goals, setGoals] = useState('');

  const steps = [
    { label: 'Skills', icon: Zap },
    { label: 'Interests', icon: Brain },
    { label: 'Background', icon: BookOpen },
    { label: 'Goals', icon: Target },
  ];

  const toggleSkill = (skill: string) => {
    setSelectedSkills(prev =>
      prev.includes(skill) ? prev.filter(s => s !== skill) : [...prev, skill]
    );
  };

  const addCustomSkill = () => {
    const trimmed = customSkill.trim();
    if (trimmed && !selectedSkills.includes(trimmed)) {
      setSelectedSkills(prev => [...prev, trimmed]);
    }
    setCustomSkill('');
  };

  const toggleInterest = (interest: string) => {
    setSelectedInterests(prev =>
      prev.includes(interest) ? prev.filter(i => i !== interest) : [...prev, interest]
    );
  };

  const canProceed = () => {
    if (step === 0) return selectedSkills.length >= 1;
    if (step === 1) return selectedInterests.length >= 1;
    if (step === 2) return targetRole.trim() !== '' && education !== '';
    if (step === 3) return goals.trim().length >= 10;
    return true;
  };

  const handleSubmit = async () => {
    setLoading(true);
    setError('');
    try {
      await API.post('/api/careers/assess', null, {
        params: {
          skills: selectedSkills,
          interests: selectedInterests,
          education,
          goals,
        },
        paramsSerializer: (params: any) => {
          const parts: string[] = [];
          Object.entries(params).forEach(([key, val]) => {
            if (Array.isArray(val)) {
              val.forEach(v => parts.push(`${key}=${encodeURIComponent(v as string)}`));
            } else {
              parts.push(`${key}=${encodeURIComponent(val as string)}`);
            }
          });
          return parts.join('&');
        },
      });
      setSuccess(true);
      setTimeout(() => {
        onComplete();
        onClose();
      }, 1800);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Assessment failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-0 z-[100] flex items-center justify-center p-4">
      {/* Backdrop */}
      <div
        className="absolute inset-0 bg-black/70 backdrop-blur-sm"
        onClick={onClose}
      />

      {/* Modal */}
      <div className="relative w-full max-w-2xl bg-zinc-950 border border-white/10 rounded-2xl shadow-2xl shadow-black/60 overflow-hidden z-10">

        {/* Header */}
        <div className="flex items-center justify-between px-6 py-5 border-b border-white/5 bg-gradient-to-r from-brand-500/5 to-transparent">
          <div>
            <h2 className="font-bold text-white text-base flex items-center gap-2">
              <Sparkles size={16} className="text-brand-400" />
              Career Assessment Quiz
            </h2>
            <p className="text-zinc-500 text-xs mt-0.5">
              Help our AI agents build your personalized career profile
            </p>
          </div>
          <button
            onClick={onClose}
            className="p-2 rounded-lg hover:bg-white/5 text-zinc-400 hover:text-white transition-colors"
          >
            <X size={18} />
          </button>
        </div>

        {/* Step indicators */}
        <div className="flex items-center justify-center gap-0 px-6 pt-5 pb-2">
          {steps.map((s, i) => (
            <React.Fragment key={i}>
              <div className="flex flex-col items-center gap-1.5">
                <StepDot active={step === i} done={step > i} idx={i} />
                <span className={`text-[10px] font-semibold uppercase tracking-wider ${step === i ? 'text-brand-400' : step > i ? 'text-emerald-400' : 'text-zinc-600'}`}>
                  {s.label}
                </span>
              </div>
              {i < steps.length - 1 && (
                <div className={`h-0.5 w-12 mx-1 mb-3 rounded transition-all duration-500 ${step > i ? 'bg-emerald-500' : 'bg-white/8'}`} />
              )}
            </React.Fragment>
          ))}
        </div>

        {/* Body */}
        <div className="px-6 py-5 min-h-[340px]">

          {/* SUCCESS STATE */}
          {success && (
            <div className="flex flex-col items-center justify-center h-[300px] space-y-4">
              <div className="w-16 h-16 rounded-full bg-emerald-500/20 border border-emerald-500/30 flex items-center justify-center">
                <CheckCircle2 size={28} className="text-emerald-400" />
              </div>
              <h3 className="font-bold text-white text-lg">Assessment Complete!</h3>
              <p className="text-zinc-400 text-sm text-center max-w-xs">
                Your skill gap analysis and learning roadmap are being generated by our AI agents…
              </p>
              <div className="flex items-center gap-2 text-brand-400 text-xs">
                <RefreshCw size={12} className="animate-spin" />
                Loading your personalized data…
              </div>
            </div>
          )}

          {/* STEP 0: Skills */}
          {!success && step === 0 && (
            <div className="space-y-5">
              <div>
                <h3 className="text-sm font-bold text-zinc-200">What are your current technical skills?</h3>
                <p className="text-zinc-500 text-xs mt-1">Select all that apply — pick at least 1. Be honest, this helps calibrate your gap analysis.</p>
              </div>
              <div className="space-y-4 max-h-[260px] overflow-y-auto pr-1">
                {Object.entries(SKILL_OPTIONS).map(([category, skills]) => (
                  <div key={category} className="space-y-2">
                    <p className="text-[10px] font-bold text-zinc-500 uppercase tracking-wider">{category}</p>
                    <div className="flex flex-wrap gap-1.5">
                      {skills.map(skill => (
                        <SkillChip
                          key={skill}
                          label={skill}
                          selected={selectedSkills.includes(skill)}
                          onClick={() => toggleSkill(skill)}
                        />
                      ))}
                    </div>
                  </div>
                ))}
              </div>

              {/* Custom skill input */}
              <div className="flex gap-2 pt-1 border-t border-white/5">
                <input
                  type="text"
                  value={customSkill}
                  onChange={e => setCustomSkill(e.target.value)}
                  onKeyDown={e => e.key === 'Enter' && (e.preventDefault(), addCustomSkill())}
                  className="glass-input text-xs flex-1"
                  placeholder="Add custom skill (e.g. Redis, Kafka)…"
                />
                <button
                  type="button"
                  onClick={addCustomSkill}
                  className="px-3 py-2 bg-brand-600/60 hover:bg-brand-600 border border-brand-500/30 text-white rounded-lg text-xs font-semibold transition-all"
                >
                  <Plus size={14} />
                </button>
              </div>

              {selectedSkills.length > 0 && (
                <div className="flex flex-wrap gap-1.5 pt-1">
                  <span className="text-[10px] text-zinc-500 uppercase tracking-wider self-center">Selected ({selectedSkills.length}):</span>
                  {selectedSkills.map(s => (
                    <span
                      key={s}
                      onClick={() => toggleSkill(s)}
                      className="px-2 py-0.5 rounded bg-brand-500/15 border border-brand-500/25 text-brand-300 text-[10px] font-medium cursor-pointer hover:bg-rose-500/15 hover:border-rose-500/25 hover:text-rose-300 transition-all"
                      title="Click to remove"
                    >
                      {s} ×
                    </span>
                  ))}
                </div>
              )}
            </div>
          )}

          {/* STEP 1: Interests */}
          {!success && step === 1 && (
            <div className="space-y-5">
              <div>
                <h3 className="text-sm font-bold text-zinc-200">What areas genuinely excite you?</h3>
                <p className="text-zinc-500 text-xs mt-1">Select your top interests — this shapes your career path recommendations.</p>
              </div>
              <div className="flex flex-wrap gap-2">
                {INTEREST_OPTIONS.map(interest => (
                  <button
                    key={interest}
                    type="button"
                    onClick={() => toggleInterest(interest)}
                    className={`px-3 py-2 rounded-xl text-xs font-semibold border transition-all duration-200 ${
                      selectedInterests.includes(interest)
                        ? 'bg-indigo-500/20 border-indigo-500/40 text-indigo-300 shadow-sm shadow-indigo-500/10'
                        : 'bg-white/3 border-white/8 text-zinc-400 hover:border-indigo-500/30 hover:text-zinc-200'
                    }`}
                  >
                    {selectedInterests.includes(interest) && <span className="mr-1">✓</span>}
                    {interest}
                  </button>
                ))}
              </div>
              {selectedInterests.length > 0 && (
                <p className="text-[11px] text-emerald-400 font-semibold">
                  ✓ {selectedInterests.length} interest{selectedInterests.length > 1 ? 's' : ''} selected
                </p>
              )}
            </div>
          )}

          {/* STEP 2: Background */}
          {!success && step === 2 && (
            <div className="space-y-5">
              <div>
                <h3 className="text-sm font-bold text-zinc-200">Tell us about your background</h3>
                <p className="text-zinc-500 text-xs mt-1">This helps calibrate skill gap benchmarks for your level.</p>
              </div>

              <div className="space-y-1.5">
                <label className="text-xs font-semibold text-zinc-400">Target Career Role</label>
                <select
                  value={targetRole}
                  onChange={e => setTargetRole(e.target.value)}
                  className="glass-input text-xs appearance-none"
                >
                  {ROLE_OPTIONS.map(role => (
                    <option key={role} value={role} className="bg-zinc-900 text-zinc-200">{role}</option>
                  ))}
                </select>
              </div>

              <div className="space-y-1.5">
                <label className="text-xs font-semibold text-zinc-400">Highest Education Level</label>
                <select
                  value={education}
                  onChange={e => setEducation(e.target.value)}
                  className="glass-input text-xs appearance-none"
                >
                  {EDUCATION_OPTIONS.map(edu => (
                    <option key={edu} value={edu} className="bg-zinc-900 text-zinc-200">{edu}</option>
                  ))}
                </select>
              </div>
            </div>
          )}

          {/* STEP 3: Goals */}
          {!success && step === 3 && (
            <div className="space-y-5">
              <div>
                <h3 className="text-sm font-bold text-zinc-200">What's your primary career goal?</h3>
                <p className="text-zinc-500 text-xs mt-1">Be specific. This is used by the AI Career Coach and Roadmap Generator agents.</p>
              </div>

              <div className="space-y-2">
                {[
                  'Land my first tech job within 3 months',
                  'Transition into AI / ML engineering from a software background',
                  'Get promoted to a senior role at my current company',
                  'Switch from non-tech to a developer role',
                  'Prepare for FAANG-level technical interviews',
                  'Build a portfolio strong enough for freelancing',
                ].map(preset => (
                  <button
                    key={preset}
                    type="button"
                    onClick={() => setGoals(preset)}
                    className={`w-full text-left text-xs p-3 rounded-xl border transition-all duration-200 ${
                      goals === preset
                        ? 'bg-brand-500/15 border-brand-500/30 text-brand-300'
                        : 'bg-white/3 border-white/5 text-zinc-400 hover:border-white/15 hover:text-zinc-200'
                    }`}
                  >
                    {goals === preset && '→ '}{preset}
                  </button>
                ))}
              </div>

              <div className="space-y-1.5 pt-2 border-t border-white/5">
                <label className="text-xs font-semibold text-zinc-400">Or describe your own goal:</label>
                <textarea
                  value={goals}
                  onChange={e => setGoals(e.target.value)}
                  rows={3}
                  className="glass-input text-xs resize-none w-full"
                  placeholder="e.g. I want to transition from frontend to AI engineering with a focus on building LLM-powered products..."
                />
                {goals.length > 0 && goals.length < 10 && (
                  <p className="text-[10px] text-amber-400">Please write at least 10 characters.</p>
                )}
              </div>

              {error && (
                <div className="p-3 bg-rose-500/10 border border-rose-500/20 text-rose-400 rounded-xl text-xs">
                  {error}
                </div>
              )}
            </div>
          )}
        </div>

        {/* Footer */}
        {!success && (
          <div className="flex items-center justify-between px-6 py-4 border-t border-white/5 bg-zinc-950/60">
            <button
              type="button"
              onClick={() => step > 0 ? setStep(step - 1) : onClose()}
              className="flex items-center gap-1.5 px-4 py-2 rounded-lg text-zinc-400 hover:text-zinc-200 hover:bg-white/5 text-xs font-semibold transition-all border border-transparent hover:border-white/8"
            >
              <ChevronLeft size={14} />
              {step === 0 ? 'Cancel' : 'Back'}
            </button>

            <span className="text-[10px] text-zinc-600">Step {step + 1} of {steps.length}</span>

            {step < steps.length - 1 ? (
              <button
                type="button"
                disabled={!canProceed()}
                onClick={() => setStep(step + 1)}
                className="flex items-center gap-1.5 px-5 py-2 rounded-lg bg-brand-600 hover:bg-brand-500 disabled:bg-brand-900 disabled:text-zinc-500 text-white text-xs font-semibold transition-all shadow-lg shadow-brand-500/20"
              >
                Next
                <ChevronRight size={14} />
              </button>
            ) : (
              <button
                type="button"
                disabled={!canProceed() || loading}
                onClick={handleSubmit}
                className="flex items-center gap-1.5 px-5 py-2 rounded-lg bg-emerald-600 hover:bg-emerald-500 disabled:bg-emerald-900 disabled:text-zinc-500 text-white text-xs font-semibold transition-all shadow-lg shadow-emerald-500/20"
              >
                {loading ? (
                  <><RefreshCw size={13} className="animate-spin" />Running Analysis…</>
                ) : (
                  <><Sparkles size={13} />Generate My Analysis</>
                )}
              </button>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
