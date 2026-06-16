import { useEffect, useState } from 'react';
import { 
  Download, 
  Award, 
  FileText, 
  CheckCircle, 
  Brain, 
  History, 
  TrendingUp, 
  Activity,
  TrendingDown
} from 'lucide-react';
import API from '../utils/api';

interface Snapshot {
  id: number;
  journey_name: string;
  target_role: string;
  experience_level: string;
  career_score: number;
  resume_score: number;
  skill_score: number;
  interview_score: number;
  profile_data: string;
  resume_data: string;
  skill_gap_data: string;
  roadmap_data: string;
  assessment_data: string;
  interview_data: string;
  dashboard_metrics: string;
  archived_at: string;
}

export default function CareerHistory({ setActiveTab }: { setActiveTab: (tab: string) => void }) {
  const [snapshots, setSnapshots] = useState<Snapshot[]>([]);
  const [selectedSnapshot, setSelectedSnapshot] = useState<Snapshot | null>(null);
  const [activeUser, setActiveUser] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [detailTab, setDetailTab] = useState<'overview' | 'resume' | 'skills' | 'roadmap' | 'interviews'>('overview');

  useEffect(() => {
    async function loadHistoryData() {
      try {
        const historyRes = await API.get('/api/career/history');
        setSnapshots(historyRes.data);
        if (historyRes.data.length > 0) {
          setSelectedSnapshot(historyRes.data[0]);
        }
        
        const userRes = await API.get('/api/auth/me');
        setActiveUser(userRes.data);
      } catch (err) {
        console.error('Failed to load career history data:', err);
      } finally {
        setLoading(false);
      }
    }
    loadHistoryData();
  }, []);

  const handleExport = (snapshotId: number, format: string) => {
    API.get(`/api/career/history/${snapshotId}/export`, {
      params: { format },
      responseType: 'blob'
    }).then((res) => {
      const url = window.URL.createObjectURL(new Blob([res.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `career_journey_report_${snapshotId}.${format}`);
      document.body.appendChild(link);
      link.click();
      link.remove();
    }).catch((err) => {
      console.error('Export failed:', err);
      alert('Failed to export report.');
    });
  };

  const getParsed = (jsonStr: string) => {
    try {
      return jsonStr ? JSON.parse(jsonStr) : {};
    } catch {
      return {};
    }
  };

  const getParsedList = (jsonStr: string) => {
    try {
      return jsonStr ? JSON.parse(jsonStr) : [];
    } catch {
      return [];
    }
  };

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] space-y-4">
        <div className="w-12 h-12 rounded-full border-t-2 border-brand-500 animate-spin" />
        <p className="text-zinc-500 text-sm">Loading career history timeline...</p>
      </div>
    );
  }

  const renderDelta = (snapshotVal: number, activeVal: number) => {
    const diff = activeVal - snapshotVal;
    if (diff > 0) {
      return (
        <span className="flex items-center text-xs font-bold text-emerald-400 gap-0.5">
          <TrendingUp size={12} />
          +{diff}% ↑
        </span>
      );
    } else if (diff < 0) {
      return (
        <span className="flex items-center text-xs font-bold text-rose-400 gap-0.5">
          <TrendingDown size={12} />
          {diff}% ↓
        </span>
      );
    } else {
      return (
        <span className="text-xs font-bold text-zinc-500">
          No change
        </span>
      );
    }
  };

  return (
    <div className="space-y-8">
      {/* Title */}
      <div>
        <h1 className="text-3xl font-extrabold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-white via-zinc-100 to-zinc-400">
          Career Journey History
        </h1>
        <p className="text-zinc-500 text-sm mt-1">
          Review, compare, and export metrics from your previous career progression cycles.
        </p>
      </div>

      {snapshots.length === 0 ? (
        <div className="glass-panel p-12 text-center rounded-2xl border border-white/5 space-y-6 max-w-xl mx-auto mt-8 card-glow">
          <div className="w-16 h-16 rounded-full bg-brand-500/10 border border-brand-500/20 flex items-center justify-center mx-auto text-brand-400">
            <History size={28} />
          </div>
          <div className="space-y-2">
            <h3 className="text-lg font-bold text-zinc-200">No Historical Journeys Found</h3>
            <p className="text-zinc-500 text-xs leading-relaxed max-w-sm mx-auto">
              Your active career stats are currently tracked on the main dashboard. Resetting your current progression will archive your stats as a snapshot here.
            </p>
          </div>
          <button 
            onClick={() => setActiveTab('dashboard')} 
            className="px-5 py-2.5 rounded-xl bg-brand-600 hover:bg-brand-500 text-white font-semibold text-xs transition-all duration-200 shadow-lg shadow-brand-500/20"
          >
            Go to Dashboard
          </button>
        </div>
      ) : (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          
          {/* LEFT COLUMN: Timeline */}
          <div className="lg:col-span-4 space-y-4">
            <span className="text-xs font-bold text-zinc-500 uppercase tracking-widest pl-1">Journey Snapshots</span>
            <div className="relative border-l border-white/10 pl-6 ml-3 space-y-6">
              {snapshots.map((snap) => {
                const isSelected = selectedSnapshot?.id === snap.id;
                return (
                  <div key={snap.id} className="relative">
                    <span className={`
                      absolute -left-[31px] top-1.5 flex h-4 w-4 rounded-full border transition-all duration-200
                      ${isSelected 
                        ? 'bg-brand-500 border-brand-300 shadow-[0_0_10px_rgba(139,92,246,0.6)]' 
                        : 'bg-zinc-950 border-white/10 hover:border-white/30'}
                    `} />
                    
                    <div 
                      onClick={() => {
                        setSelectedSnapshot(snap);
                        setDetailTab('overview');
                      }}
                      className={`
                        glass-panel p-4 rounded-xl cursor-pointer text-left transition-all duration-200
                        ${isSelected 
                          ? 'border-brand-500/40 bg-brand-500/5 shadow-md shadow-brand-500/5' 
                          : 'hover:border-white/10 hover:bg-white/5 border border-white/5'}
                      `}
                    >
                      <div className="flex items-center justify-between">
                        <h4 className="font-bold text-sm text-zinc-200">{snap.journey_name}</h4>
                        <span className="text-[10px] text-zinc-500 font-mono">
                          {new Date(snap.archived_at).toLocaleDateString(undefined, { month: 'short', year: 'numeric' })}
                        </span>
                      </div>
                      <p className="text-xs text-zinc-500 mt-1 truncate">
                        Role: <span className="text-brand-400 font-medium">{snap.target_role || 'Not Configured'}</span>
                      </p>
                      
                      <div className="flex items-center gap-4 mt-3 pt-2.5 border-t border-white/5 text-[10px] text-zinc-400">
                        <div>
                          <span className="text-zinc-500 block uppercase tracking-wider text-[8px]">Readiness</span>
                          <span className="font-bold text-zinc-300">{snap.career_score}%</span>
                        </div>
                        <div>
                          <span className="text-zinc-500 block uppercase tracking-wider text-[8px]">Resume</span>
                          <span className="font-bold text-zinc-300">{snap.resume_score}/100</span>
                        </div>
                        <div>
                          <span className="text-zinc-500 block uppercase tracking-wider text-[8px]">Skills</span>
                          <span className="font-bold text-zinc-300">{snap.skill_score}%</span>
                        </div>
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>

          {/* RIGHT COLUMN: Journey Detail View */}
          <div className="lg:col-span-8 space-y-6">
            {selectedSnapshot && (
              <div className="glass-panel rounded-2xl border border-white/10 p-6 space-y-6 relative overflow-hidden card-glow">
                
                <div className="flex flex-col sm:flex-row sm:items-center justify-between border-b border-white/5 pb-5 gap-4">
                  <div className="flex items-center gap-3">
                    <div className="p-2.5 rounded-xl bg-brand-500/10 border border-brand-500/20 text-brand-400">
                      <History size={20} />
                    </div>
                    <div>
                      <h2 className="text-xl font-extrabold text-white">{selectedSnapshot.journey_name}</h2>
                      <p className="text-xs text-zinc-500 mt-0.5">
                        Archived on {new Date(selectedSnapshot.archived_at).toLocaleDateString(undefined, { day: 'numeric', month: 'long', year: 'numeric' })}
                      </p>
                    </div>
                  </div>
                  
                  <div className="flex items-center gap-2">
                    <button 
                      onClick={() => handleExport(selectedSnapshot.id, 'csv')}
                      className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-white/5 bg-zinc-900 hover:bg-zinc-800 text-zinc-400 hover:text-white text-xs font-semibold transition-colors"
                    >
                      <Download size={13} />
                      Export CSV
                    </button>
                    <button 
                      onClick={() => handleExport(selectedSnapshot.id, 'json')}
                      className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-white/5 bg-zinc-900 hover:bg-zinc-800 text-zinc-400 hover:text-white text-xs font-semibold transition-colors"
                    >
                      <Download size={13} />
                      Export JSON
                    </button>
                  </div>
                </div>

                <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 p-4 rounded-xl bg-zinc-950/40 border border-white/5">
                  {[
                    { label: 'Readiness Fit', val: `${selectedSnapshot.career_score}%`, icon: Brain, color: 'text-purple-400' },
                    { label: 'Resume ATS', val: `${selectedSnapshot.resume_score}/100`, icon: FileText, color: 'text-indigo-400' },
                    { label: 'Skill Coverage', val: `${selectedSnapshot.skill_score}%`, icon: CheckCircle, color: 'text-emerald-400' },
                    { label: 'Interview Readiness', val: `${selectedSnapshot.interview_score}%`, icon: Award, color: 'text-amber-400' }
                  ].map((metric, i) => {
                    const Icon = metric.icon;
                    return (
                      <div key={i} className="space-y-1">
                        <span className="text-[9px] font-bold text-zinc-500 uppercase tracking-widest block">{metric.label}</span>
                        <div className="flex items-center gap-1.5">
                          <Icon size={14} className={metric.color} />
                          <span className="font-extrabold text-base text-zinc-200">{metric.val}</span>
                        </div>
                      </div>
                    );
                  })}
                </div>

                <div className="flex items-center gap-1.5 overflow-x-auto border-b border-white/5 pb-0.5">
                  {[
                    { id: 'overview', name: 'Journey Overview' },
                    { id: 'resume', name: 'Resume Report' },
                    { id: 'skills', name: 'Skill Inventory' },
                    { id: 'roadmap', name: 'Roadmap Plan' },
                    { id: 'interviews', name: 'Interview Logs' }
                  ].map((tab) => (
                    <button
                      key={tab.id}
                      onClick={() => setDetailTab(tab.id as any)}
                      className={`
                        px-4 py-2 border-b-2 text-xs font-semibold whitespace-nowrap transition-all duration-200 -mb-0.5
                        ${detailTab === tab.id 
                          ? 'border-brand-500 text-brand-300' 
                          : 'border-transparent text-zinc-500 hover:text-zinc-300'}
                      `}
                    >
                      {tab.name}
                    </button>
                  ))}
                </div>

                <div className="space-y-4 min-h-[300px]">
                  
                  {/* TAB: OVERVIEW & COMPARISON */}
                  {detailTab === 'overview' && (
                    <div className="space-y-6">
                      
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                        <div className="p-4 rounded-xl border border-white/5 bg-zinc-900/40 space-y-1">
                          <span className="text-[9px] font-semibold text-zinc-500 uppercase tracking-wider">Archived Target Role</span>
                          <p className="font-bold text-sm text-zinc-200">{selectedSnapshot.target_role || 'Not Configured'}</p>
                        </div>
                        <div className="p-4 rounded-xl border border-white/5 bg-zinc-900/40 space-y-1">
                          <span className="text-[9px] font-semibold text-zinc-500 uppercase tracking-wider">Archived Experience Level</span>
                          <p className="font-bold text-sm text-zinc-200">{selectedSnapshot.experience_level || 'Not Configured'}</p>
                        </div>
                      </div>

                      {activeUser && (
                        <div className="space-y-3">
                          <div className="flex items-center gap-1.5">
                            <Activity size={14} className="text-brand-400 animate-pulse" />
                            <h3 className="font-bold text-xs text-zinc-300 uppercase tracking-wider">Growth Differential (Archived vs. Current Active)</h3>
                          </div>
                          
                          <div className="border border-white/5 rounded-xl overflow-hidden bg-zinc-950/20">
                            <table className="w-full text-left border-collapse text-xs">
                              <thead>
                                <tr className="border-b border-white/5 bg-zinc-900/50 text-[10px] font-bold text-zinc-500 uppercase tracking-wider">
                                  <th className="p-3">Career Metric</th>
                                  <th className="p-3">Archived Score</th>
                                  <th className="p-3">Current Active</th>
                                  <th className="p-3 text-right">Delta Improvement</th>
                                </tr>
                              </thead>
                              <tbody className="divide-y divide-white/5">
                                <tr>
                                  <td className="p-3 font-medium text-zinc-300">Profile Readiness Fit</td>
                                  <td className="p-3 text-zinc-400 font-semibold">{selectedSnapshot.career_score}%</td>
                                  <td className="p-3 text-zinc-400 font-semibold">{activeUser.career_score}%</td>
                                  <td className="p-3 text-right">{renderDelta(selectedSnapshot.career_score, activeUser.career_score)}</td>
                                </tr>
                                <tr>
                                  <td className="p-3 font-medium text-zinc-300">Resume ATS Compatibility</td>
                                  <td className="p-3 text-zinc-400 font-semibold">{selectedSnapshot.resume_score}/100</td>
                                  <td className="p-3 text-zinc-400 font-semibold">{activeUser.resume_score}/100</td>
                                  <td className="p-3 text-right">{renderDelta(selectedSnapshot.resume_score, activeUser.resume_score)}</td>
                                </tr>
                                <tr>
                                  <td className="p-3 font-medium text-zinc-300">Technical Skill Coverage</td>
                                  <td className="p-3 text-zinc-400 font-semibold">{selectedSnapshot.skill_score}%</td>
                                  <td className="p-3 text-zinc-400 font-semibold">{activeUser.skill_score}%</td>
                                  <td className="p-3 text-right">{renderDelta(selectedSnapshot.skill_score, activeUser.skill_score)}</td>
                                </tr>
                                <tr>
                                  <td className="p-3 font-medium text-zinc-300">Mock Interview Grade</td>
                                  <td className="p-3 text-zinc-400 font-semibold">{selectedSnapshot.interview_score}%</td>
                                  <td className="p-3 text-zinc-400 font-semibold">{activeUser.interview_score}%</td>
                                  <td className="p-3 text-right">{renderDelta(selectedSnapshot.interview_score, activeUser.interview_score)}</td>
                                </tr>
                              </tbody>
                            </table>
                          </div>
                        </div>
                      )}
                    </div>
                  )}

                  {/* TAB: RESUME */}
                  {detailTab === 'resume' && (
                    <div className="space-y-4">
                      {(() => {
                        const rData = getParsed(selectedSnapshot.resume_data);
                        if (!rData.filename) {
                          return <p className="text-zinc-500 text-xs py-8 text-center">No resume was uploaded in this journey cycle.</p>;
                        }
                        const recs = getParsedList(rData.recommendations);
                        const kws = getParsedList(rData.missing_keywords);
                        return (
                          <div className="space-y-4 text-left">
                            <div className="p-4 rounded-xl border border-white/5 bg-zinc-900/40">
                              <span className="text-[9px] font-bold text-zinc-500 uppercase tracking-widest block">Archived Resume File</span>
                              <span className="font-bold text-xs text-zinc-300 mt-1 block">{rData.filename}</span>
                            </div>
                            
                            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                              <div className="space-y-2">
                                <span className="text-[10px] font-bold text-zinc-500 uppercase tracking-wider block">Targeted Recommendations</span>
                                <ul className="text-xs text-zinc-400 space-y-1.5 list-inside list-disc">
                                  {recs.slice(0, 4).map((rec: string, i: number) => (
                                    <li key={i}>{rec}</li>
                                  ))}
                                </ul>
                              </div>
                              <div className="space-y-2">
                                <span className="text-[10px] font-bold text-zinc-500 uppercase tracking-wider block">Missing Keywords Detected</span>
                                <div className="flex flex-wrap gap-1.5">
                                  {kws.map((kw: string, i: number) => (
                                    <span key={i} className="px-2 py-0.5 rounded text-[10px] bg-white/5 border border-white/5 text-zinc-300 font-mono">
                                      {kw}
                                    </span>
                                  ))}
                                </div>
                              </div>
                            </div>
                          </div>
                        );
                      })()}
                    </div>
                  )}

                  {/* TAB: SKILLS */}
                  {detailTab === 'skills' && (
                    <div className="space-y-4">
                      {(() => {
                        const gData = getParsed(selectedSnapshot.skill_gap_data);
                        if (!gData.target_role) {
                          return <p className="text-zinc-500 text-xs py-8 text-center">No skill gap analyses were completed in this journey cycle.</p>;
                        }
                        const exSkills = getParsedList(gData.existing_skills);
                        const msSkills = getParsedList(gData.missing_skills);
                        const prSkills = getParsedList(gData.priority_skills);
                        return (
                          <div className="space-y-4 text-left">
                            <div>
                              <span className="text-[10px] font-bold text-emerald-400 uppercase tracking-wider block">Verified Skills</span>
                              <div className="flex flex-wrap gap-1.5 mt-1.5">
                                {exSkills.map((sk: string, i: number) => (
                                  <span key={i} className="px-2.5 py-1 rounded-lg bg-emerald-500/10 border border-emerald-500/20 text-emerald-300 text-xs">
                                    {sk}
                                  </span>
                                ))}
                              </div>
                            </div>
                            
                            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
                              <div className="space-y-2">
                                <span className="text-[10px] font-bold text-rose-400 uppercase tracking-wider block">Missing Skills Gaps</span>
                                <div className="flex flex-wrap gap-1.5">
                                  {msSkills.map((sk: string, i: number) => (
                                    <span key={i} className="px-2 py-0.5 rounded bg-rose-500/10 border border-rose-500/20 text-rose-400 text-xs">
                                      {sk}
                                    </span>
                                  ))}
                                </div>
                              </div>
                              <div className="space-y-2">
                                <span className="text-[10px] font-bold text-amber-400 uppercase tracking-wider block">High Priority Learning List</span>
                                <div className="flex flex-wrap gap-1.5">
                                  {prSkills.map((sk: string, i: number) => (
                                    <span key={i} className="px-2 py-0.5 rounded bg-amber-500/10 border border-amber-500/20 text-amber-400 text-xs">
                                      {sk}
                                    </span>
                                  ))}
                                </div>
                              </div>
                            </div>
                          </div>
                        );
                      })()}
                    </div>
                  )}

                  {/* TAB: ROADMAP */}
                  {detailTab === 'roadmap' && (
                    <div className="space-y-4">
                      {(() => {
                        const rData = getParsed(selectedSnapshot.roadmap_data);
                        if (!rData.target_role) {
                          return <p className="text-zinc-500 text-xs py-8 text-center">No learning roadmap generated in this journey cycle.</p>;
                        }
                        const p30 = getParsedList(rData.plan_30_day);
                        const p60 = getParsedList(rData.plan_60_day);
                        const p90 = getParsedList(rData.plan_90_day);
                        return (
                          <div className="space-y-4 text-left">
                            {[
                              { label: 'Month 1 (Days 1-30)', data: p30, color: 'border-l-purple-500' },
                              { label: 'Month 2 (Days 31-60)', data: p60, color: 'border-l-indigo-500' },
                              { label: 'Month 3 (Days 61-90)', data: p90, color: 'border-l-brand-500' }
                            ].map((phase, idx) => (
                              <div key={idx} className={`p-4 rounded-xl border-l-4 border-y border-r border-white/5 bg-zinc-900/40 space-y-1.5 ${phase.color}`}>
                                <h4 className="font-bold text-xs text-zinc-300">{phase.label}</h4>
                                <ul className="text-xs text-zinc-400 space-y-1 list-disc list-inside">
                                  {phase.data.map((item: string, i: number) => (
                                    <li key={i}>{item}</li>
                                  ))}
                                </ul>
                              </div>
                            ))}
                          </div>
                        );
                      })()}
                    </div>
                  )}

                  {/* TAB: INTERVIEWS */}
                  {detailTab === 'interviews' && (
                    <div className="space-y-4">
                      {(() => {
                        const iData = getParsedList(selectedSnapshot.interview_data);
                        if (iData.length === 0) {
                          return <p className="text-zinc-500 text-xs py-8 text-center">No mock interviews completed in this journey cycle.</p>;
                        }
                        return (
                          <div className="space-y-4 text-left divide-y divide-white/5">
                            {iData.map((session: any, idx: number) => (
                              <div key={idx} className={`${idx > 0 ? 'pt-4' : ''} space-y-2`}>
                                <div className="flex items-center justify-between">
                                  <h4 className="font-bold text-xs text-zinc-200">Mock Evaluation for: {session.role}</h4>
                                  <span className="px-2 py-0.5 rounded bg-brand-500/10 border border-brand-500/20 text-brand-400 font-bold text-[10px]">
                                    Score: {session.score}%
                                  </span>
                                </div>
                                <div className="p-3 rounded-lg bg-zinc-950/40 border border-white/5 space-y-1">
                                  <span className="text-[9px] font-bold text-zinc-500 uppercase tracking-widest">Question Preview</span>
                                  <p className="text-xs text-zinc-400 leading-relaxed font-mono truncate">
                                    {getParsedList(session.questions)[0] || 'No question details recorded.'}
                                  </p>
                                </div>
                              </div>
                            ))}
                          </div>
                        );
                      })()}
                    </div>
                  )}

                </div>

              </div>
            )}
          </div>

        </div>
      )}
    </div>
  );
}
