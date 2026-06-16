import { useEffect, useState } from 'react';
import { Map, BookOpen, CheckCircle, Target, Sparkles } from 'lucide-react';
import API from '../utils/api';
import AssessmentQuizModal from '../components/AssessmentQuizModal';

export default function Roadmaps() {
  const [loading, setLoading] = useState(true);
  const [roadmap, setRoadmap] = useState<any>(null);
  const [activePhase, setActivePhase] = useState<'30' | '60' | '90'>('30');
  const [completedTasks, setCompletedTasks] = useState<string[]>([]);
  const [showQuiz, setShowQuiz] = useState(false);
  const [reloading, setReloading] = useState(false);

  useEffect(() => {
    loadRoadmap();
  }, []);

  async function loadRoadmap() {
    try {
      const res = await API.get('/api/careers/roadmap');
      if (res.data.exists) {
        setRoadmap(res.data);
      }
    } catch (err) {
      console.error('Failed to load roadmap metrics:', err);
    } finally {
      setLoading(false);
    }
  }

  // Called after assessment quiz completes — reload roadmap in-place
  async function handleAssessmentComplete() {
    setReloading(true);
    setLoading(true);
    setRoadmap(null);
    setCompletedTasks([]);
    try {
      const res = await API.get('/api/careers/roadmap');
      if (res.data.exists) {
        setRoadmap(res.data);
      }
    } catch (err) {
      console.error('Failed to reload roadmap after assessment:', err);
    } finally {
      setLoading(false);
      setReloading(false);
    }
  }

  const handleToggleTask = (task: string) => {
    if (completedTasks.includes(task)) {
      setCompletedTasks(completedTasks.filter((t) => t !== task));
    } else {
      setCompletedTasks([...completedTasks, task]);
    }
  };

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[50vh] space-y-4">
        <div className="w-12 h-12 rounded-full border-t-2 border-brand-500 animate-spin" />
        <p className="text-zinc-500 text-sm">
          {reloading ? 'Generating your personalized roadmap…' : 'Building personalized learning roadmap...'}
        </p>
      </div>
    );
  }

  const activePlan = roadmap
    ? (activePhase === '30'
        ? roadmap.plan_30_day
        : (activePhase === '60' ? roadmap.plan_60_day : roadmap.plan_90_day))
    : [];

  return (
    <>
      {/* Assessment Quiz Modal */}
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
              Personalized Learning Roadmap
            </h1>
            <p className="text-zinc-500 text-sm mt-1">
              A weekly actionable roadmap structured in 30, 60, and 90-day learning phases for target role:{' '}
              <span className="text-brand-400 font-semibold">{roadmap?.target_role || 'Not set'}</span>
            </p>
          </div>
          {/* Always-visible regenerate button */}
          <button
            onClick={() => setShowQuiz(true)}
            className="flex-shrink-0 flex items-center gap-1.5 px-4 py-2 rounded-xl bg-brand-600/20 hover:bg-brand-600/40 border border-brand-500/30 text-brand-300 hover:text-brand-200 text-xs font-semibold transition-all duration-200"
          >
            <Sparkles size={13} />
            {roadmap ? 'Regenerate' : 'Start Assessment'}
          </button>
        </div>

        {roadmap ? (
          <div className="space-y-6">
            {/* Phase tab selectors */}
            <div className="flex bg-zinc-950/60 p-1 rounded-xl border border-white/5 max-w-md">
              {[
                { id: '30', name: 'Month 1: Foundation (30 Days)' },
                { id: '60', name: 'Month 2: Integration (60 Days)' },
                { id: '90', name: 'Month 3: Advanced (90 Days)' },
              ].map((phase) => (
                <button
                  key={phase.id}
                  onClick={() => setActivePhase(phase.id as any)}
                  className={`
                    flex-1 py-2 px-3 rounded-lg text-xs font-semibold transition-all duration-200
                    ${activePhase === phase.id
                      ? 'bg-brand-600 text-white shadow'
                      : 'text-zinc-400 hover:text-zinc-200'}
                  `}
                >
                  {phase.name.split(':')[0]}
                </button>
              ))}
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">

              {/* Timeline Cards (Takes 2 Columns) */}
              <div className="lg:col-span-2 space-y-4">
                {activePlan?.map((weekItem: any, index: number) => (
                  <div key={index} className="glass-panel p-5 rounded-2xl relative overflow-hidden card-glow">
                    {/* Decorative timeline dash */}
                    <div className="absolute top-0 left-0 w-1.5 h-full bg-brand-500/20" />

                    <div className="flex items-start justify-between border-b border-white/5 pb-3 mb-4">
                      <div className="flex items-center gap-2.5">
                        <div className="px-2 py-0.5 rounded bg-brand-500/10 border border-brand-500/20 text-brand-400 font-mono text-[10px] font-bold">
                          WEEK {weekItem.week}
                        </div>
                        <h3 className="font-bold text-zinc-200 text-sm">{weekItem.focus}</h3>
                      </div>
                    </div>

                    {/* Tasks List */}
                    <div className="space-y-2.5">
                      <p className="text-[10px] font-bold text-zinc-500 uppercase tracking-wider">Required study checklist</p>
                      {weekItem.tasks?.map((task: string, tIdx: number) => {
                        const isDone = completedTasks.includes(task);
                        return (
                          <div
                            key={tIdx}
                            onClick={() => handleToggleTask(task)}
                            className="flex items-start gap-3 p-2.5 bg-zinc-950/20 hover:bg-zinc-950/40 border border-white/5 rounded-xl cursor-pointer text-xs select-none transition-colors"
                          >
                            <input
                              type="checkbox"
                              checked={isDone}
                              readOnly
                              className="mt-0.5 accent-brand-500 rounded border-white/10"
                            />
                            <span className={`${isDone ? 'line-through text-zinc-500' : 'text-zinc-300'}`}>
                              {task}
                            </span>
                          </div>
                        );
                      })}
                    </div>

                    {/* Weekly Resource Suggestion */}
                    <div className="mt-5 pt-3 border-t border-white/5 flex items-center justify-between text-[11px] text-zinc-500">
                      <span className="flex items-center gap-1">
                        <BookOpen size={12} className="text-zinc-400" />
                        Suggested resources: {weekItem.resources?.join(', ')}
                      </span>
                    </div>
                  </div>
                ))}
              </div>

              {/* Milestones and Goal Index (Takes 1 Column) */}
              <div className="space-y-6 lg:col-span-1">

                {/* Progress Index widget */}
                <div className="glass-panel p-6 rounded-2xl space-y-4 card-glow">
                  <h3 className="font-bold text-zinc-200 text-xs uppercase tracking-wider flex items-center gap-2">
                    <Target size={14} className="text-brand-400" />
                    Roadmap Progress
                  </h3>

                  <div className="space-y-2">
                    <div className="flex justify-between text-xs">
                      <span className="text-zinc-400">Tasks Completed</span>
                      <span className="font-mono font-bold text-brand-400">
                        {completedTasks.length} / {activePlan?.reduce((acc: number, w: any) => acc + (w.tasks?.length || 0), 0)}
                      </span>
                    </div>

                    {/* Progress bar */}
                    <div className="w-full h-1.5 bg-white/5 rounded-full overflow-hidden">
                      <div
                        className="h-full bg-brand-500 transition-all duration-300"
                        style={{
                          width: `${
                            activePlan?.length > 0
                              ? (completedTasks.length / activePlan.reduce((acc: number, w: any) => acc + (w.tasks?.length || 0), 0)) * 100
                              : 0
                          }%`
                        }}
                      />
                    </div>
                  </div>
                </div>

                {/* Milestones Card */}
                <div className="glass-panel p-6 rounded-2xl space-y-4">
                  <h3 className="font-bold text-zinc-200 text-xs uppercase tracking-wider flex items-center gap-2 border-b border-white/5 pb-3">
                    <CheckCircle size={14} className="text-brand-400" />
                    Skill Milestones
                  </h3>

                  <ul className="space-y-3">
                    {roadmap.milestones?.map((milestone: string, idx: number) => (
                      <li key={idx} className="flex items-start gap-2.5 text-xs text-zinc-300 leading-relaxed">
                        <span className="flex-shrink-0 w-2 h-2 rounded-full bg-brand-500 mt-1.5" />
                        <span>{milestone}</span>
                      </li>
                    ))}
                  </ul>
                </div>

                {/* Re-run Assessment nudge */}
                <div className="glass-panel p-4 rounded-2xl border border-brand-500/10 space-y-2">
                  <p className="text-[11px] text-zinc-500 leading-relaxed">
                    Updated your skills? Re-run the assessment to regenerate a fresh roadmap.
                  </p>
                  <button
                    onClick={() => setShowQuiz(true)}
                    className="w-full flex items-center justify-center gap-1.5 py-2 rounded-lg bg-brand-600/20 hover:bg-brand-600/30 border border-brand-500/20 text-brand-300 text-xs font-semibold transition-all"
                  >
                    <Sparkles size={12} />
                    Regenerate Roadmap
                  </button>
                </div>
              </div>

            </div>
          </div>
        ) : (
          /* Empty state — no redirect */
          <div className="glass-panel p-12 rounded-2xl flex flex-col items-center justify-center text-center">
            <div className="w-16 h-16 rounded-2xl bg-brand-500/10 border border-brand-500/20 flex items-center justify-center mb-4">
              <Map size={28} className="text-brand-400" />
            </div>
            <h3 className="font-bold text-zinc-200 text-lg">No Learning Roadmap Yet</h3>
            <p className="text-zinc-500 text-sm mt-2 max-w-md leading-relaxed">
              Run the Career Assessment Quiz so our{' '}
              <span className="text-brand-400 font-semibold">LearningRoadmapAgent</span> can compile your
              skill gaps into a personalized 30/60/90-day weekly study plan.
            </p>

            <button
              onClick={() => setShowQuiz(true)}
              className="mt-6 flex items-center gap-2 px-6 py-3 bg-brand-600 hover:bg-brand-500 text-white rounded-xl font-semibold text-sm transition-all duration-200 shadow-lg shadow-brand-500/20"
            >
              <Sparkles size={15} />
              Start Quiz Assessment
            </button>

            <div className="mt-4 flex flex-wrap justify-center gap-2">
              {['30-Day Plan', '60-Day Plan', '90-Day Plan', 'Weekly Tasks', 'Milestones'].map((tag, i) => (
                <span key={i} className="px-2.5 py-1 rounded-lg bg-white/5 border border-white/5 text-zinc-500 text-[10px] font-medium">{tag}</span>
              ))}
            </div>
          </div>
        )}
      </div>
    </>
  );
}
