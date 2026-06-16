import { useEffect, useState } from 'react';
import { Brain, CheckCircle, ArrowRight, ShieldAlert, Award, Sparkles } from 'lucide-react';
import API from '../utils/api';
import AssessmentQuizModal from '../components/AssessmentQuizModal';

export default function SkillGap({ setActiveTab }: { setActiveTab: (tab: string) => void }) {
  const [loading, setLoading] = useState(true);
  const [gapData, setGapData] = useState<any>(null);
  const [showQuiz, setShowQuiz] = useState(false);
  const [reloading, setReloading] = useState(false);

  useEffect(() => {
    loadSkillGap();
  }, []);

  async function loadSkillGap() {
    try {
      const res = await API.get('/api/careers/skill-gap');
      if (res.data.exists) {
        setGapData(res.data);
      }
    } catch (err) {
      console.error('Failed to load skill gap analysis metrics:', err);
    } finally {
      setLoading(false);
    }
  }

  // Called after assessment quiz completes — reload data in-place
  async function handleAssessmentComplete() {
    setReloading(true);
    setLoading(true);
    setGapData(null);
    try {
      const res = await API.get('/api/careers/skill-gap');
      if (res.data.exists) {
        setGapData(res.data);
      }
    } catch (err) {
      console.error('Failed to reload skill gap after assessment:', err);
    } finally {
      setLoading(false);
      setReloading(false);
    }
  }

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[50vh] space-y-4">
        <div className="w-12 h-12 rounded-full border-t-2 border-brand-500 animate-spin" />
        <p className="text-zinc-500 text-sm">
          {reloading ? 'Updating skill gap analysis…' : 'Evaluating skill gaps…'}
        </p>
      </div>
    );
  }

  return (
    <>
      {/* Assessment Quiz Modal — rendered outside normal flow */}
      {showQuiz && (
        <AssessmentQuizModal
          onClose={() => setShowQuiz(false)}
          onComplete={handleAssessmentComplete}
        />
      )}

      <div className="space-y-8 max-w-4xl mx-auto">
        {/* Title */}
        <div className="flex items-start justify-between gap-4">
          <div>
            <h1 className="text-3xl font-extrabold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-white via-zinc-100 to-zinc-400">
              Skill Gap Analysis
            </h1>
            <p className="text-zinc-500 text-sm mt-1">
              Compares your current technical skills with requirements for your target role:{' '}
              <span className="text-brand-400 font-semibold">{gapData?.target_role || 'Not set'}</span>
            </p>
          </div>
          {/* Always-visible "Re-run Assessment" button */}
          <button
            onClick={() => setShowQuiz(true)}
            className="flex-shrink-0 flex items-center gap-1.5 px-4 py-2 rounded-xl bg-brand-600/20 hover:bg-brand-600/40 border border-brand-500/30 text-brand-300 hover:text-brand-200 text-xs font-semibold transition-all duration-200"
          >
            <Sparkles size={13} />
            {gapData ? 'Re-run Assessment' : 'Start Assessment'}
          </button>
        </div>

        {gapData ? (
          <div className="space-y-6">

            {/* Overall score banner */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">

              {/* Gap Radial gauge (Takes 1 Col) */}
              <div className="glass-panel p-6 rounded-2xl flex flex-col items-center justify-center text-center card-glow md:col-span-1">
                <div className="relative w-28 h-28 flex items-center justify-center">
                  <svg className="w-full h-full transform -rotate-90">
                    <circle cx="56" cy="56" r="48" stroke="rgba(255,255,255,0.05)" strokeWidth="6" fill="transparent" />
                    <circle cx="56" cy="56" r="48" stroke="#f43f5e" strokeWidth="6" fill="transparent"
                      strokeDasharray={2 * Math.PI * 48}
                      strokeDashoffset={2 * Math.PI * 48 * (1 - gapData.gap_percentage / 100)}
                    />
                  </svg>
                  <span className="absolute font-mono text-xl font-extrabold text-rose-400">{gapData.gap_percentage}%</span>
                </div>
                <h3 className="font-bold text-zinc-200 mt-4 text-sm">Skill Gap Index</h3>
                <p className="text-[10px] text-zinc-500 mt-1 max-w-[140px] leading-relaxed">
                  Percentage of skills still missing for {gapData.target_role}
                </p>
              </div>

              {/* Gap priority checklist (Takes 2 Cols) */}
              <div className="glass-panel p-6 rounded-2xl card-glow md:col-span-2 flex flex-col justify-between">
                <div>
                  <h3 className="font-bold text-zinc-200 text-sm flex items-center gap-2 border-b border-white/5 pb-2.5 mb-3">
                    <Award size={16} className="text-brand-400" />
                    Highest Priority Skills to Learn First
                  </h3>
                  <p className="text-zinc-500 text-xs leading-relaxed mb-4">
                    The <span className="text-brand-400 font-semibold">SkillGapAgent</span> has prioritized these competencies based on target hiring keywords for {gapData.target_role}:
                  </p>
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                    {gapData.priority_skills?.map((skill: string, idx: number) => (
                      <div key={idx} className="p-3 bg-zinc-950/40 border border-white/5 rounded-xl flex items-center gap-2.5 text-xs text-zinc-200">
                        <span className="flex-shrink-0 w-5 h-5 rounded-full bg-brand-500/10 border border-brand-500/20 text-brand-400 font-extrabold flex items-center justify-center font-mono">
                          {idx + 1}
                        </span>
                        <span className="font-semibold">{skill}</span>
                      </div>
                    ))}
                  </div>
                </div>

                <div className="mt-6 pt-3 border-t border-white/5 flex items-center justify-between text-xs">
                  <span className="text-zinc-500">Targeting {gapData.priority_skills?.length} key domains</span>
                  <button
                    onClick={() => setActiveTab('roadmap')}
                    className="flex items-center gap-1.5 text-brand-400 hover:text-brand-300 font-bold transition-colors"
                  >
                    Generate Learn Timeline
                    <ArrowRight size={14} />
                  </button>
                </div>
              </div>
            </div>

            {/* Existing vs. Missing side-by-side blocks */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">

              {/* Existing Skills */}
              <div className="glass-panel p-6 rounded-2xl space-y-4">
                <h3 className="font-bold text-emerald-400 text-xs uppercase tracking-wider flex items-center gap-2 pb-2.5 border-b border-white/5">
                  <CheckCircle size={14} />
                  Existing Verified Competencies ({gapData.existing_skills?.length})
                </h3>
                <div className="flex flex-wrap gap-2">
                  {gapData.existing_skills?.map((skill: string, idx: number) => (
                    <span key={idx} className="px-3 py-1 rounded-lg bg-emerald-500/10 border border-emerald-500/20 text-emerald-300 font-semibold text-xs uppercase">
                      {skill}
                    </span>
                  ))}
                </div>
              </div>

              {/* Missing Skills */}
              <div className="glass-panel p-6 rounded-2xl space-y-4">
                <h3 className="font-bold text-rose-400 text-xs uppercase tracking-wider flex items-center gap-2 pb-2.5 border-b border-white/5">
                  <ShieldAlert size={14} />
                  Missing Profile Requirements ({gapData.missing_skills?.length})
                </h3>
                <div className="flex flex-wrap gap-2">
                  {gapData.missing_skills?.length > 0 ? (
                    gapData.missing_skills.map((skill: string, idx: number) => (
                      <span key={idx} className="px-3 py-1 rounded-lg bg-rose-500/10 border border-rose-500/20 text-rose-300 font-semibold text-xs uppercase">
                        {skill}
                      </span>
                    ))
                  ) : (
                    <span className="text-zinc-500 text-xs p-1">No missing skills detected! Profile fully aligned.</span>
                  )}
                </div>
              </div>
            </div>

          </div>
        ) : (
          /* Empty state — no forced redirect */
          <div className="glass-panel p-12 rounded-2xl flex flex-col items-center justify-center text-center">
            <div className="w-16 h-16 rounded-2xl bg-brand-500/10 border border-brand-500/20 flex items-center justify-center mb-4">
              <Brain size={28} className="text-brand-400" />
            </div>
            <h3 className="font-bold text-zinc-200 text-lg">No Skill Gap Data Yet</h3>
            <p className="text-zinc-500 text-sm mt-2 max-w-md leading-relaxed">
              Run the Career Assessment Quiz to declare your current skills. Our{' '}
              <span className="text-brand-400 font-semibold">SkillGapAgent</span> will compare them against
              your target role's hiring requirements and generate a personalized gap report.
            </p>

            <button
              onClick={() => setShowQuiz(true)}
              className="mt-6 flex items-center gap-2 px-6 py-3 bg-brand-600 hover:bg-brand-500 text-white rounded-xl font-semibold text-sm transition-all duration-200 shadow-lg shadow-brand-500/20"
            >
              <Sparkles size={15} />
              Start Quiz Assessment
            </button>

            <div className="mt-4 flex flex-wrap justify-center gap-2">
              {['Skills Inventory', 'Gap Percentage', 'Priority Skills', 'Missing Requirements'].map((tag, i) => (
                <span key={i} className="px-2.5 py-1 rounded-lg bg-white/5 border border-white/5 text-zinc-500 text-[10px] font-medium">{tag}</span>
              ))}
            </div>
          </div>
        )}
      </div>
    </>
  );
}
