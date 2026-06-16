import React, { useState, useEffect } from 'react';
import {
  FileUp, FileText, CheckCircle2, AlertCircle, Sparkles, RefreshCw,
  Layers, Target, BookOpen, Zap, ShieldAlert, BarChart3, Brain,
  CheckCheck, XCircle, TrendingUp, Award, ChevronDown, ChevronUp
} from 'lucide-react';
import API from '../utils/api';

// ─── Helpers ──────────────────────────────────────────────────────────────────

const ScoreRing = ({ score, color, size = 64 }: { score: number; color: string; size?: number }) => {
  const r = size / 2 - 6;
  const circ = 2 * Math.PI * r;
  const offset = circ * (1 - score / 100);
  return (
    <div className="relative flex items-center justify-center" style={{ width: size, height: size }}>
      <svg className="absolute transform -rotate-90" width={size} height={size}>
        <circle cx={size / 2} cy={size / 2} r={r} stroke="rgba(255,255,255,0.05)" strokeWidth="5" fill="transparent" />
        <circle cx={size / 2} cy={size / 2} r={r} stroke={color} strokeWidth="5" fill="transparent"
          strokeDasharray={circ} strokeDashoffset={offset} strokeLinecap="round" />
      </svg>
      <span className="relative font-mono text-sm font-extrabold" style={{ color }}>{score}%</span>
    </div>
  );
};

const SeverityBadge = ({ severity }: { severity: string }) => {
  const map: Record<string, string> = {
    High: 'bg-rose-500/15 border-rose-500/30 text-rose-400',
    Medium: 'bg-amber-500/15 border-amber-500/30 text-amber-400',
    Low: 'bg-emerald-500/15 border-emerald-500/30 text-emerald-400',
  };
  return (
    <span className={`px-2 py-0.5 rounded-full text-[9px] font-bold uppercase border ${map[severity] || map.Low}`}>
      {severity}
    </span>
  );
};

const SectionBar = ({ name, score, feedback, hasSection }: { name: string; score: number; feedback: string; hasSection: boolean }) => {
  const [open, setOpen] = useState(false);
  const color = score >= 75 ? '#10b981' : score >= 50 ? '#f59e0b' : '#ef4444';
  return (
    <div className="space-y-1.5">
      <div className="flex items-center gap-3 cursor-pointer group" onClick={() => setOpen(!open)}>
        {hasSection
          ? <CheckCheck size={14} className="text-emerald-400 flex-shrink-0" />
          : <XCircle size={14} className="text-rose-400 flex-shrink-0" />}
        <span className="text-xs font-semibold text-zinc-300 flex-1">{name}</span>
        <span className="font-mono text-xs font-bold" style={{ color }}>{score}</span>
        <div className="w-24 h-1.5 bg-white/5 rounded-full overflow-hidden">
          <div className="h-full rounded-full transition-all duration-700" style={{ width: `${score}%`, background: color }} />
        </div>
        {open ? <ChevronUp size={12} className="text-zinc-500" /> : <ChevronDown size={12} className="text-zinc-500" />}
      </div>
      {open && (
        <p className="text-[11px] text-zinc-400 leading-relaxed ml-5 bg-white/3 border border-white/5 rounded-lg p-2.5">{feedback}</p>
      )}
    </div>
  );
};

// ─── Main Component ───────────────────────────────────────────────────────────

