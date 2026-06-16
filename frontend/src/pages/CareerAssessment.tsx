import React, { useState, useEffect } from 'react';
import { Sparkles, Brain, RefreshCw, X, ArrowRight } from 'lucide-react';
import API from '../utils/api';

export default function CareerAssessment({ setActiveTab }: { setActiveTab: (tab: string) => void }) {
  const [step, setStep] = useState(1);
  const [skills, setSkills] = useState<string[]>([]);
  const [skillInput, setSkillInput] = useState('');
  const [interests, setInterests] = useState<string[]>([]);
  const [interestInput, setInterestInput] = useState('');
  const [education, setEducation] = useState('');
  const [goals, setGoals] = useState('');
  
  const [loading, setLoading] = useState(false);
  const [assessmentResult, setAssessmentResult] = useState<any>(null);
  const [error, setError] = useState('');

  useEffect(() => {
    checkLatestAssessment();
  }, []);

  async function checkLatestAssessment() {
    try {
      const res = await API.get('/api/careers/assessment-status');
      if (res.data.assessed) {
        setAssessmentResult(res.data.results);
        setSkills(res.data.skills);
        setInterests(res.data.interests);
        setEducation(res.data.education);
        setGoals(res.data.goals);
      }
    } catch (err) {
      console.error('Failed to verify career assessment status:', err);
    }
  }

  const handleAddSkill = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && skillInput.trim()) {
      e.preventDefault();
      if (!skills.includes(skillInput.trim())) {
        setSkills([...skills, skillInput.trim()]);
      }
      setSkillInput('');
    }
  };

  const handleRemoveSkill = (idx: number) => {
    setSkills(skills.filter((_, i) => i !== idx));
  };

  const handleAddInterest = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && interestInput.trim()) {
      e.preventDefault();
      if (!interests.includes(interestInput.trim())) {
        setInterests([...interests, interestInput.trim()]);
      }
      setInterestInput('');
    }
  };

  const handleRemoveInterest = (idx: number) => {
    setInterests(interests.filter((_, i) => i !== idx));
  };

  const handleAssess = async () => {
    if (skills.length === 0 || !education.trim() || !goals.trim()) {
      setError('Please fill out all steps and add at least one skill.');
      return;
    }

    setLoading(true);
    setError('');
    
    try {
      const res = await API.post('/api/careers/assess', {
        skills,
        interests,
        education,
        goals
      });
      setAssessmentResult(res.data.advisor);
      setStep(5); // Move to results step
    } catch (err: any) {
      console.error(err);
      setError(err.response?.data?.detail || 'Assessment failed. Check inputs.');
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setStep(1);
    setAssessmentResult(null);
    setSkills([]);
    setInterests([]);
    setEducation('');
    setGoals('');
  };

  return (
    <div className="space-y-8 max-w-3xl mx-auto">
      {/* Title */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-extrabold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-white via-zinc-100 to-zinc-400">
            Career Assessment Quiz
          </h1>
          <p className="text-zinc-500 text-sm mt-1">
            Let the Multi-Agent system evaluate your profile capabilities and outline appropriate roles.
          </p>
        </div>
        {assessmentResult && (
          <button 
            onClick={handleReset}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-white/5 border border-white/5 text-xs text-zinc-300 hover:text-white transition-all duration-200"
          >
            <RefreshCw size={12} />
            Retake Quiz
          </button>
        )}
      </div>

      {loading ? (
        <div className="glass-panel p-12 rounded-2xl flex flex-col items-center justify-center text-center h-80 space-y-4">
          <div className="w-12 h-12 rounded-full border-t-2 border-brand-500 animate-spin" />
          <div>
            <h3 className="font-bold text-zinc-200">Orchestrating AI Agents</h3>
            <p className="text-zinc-500 text-xs mt-1 max-w-xs">
              CareerAdvisor, SkillGap, and LearningRoadmap agents are analyzing profile fits and compiling timelines...
            </p>
          </div>
        </div>
      ) : error ? (
        <div className="glass-panel p-6 rounded-2xl space-y-4 text-center">
          <p className="text-rose-400 text-sm">{error}</p>
          <button onClick={() => setError('')} className="px-4 py-2 bg-zinc-900 rounded-lg text-xs">Try again</button>
        </div>
      ) : step === 5 || assessmentResult ? (
        /* RESULTS INTERFACE */
        <div className="space-y-6">
          <div className="glass-panel p-6 rounded-2xl space-y-4 card-glow">
            <h2 className="font-bold text-zinc-100 flex items-center gap-2 text-sm uppercase tracking-wider border-b border-white/5 pb-3">
              <Brain size={16} className="text-brand-400" />
              Advisor Profile Summary
            </h2>
            <p className="text-zinc-300 text-sm leading-relaxed">{assessmentResult?.summary}</p>
          </div>

          <div className="space-y-4">
            <h3 className="font-bold text-zinc-400 text-xs uppercase tracking-wider">Recommended Pathways</h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {assessmentResult?.recommended_roles?.map((role: any, idx: number) => (
                <div key={idx} className="glass-panel p-5 rounded-2xl bg-zinc-950/20 card-glow hover:border-white/10 transition-colors flex flex-col justify-between">
                  <div>
                    <div className="flex items-center justify-between border-b border-white/5 pb-2.5 mb-3">
                      <h4 className="font-bold text-white text-base">{role.role_name}</h4>
                      <span className="px-2 py-0.5 rounded bg-brand-500/10 border border-brand-500/20 text-brand-400 font-extrabold text-xs">
                        {role.fit_score}% Fit
                      </span>
                    </div>
                    <p className="text-zinc-400 text-xs leading-relaxed">{role.reason}</p>
                  </div>

                  <div className="mt-4 pt-3 border-t border-white/5 space-y-2">
                    <p className="text-[10px] font-bold text-zinc-500 uppercase tracking-wider">Target Gaps to Learn</p>
                    <div className="flex flex-wrap gap-1">
                      {role.skills_needed?.map((skill: string, sIdx: number) => (
                        <span key={sIdx} className="px-1.5 py-0.5 rounded bg-white/5 border border-white/5 text-[9px] text-zinc-400">
                          {skill}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Action handoff */}
          <div className="p-4 bg-brand-500/10 border border-brand-500/20 rounded-2xl flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
              <p className="text-sm font-semibold text-brand-300">Agents have generated your learning plan!</p>
              <p className="text-[11px] text-zinc-500 mt-0.5">Missing skills compared to role match have been compiled into a timeline.</p>
            </div>
            <button 
              onClick={() => setActiveTab('skill-gap')}
              className="flex items-center gap-2 px-4 py-2 rounded-lg bg-brand-600 hover:bg-brand-500 text-white font-semibold text-xs transition-colors self-start md:self-auto"
            >
              Analyze Skill Gaps
              <ArrowRight size={14} />
            </button>
          </div>
        </div>
      ) : (
        /* QUIZ WIZARD */
        <div className="glass-panel p-6 rounded-2xl space-y-6 card-glow">
          {/* Progress Indicator */}
          <div className="flex items-center justify-between border-b border-white/5 pb-4 mb-4">
            <span className="text-xs font-semibold text-zinc-500 uppercase">Step {step} of 4</span>
            <div className="flex gap-1">
              {[1, 2, 3, 4].map((i) => (
                <div key={i} className={`w-8 h-1 rounded-full ${step >= i ? 'bg-brand-500' : 'bg-white/5'}`} />
              ))}
            </div>
          </div>

          {/* Step content */}
          {step === 1 && (
            <div className="space-y-4 animate-fadeIn">
              <div className="space-y-1">
                <h3 className="font-bold text-zinc-200 text-base">Declare Existing Skills</h3>
                <p className="text-zinc-500 text-xs">Enter your primary programming language and tools. Type skill and press Enter.</p>
              </div>
              
              <div className="space-y-3">
                <input
                  type="text"
                  value={skillInput}
                  onChange={(e) => setSkillInput(e.target.value)}
                  onKeyDown={handleAddSkill}
                  className="glass-input text-xs"
                  placeholder="e.g. Python, React, SQL, Git"
                />
                <div className="flex flex-wrap gap-1.5 min-h-[40px] p-2 bg-zinc-950/30 border border-white/5 rounded-xl">
                  {skills.length > 0 ? (
                    skills.map((skill, index) => (
                      <span key={index} className="flex items-center gap-1 px-2.5 py-1 rounded-lg bg-brand-500/10 border border-brand-500/20 text-brand-300 font-semibold text-[10px] uppercase">
                        {skill}
                        <button type="button" onClick={() => handleRemoveSkill(index)}>
                          <X size={10} />
                        </button>
                      </span>
                    ))
                  ) : (
                    <span className="text-[10px] text-zinc-600 p-1">No skills added yet...</span>
                  )}
                </div>
              </div>
            </div>
          )}

          {step === 2 && (
            <div className="space-y-4 animate-fadeIn">
              <div className="space-y-1">
                <h3 className="font-bold text-zinc-200 text-base">Key Technical Interests</h3>
                <p className="text-zinc-500 text-xs">What areas of technology interest you most? (Press Enter to add)</p>
              </div>
              
              <div className="space-y-3">
                <input
                  type="text"
                  value={interestInput}
                  onChange={(e) => setInterestInput(e.target.value)}
                  onKeyDown={handleAddInterest}
                  className="glass-input text-xs"
                  placeholder="e.g. Machine Learning, Cloud Systems, Frontend design"
                />
                <div className="flex flex-wrap gap-1.5 min-h-[40px] p-2 bg-zinc-950/30 border border-white/5 rounded-xl">
                  {interests.length > 0 ? (
                    interests.map((interest, index) => (
                      <span key={index} className="flex items-center gap-1 px-2.5 py-1 rounded-lg bg-zinc-700/30 border border-white/5 text-zinc-300 font-semibold text-[10px] uppercase">
                        {interest}
                        <button type="button" onClick={() => handleRemoveInterest(index)}>
                          <X size={10} />
                        </button>
                      </span>
                    ))
                  ) : (
                    <span className="text-[10px] text-zinc-600 p-1">No interests added yet...</span>
                  )}
                </div>
              </div>
            </div>
          )}

          {step === 3 && (
            <div className="space-y-4 animate-fadeIn">
              <div className="space-y-1">
                <h3 className="font-bold text-zinc-200 text-base">Academic Background</h3>
                <p className="text-zinc-500 text-xs">What degree, certification, or bootcamps have you completed?</p>
              </div>
              <textarea
                value={education}
                onChange={(e) => setEducation(e.target.value)}
                rows={4}
                className="glass-input text-xs resize-none"
                placeholder="e.g. B.S. in Computer Science from Stanford (2024), Completed Full-Stack Web Development Bootcamp"
              />
            </div>
          )}

          {step === 4 && (
            <div className="space-y-4 animate-fadeIn">
              <div className="space-y-1">
                <h3 className="font-bold text-zinc-200 text-base">Primary Career Goals</h3>
                <p className="text-zinc-500 text-xs">Describe what role or domain you aim to transition into.</p>
              </div>
              <textarea
                value={goals}
                onChange={(e) => setGoals(e.target.value)}
                rows={4}
                className="glass-input text-xs resize-none"
                placeholder="e.g. I want to build production-scale Web Applications, integrate generative AI APIs, and manage backend databases as an AI Full-Stack Developer."
              />
            </div>
          )}

          {/* Navigation Controls */}
          <div className="flex justify-between items-center pt-6 border-t border-white/5">
            {step > 1 ? (
              <button
                onClick={() => setStep(step - 1)}
                className="px-4 py-2 rounded-lg bg-zinc-900 border border-white/5 text-zinc-400 hover:text-white text-xs font-semibold"
              >
                Back
              </button>
            ) : (
              <div />
            )}

            {step < 4 ? (
              <button
                onClick={() => setStep(step + 1)}
                className="flex items-center gap-1.5 px-4 py-2 rounded-lg bg-brand-600 hover:bg-brand-500 text-white text-xs font-semibold transition-all duration-200"
              >
                Next Step
                <ArrowRight size={14} />
              </button>
            ) : (
              <button
                onClick={handleAssess}
                className="flex items-center gap-1.5 px-5 py-2.5 rounded-lg bg-brand-600 hover:bg-brand-500 text-white text-xs font-extrabold transition-all duration-200 shadow-lg shadow-brand-500/20"
              >
                Submit Profile
                <Sparkles size={14} />
              </button>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