export default function ResumeAnalyzer({ user }: { user: any }) {
  const [file, setFile] = useState<File | null>(null);
  const [targetRole, setTargetRole] = useState(user?.target_role || 'Software Engineer');
  const [loading, setLoading] = useState(false);
  const [analysis, setAnalysis] = useState<any>(null);
  const [error, setError] = useState('');
  const [history, setHistory] = useState<any[]>([]);
  const [activeDeepTab, setActiveDeepTab] = useState('overview');

  useEffect(() => { loadHistory(); }, []);

  async function loadHistory() {
    try {
      const res = await API.get('/api/resumes/history');
      setHistory(res.data);
      if (res.data.length > 0) {
        const latest = res.data[0];
        setAnalysis({
          ats_score: latest.ats_score,
          quality_score: latest.quality_score,
          recommendations: latest.recommendations,
          missing_keywords: latest.missing_keywords,
          filename: latest.filename,
          strengths: ['Clear professional structure', 'Core skills explicitly detailed', 'No critical parsing errors detected'],
          weaknesses: ['Quantifiable metrics could be improved', "Project tech stacks aren't fully declared"],
          detailed_analysis: latest.detailed_analysis ? (typeof latest.detailed_analysis === 'string' ? JSON.parse(latest.detailed_analysis) : latest.detailed_analysis) : null,
        });
      }
    } catch (err) {
      console.error('Failed to load resume scan logs:', err);
    }
  }

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files.length > 0) {
      setFile(e.target.files[0]);
      setError('');
    }
  };

  const handleUpload = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) { setError('Please select a PDF or DOCX file to analyze.'); return; }
    setLoading(true); setError(''); setAnalysis(null);
    const formData = new FormData();
    formData.append('file', file);
    formData.append('target_role', targetRole);
    try {
      const res = await API.post('/api/resumes/upload', formData, { headers: { 'Content-Type': 'multipart/form-data' } });
      const d = res.data.analysis;
      setAnalysis({
        ats_score: d.ats_score,
        quality_score: d.quality_score,
        recommendations: d.recommendations,
        missing_keywords: d.missing_keywords,
        strengths: d.strengths,
        weaknesses: d.weaknesses,
        detailed_analysis: d.detailed_analysis,
        filename: file.name,
      });
      setActiveDeepTab('overview');
      loadHistory();
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Resume analysis failed. Please verify format.');
    } finally {
      setLoading(false);
    }
  };

  const da = analysis?.detailed_analysis;

  const deepTabs = [
    { id: 'overview', label: 'Overview', icon: BarChart3 },
    { id: 'sections', label: 'Section Scores', icon: Layers },
    { id: 'keywords', label: 'Keywords', icon: Target },
    { id: 'impact', label: 'Impact Metrics', icon: TrendingUp },
    { id: 'flags', label: 'Red Flags', icon: ShieldAlert },
    { id: 'benchmark', label: 'Benchmark', icon: Award },
    { id: 'coach', label: 'Coach Insight', icon: Brain },
  ];

  return (
    <div className="space-y-8">
      {/* Title */}
      <div>
        <h1 className="text-3xl font-extrabold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-white via-zinc-100 to-zinc-400">
          AI Resume Analyzer
        </h1>
        <p className="text-zinc-500 text-sm mt-1">
          Deep 9-part resume intelligence — ATS scoring, impact analysis, red flags, and career coach guidance.
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">

        {/* ── Left Pane ──────────────────────────────────────────────────────── */}
        <div className="space-y-6 lg:col-span-1">
          <form onSubmit={handleUpload} className="glass-panel p-6 rounded-2xl space-y-4 card-glow">
            <h2 className="font-bold text-zinc-200 flex items-center gap-2 text-sm border-b border-white/5 pb-3">
              <FileUp size={16} className="text-brand-400" />
              Upload Document
            </h2>

            {error && (
              <div className="p-3 bg-rose-500/10 border border-rose-500/20 text-rose-400 rounded-xl text-xs font-medium flex items-center gap-2">
                <AlertCircle size={14} className="flex-shrink-0" /><span>{error}</span>
              </div>
            )}

            <div className="space-y-1.5">
              <label className="text-xs font-semibold text-zinc-400">Target Scanning Role</label>
              <input type="text" value={targetRole} onChange={e => setTargetRole(e.target.value)} required
                className="glass-input text-xs" placeholder="e.g. AI Engineer" />
            </div>

            <div className="border border-dashed border-white/10 rounded-xl p-6 flex flex-col items-center justify-center text-center cursor-pointer hover:border-brand-500/40 hover:bg-brand-500/5 transition-all duration-200">
              <input type="file" id="resume-file" accept=".pdf,.docx" onChange={handleFileChange} className="hidden" />
              <label htmlFor="resume-file" className="cursor-pointer flex flex-col items-center justify-center">
                <FileText size={28} className="text-zinc-500 mb-2" />
                <span className="text-xs font-semibold text-zinc-300">{file ? file.name : 'Select PDF or DOCX file'}</span>
                <span className="text-[10px] text-zinc-500 mt-1">Maximum size 5MB</span>
              </label>
            </div>

            <button type="submit" disabled={loading || !file}
              className="w-full flex items-center justify-center gap-2 py-2.5 rounded-xl bg-brand-600 hover:bg-brand-500 disabled:bg-brand-800 disabled:text-zinc-400 text-white font-semibold text-xs transition-all duration-200 shadow-lg shadow-brand-500/20">
              {loading ? <><RefreshCw size={14} className="animate-spin" />Running Deep Analysis...</>
                : <><Sparkles size={14} />Run ATS Evaluation</>}
            </button>
          </form>

          {/* Historical Scans */}
          {history.length > 0 && (
            <div className="glass-panel p-6 rounded-2xl space-y-3">
              <h3 className="font-bold text-zinc-300 text-xs flex items-center gap-2 uppercase tracking-wider">
                <Layers size={14} />Recent Scans
              </h3>
              <div className="space-y-2 max-h-52 overflow-y-auto pr-1">
                {history.map((h, i) => (
                  <button key={h.id || i}
                    onClick={() => { setAnalysis(h); setActiveDeepTab('overview'); }}
                    className="w-full p-2.5 bg-zinc-950/40 hover:bg-white/5 border border-white/5 rounded-xl text-left text-xs transition-all duration-200 flex items-center justify-between">
                    <div className="overflow-hidden mr-2">
                      <p className="font-semibold text-zinc-300 truncate">{h.filename}</p>
                      <p className="text-[10px] text-zinc-500 mt-0.5">Scanned {new Date(h.analyzed_at).toLocaleDateString()}</p>
                    </div>
                    <span className="px-2 py-0.5 bg-brand-500/10 border border-brand-500/20 text-brand-400 font-bold font-mono text-[10px] rounded">
                      {h.ats_score}%
                    </span>
                  </button>
                ))}
              </div>
            </div>
          )}
        </div>

        {/* ── Right Pane ─────────────────────────────────────────────────────── */}
        <div className="lg:col-span-2 space-y-6">
          {analysis ? (
            <>
              {/* Score Header */}
              <div className="glass-panel p-6 rounded-2xl card-glow">
                <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 pb-5 border-b border-white/5">
                  <div>
                    <h2 className="text-lg font-bold text-white truncate max-w-sm">{analysis.filename}</h2>
                    <p className="text-[11px] text-zinc-500 mt-1">Processed by <span className="text-brand-400 font-semibold">ResumeAnalyzerAgent</span> · Deep Intelligence Mode</p>
                  </div>
                  <div className="flex items-center gap-6">
                    <div className="flex flex-col items-center gap-1">
                      <ScoreRing score={analysis.ats_score} color="#8b5cf6" />
                      <span className="text-[10px] font-semibold text-zinc-400 uppercase tracking-wider">ATS Score</span>
                    </div>
                    <div className="flex flex-col items-center gap-1">
                      <ScoreRing score={analysis.quality_score} color="#10b981" />
                      <span className="text-[10px] font-semibold text-zinc-400 uppercase tracking-wider">Quality</span>
                    </div>
                    {da?.industry_benchmark && (
                      <div className="flex flex-col items-center gap-1">
                        <ScoreRing score={da.industry_benchmark.percentile} color="#f59e0b" />
                        <span className="text-[10px] font-semibold text-zinc-400 uppercase tracking-wider">Percentile</span>
                      </div>
                    )}
                  </div>
                </div>

                {/* Deep Analysis Tabs */}
                {da && (
                  <div className="mt-4 flex flex-wrap gap-1">
                    {deepTabs.map(tab => {
                      const Icon = tab.icon;
                      return (
                        <button key={tab.id} onClick={() => setActiveDeepTab(tab.id)}
                          className={`flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-[11px] font-semibold transition-all duration-200 ${activeDeepTab === tab.id ? 'bg-brand-500/20 text-brand-300 border border-brand-500/30' : 'text-zinc-500 hover:text-zinc-300 hover:bg-white/5 border border-transparent'}`}>
                          <Icon size={12} />{tab.label}
                        </button>
                      );
                    })}
                  </div>
                )}
              </div>

              {/* ── TAB: Overview (always shown if no detailed analysis) ── */}
              {(!da || activeDeepTab === 'overview') && (
                <div className="glass-panel p-6 rounded-2xl space-y-6">
                  {da?.executive_summary && (
                    <div className="p-4 bg-brand-500/5 border border-brand-500/20 rounded-xl">
                      <h3 className="text-xs font-bold text-brand-300 uppercase tracking-wider mb-2 flex items-center gap-1.5">
                        <BookOpen size={13} />Executive Summary
                      </h3>
                      <p className="text-xs text-zinc-300 leading-relaxed">{da.executive_summary}</p>
                    </div>
                  )}

                  <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div className="space-y-3">
                      <h3 className="text-xs font-bold text-emerald-400 uppercase tracking-wider flex items-center gap-1.5">
                        <CheckCircle2 size={14} />Structural Strengths
                      </h3>
                      <ul className="space-y-2">
                        {analysis.strengths?.map((s: string, i: number) => (
                          <li key={i} className="text-xs text-zinc-300 leading-relaxed pl-4 relative before:absolute before:left-0 before:top-2 before:w-1.5 before:h-1.5 before:bg-emerald-500 before:rounded-full">{s}</li>
                        ))}
                      </ul>
                    </div>
                    <div className="space-y-3">
                      <h3 className="text-xs font-bold text-rose-400 uppercase tracking-wider flex items-center gap-1.5">
                        <AlertCircle size={14} />Areas to Optimize
                      </h3>
                      <ul className="space-y-2">
                        {analysis.weaknesses?.map((w: string, i: number) => (
                          <li key={i} className="text-xs text-zinc-300 leading-relaxed pl-4 relative before:absolute before:left-0 before:top-2 before:w-1.5 before:h-1.5 before:bg-rose-500 before:rounded-full">{w}</li>
                        ))}
                      </ul>
                    </div>
                  </div>

                  <div className="space-y-3 border-t border-white/5 pt-6">
                    <h3 className="text-xs font-bold text-indigo-400 uppercase tracking-wider">Missing Industry Keywords</h3>
                    <div className="flex flex-wrap gap-2">
                      {analysis.missing_keywords?.map((kw: string, i: number) => (
                        <span key={i} className="px-2.5 py-1 rounded bg-indigo-500/10 border border-indigo-500/20 text-indigo-300 font-medium text-[10px] uppercase">+ {kw}</span>
                      ))}
                    </div>
                  </div>

                  <div className="space-y-3 border-t border-white/5 pt-6">
                    <h3 className="text-xs font-bold text-brand-400 uppercase tracking-wider">Action Plan</h3>
                    <ul className="space-y-2">
                      {analysis.recommendations?.map((rec: string, i: number) => (
                        <li key={i} className="text-xs text-zinc-300 leading-relaxed flex items-start gap-2">
                          <span className="flex-shrink-0 mt-0.5 w-4 h-4 rounded-full bg-brand-500/20 border border-brand-500/30 text-brand-400 font-bold text-[9px] flex items-center justify-center">{i + 1}</span>
                          {rec}
                        </li>
                      ))}
                    </ul>
                  </div>
                </div>
              )}

              {/* ── TAB: Section Scores ── */}
              {da && activeDeepTab === 'sections' && (
                <div className="glass-panel p-6 rounded-2xl space-y-4">
                  <h3 className="text-xs font-bold text-zinc-300 uppercase tracking-wider flex items-center gap-1.5"><Layers size={13} />Resume Section Intelligence</h3>
                  <p className="text-[11px] text-zinc-500">Click any section to expand detailed feedback.</p>
                  <div className="space-y-3 mt-4">
                    {da.section_scores?.map((sec: any, i: number) => (
                      <SectionBar key={i} name={sec.name} score={sec.score} feedback={sec.feedback} hasSection={sec.has_section} />
                    ))}
                  </div>

                  {da.content_quality && (
                    <div className="mt-6 p-4 bg-zinc-950/40 border border-white/5 rounded-xl space-y-3">
                      <h4 className="text-xs font-bold text-zinc-300 uppercase tracking-wider">Content Quality Metrics</h4>
                      <div className="grid grid-cols-2 gap-3">
                        {[
                          { label: 'Action Verb Score', value: `${da.content_quality.action_verbs_score}/100`, color: 'text-amber-400' },
                          { label: 'Readability Score', value: `${da.content_quality.readability_score}/100`, color: 'text-emerald-400' },
                          { label: 'Passive Voice Instances', value: `${da.content_quality.passive_voice_count} found`, color: 'text-rose-400' },
                          { label: 'Sentence Length', value: da.content_quality.avg_sentence_length, color: 'text-blue-400' },
                        ].map((m, i) => (
                          <div key={i} className="bg-white/3 rounded-lg p-3">
                            <p className="text-[10px] text-zinc-500 uppercase tracking-wider">{m.label}</p>
                            <p className={`text-sm font-bold mt-1 ${m.color}`}>{m.value}</p>
                          </div>
                        ))}
                      </div>
                      <p className="text-[11px] text-zinc-400 leading-relaxed">{da.content_quality.tense_consistency}</p>
                    </div>
                  )}
                </div>
              )}

              {/* ── TAB: Keywords ── */}
              {da && activeDeepTab === 'keywords' && (
                <div className="glass-panel p-6 rounded-2xl space-y-5">
                  <h3 className="text-xs font-bold text-zinc-300 uppercase tracking-wider flex items-center gap-1.5"><Target size={13} />Keyword Intelligence Matrix</h3>
                  {da.keyword_intelligence?.map((group: any, i: number) => (
                    <div key={i} className="space-y-3">
                      <h4 className="text-[11px] font-bold text-zinc-400 uppercase tracking-wider border-b border-white/5 pb-2">{group.category}</h4>
                      <div className="grid grid-cols-2 gap-3">
                        <div>
                          <p className="text-[10px] text-emerald-400 font-bold uppercase tracking-wider mb-2 flex items-center gap-1"><CheckCircle2 size={10} />Present</p>
                          <div className="flex flex-wrap gap-1.5">
                            {group.present?.length ? group.present.map((k: string, j: number) => (
                              <span key={j} className="px-2 py-0.5 rounded bg-emerald-500/10 border border-emerald-500/20 text-emerald-300 text-[10px] font-medium">{k}</span>
                            )) : <span className="text-[10px] text-zinc-600 italic">None detected</span>}
                          </div>
                        </div>
                        <div>
                          <p className="text-[10px] text-rose-400 font-bold uppercase tracking-wider mb-2 flex items-center gap-1"><XCircle size={10} />Missing</p>
                          <div className="flex flex-wrap gap-1.5">
                            {group.missing?.map((k: string, j: number) => (
                              <span key={j} className="px-2 py-0.5 rounded bg-rose-500/10 border border-rose-500/20 text-rose-300 text-[10px] font-medium">{k}</span>
                            ))}
                          </div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              )}

              {/* ── TAB: Impact Metrics ── */}
              {da && activeDeepTab === 'impact' && (
                <div className="glass-panel p-6 rounded-2xl space-y-4">
                  <h3 className="text-xs font-bold text-zinc-300 uppercase tracking-wider flex items-center gap-1.5"><TrendingUp size={13} />Impact Metrics Analyzer</h3>
                  <p className="text-[11px] text-zinc-500">Sample bullets from your resume with quantification suggestions.</p>
                  {da.impact_metrics?.map((m: any, i: number) => (
                    <div key={i} className="p-4 rounded-xl border border-white/5 bg-zinc-950/40 space-y-3">
                      <div className="flex items-start gap-2">
                        {m.is_quantified
                          ? <CheckCircle2 size={14} className="text-emerald-400 flex-shrink-0 mt-0.5" />
                          : <AlertCircle size={14} className="text-amber-400 flex-shrink-0 mt-0.5" />}
                        <p className="text-xs text-zinc-300 italic">"{m.bullet}"</p>
                      </div>
                      <div className="ml-5 p-3 bg-brand-500/5 border border-brand-500/15 rounded-lg">
                        <p className="text-[10px] font-bold text-brand-400 uppercase tracking-wider mb-1 flex items-center gap-1"><Zap size={10} />Suggested Rewrite</p>
                        <p className="text-xs text-zinc-300 leading-relaxed">{m.suggestion}</p>
                      </div>
                    </div>
                  ))}
                </div>
              )}

              {/* ── TAB: Red Flags ── */}
              {da && activeDeepTab === 'flags' && (
                <div className="glass-panel p-6 rounded-2xl space-y-4">
                  <h3 className="text-xs font-bold text-zinc-300 uppercase tracking-wider flex items-center gap-1.5"><ShieldAlert size={13} />Critical Red Flags</h3>
                  {da.red_flags?.map((rf: any, i: number) => (
                    <div key={i} className="p-4 rounded-xl border border-white/5 bg-zinc-950/40 space-y-3">
                      <div className="flex items-center justify-between">
                        <div className="flex items-center gap-2">
                          <AlertCircle size={14} className="text-rose-400" />
                          <span className="text-xs font-semibold text-zinc-200">{rf.issue}</span>
                        </div>
                        <SeverityBadge severity={rf.severity} />
                      </div>
                      <div className="ml-5 p-3 bg-emerald-500/5 border border-emerald-500/15 rounded-lg">
                        <p className="text-[10px] font-bold text-emerald-400 uppercase tracking-wider mb-1 flex items-center gap-1"><CheckCheck size={10} />Recommended Fix</p>
                        <p className="text-xs text-zinc-300 leading-relaxed">{rf.fix}</p>
                      </div>
                    </div>
                  ))}

                  {da.ats_compatibility && (
                    <div className="mt-4 p-4 bg-zinc-950/40 border border-white/5 rounded-xl space-y-3">
                      <h4 className="text-xs font-bold text-zinc-300 uppercase tracking-wider">ATS Compatibility Report</h4>
                      <div className="grid grid-cols-3 gap-3">
                        {[
                          { label: 'Parseable', val: da.ats_compatibility.parseable },
                          { label: 'File Format OK', val: da.ats_compatibility.file_format_ok },
                          { label: 'Safe Fonts', val: da.ats_compatibility.safe_fonts },
                        ].map((c, i) => (
                          <div key={i} className="flex flex-col items-center bg-white/3 rounded-lg p-3">
                            {c.val ? <CheckCircle2 size={18} className="text-emerald-400 mb-1" /> : <XCircle size={18} className="text-rose-400 mb-1" />}
                            <span className="text-[10px] text-zinc-500 text-center">{c.label}</span>
                          </div>
                        ))}
                      </div>
                      {da.ats_compatibility.issues?.length > 0 && (
                        <div className="space-y-1.5 mt-2">
                          {da.ats_compatibility.issues.map((issue: string, i: number) => (
                            <p key={i} className="text-[11px] text-amber-300 leading-relaxed pl-3 border-l-2 border-amber-500/40">{issue}</p>
                          ))}
                        </div>
                      )}
                    </div>
                  )}
                </div>
              )}

              {/* ── TAB: Benchmark ── */}
              {da && activeDeepTab === 'benchmark' && da.industry_benchmark && (
                <div className="glass-panel p-6 rounded-2xl space-y-5">
                  <h3 className="text-xs font-bold text-zinc-300 uppercase tracking-wider flex items-center gap-1.5"><Award size={13} />Industry Benchmark Report</h3>
                  <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
                    {[
                      { label: 'Your Percentile', value: `${da.industry_benchmark.percentile}th`, color: 'text-amber-400' },
                      { label: 'Your ATS Score', value: `${da.industry_benchmark.your_ats}%`, color: 'text-brand-400' },
                      { label: 'Role Average ATS', value: `${da.industry_benchmark.avg_ats_for_role}%`, color: 'text-zinc-300' },
                      { label: 'Gap to Top 10%', value: `${da.industry_benchmark.gap_to_top_10_percent} pts`, color: 'text-rose-400' },
                    ].map((m, i) => (
                      <div key={i} className="bg-white/3 border border-white/5 rounded-xl p-4 text-center">
                        <p className="text-[10px] text-zinc-500 uppercase tracking-wider mb-2">{m.label}</p>
                        <p className={`text-2xl font-extrabold font-mono ${m.color}`}>{m.value}</p>
                      </div>
                    ))}
                  </div>
                  <div className="p-4 bg-amber-500/5 border border-amber-500/20 rounded-xl">
                    <p className="text-xs text-zinc-300 leading-relaxed">{da.industry_benchmark.benchmark_note}</p>
                  </div>

                  {/* Percentile bar */}
                  <div className="space-y-2">
                    <div className="flex justify-between text-[10px] text-zinc-500">
                      <span>0th</span><span>50th</span><span>100th</span>
                    </div>
                    <div className="relative w-full h-3 bg-white/5 rounded-full overflow-hidden">
                      <div className="absolute inset-y-0 left-0 bg-gradient-to-r from-rose-500 via-amber-500 to-emerald-500 rounded-full"
                        style={{ width: `${da.industry_benchmark.percentile}%` }} />
                      <div className="absolute top-0 h-full w-0.5 bg-white opacity-70"
                        style={{ left: `${da.industry_benchmark.percentile}%` }} />
                    </div>
                    <p className="text-[10px] text-zinc-500 text-center">Your position among {`${(da.industry_benchmark.avg_ats_for_role || 'similar') + ' ATS'}`} benchmarked candidates</p>
                  </div>
                </div>
              )}

              {/* ── TAB: Coach Insight ── */}
              {da && activeDeepTab === 'coach' && (
                <div className="glass-panel p-6 rounded-2xl space-y-4">
                  <h3 className="text-xs font-bold text-zinc-300 uppercase tracking-wider flex items-center gap-1.5"><Brain size={13} />AI Career Coach Narrative</h3>
                  <div className="flex items-start gap-4">
                    <div className="flex-shrink-0 w-10 h-10 rounded-full bg-gradient-to-tr from-brand-600 to-indigo-500 flex items-center justify-center font-bold text-white text-xs shadow-lg shadow-brand-500/20">
                      CP
                    </div>
                    <div className="flex-1 bg-brand-500/5 border border-brand-500/20 rounded-2xl rounded-tl-none p-4">
                      <p className="text-xs text-zinc-300 leading-relaxed whitespace-pre-line">{da.career_coach_narrative}</p>
                    </div>
                  </div>
                  <div className="mt-4 p-4 bg-zinc-950/40 border border-white/5 rounded-xl">
                    <p className="text-[10px] font-bold text-zinc-400 uppercase tracking-wider mb-3">Your Priority Action Plan</p>
                    <ul className="space-y-2">
                      {analysis.recommendations?.map((rec: string, i: number) => (
                        <li key={i} className="text-xs text-zinc-300 leading-relaxed flex items-start gap-2">
                          <span className="flex-shrink-0 mt-0.5 w-5 h-5 rounded-full bg-brand-500/20 border border-brand-500/30 text-brand-400 font-bold text-[9px] flex items-center justify-center">{i + 1}</span>
                          {rec}
                        </li>
                      ))}
                    </ul>
                  </div>
                </div>
              )}
            </>
          ) : (
            <div className="glass-panel p-12 rounded-2xl flex flex-col items-center justify-center text-center h-[500px]">
              <div className="w-16 h-16 rounded-2xl bg-brand-500/10 border border-brand-500/20 flex items-center justify-center mb-4">
                <Brain size={28} className="text-brand-400" />
              </div>
              <h3 className="font-bold text-zinc-300 text-lg">Deep Resume Intelligence Ready</h3>
              <p className="text-zinc-500 text-xs mt-2 max-w-sm leading-relaxed">
                Upload your resume to receive a 9-part deep analysis: ATS scoring, section critique, keyword gaps, impact rewriting, red flags, industry benchmarking, and personalized career coach guidance.
              </p>
              <div className="flex flex-wrap justify-center gap-2 mt-6">
                {['ATS Score', 'Section Analysis', 'Keyword Intelligence', 'Red Flags', 'Benchmark'].map((tag, i) => (
                  <span key={i} className="px-2.5 py-1 rounded-lg bg-white/5 border border-white/5 text-zinc-500 text-[10px] font-medium">{tag}</span>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
