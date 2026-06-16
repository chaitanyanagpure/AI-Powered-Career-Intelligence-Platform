import { useEffect, useState } from 'react';
import { ResponsiveContainer, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, Radar, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid } from 'recharts';
import { Award, FileText, CheckCircle, Brain, ArrowUpRight, Cpu, Network, Sparkles } from 'lucide-react';
import API from '../utils/api';

export default function Dashboard({ setActiveTab }: { setActiveTab: (tab: string) => void }) {
  const [stats, setStats] = useState({
    careerScore: 0,
    skillScore: 0,
    resumeScore: 0,
    interviewScore: 0,
    targetRole: 'Not Set',
  });
  
  const [loading, setLoading] = useState(true);
  const [activeAgent, setActiveAgent] = useState<string | null>(null);
  const [recentLogs, setRecentLogs] = useState<any[]>([]);
  const [showResetModal, setShowResetModal] = useState(false);
  const [resetting, setResetting] = useState(false);

  const handleReset = async () => {
    setResetting(true);
    try {
      await API.post('/api/career/reset');
      setStats({
        careerScore: 0,
        skillScore: 0,
        resumeScore: 0,
        interviewScore: 0,
        targetRole: 'Not Set',
      });
      setShowResetModal(false);
      window.location.reload();
    } catch (err) {
      console.error('Failed to reset career journey progress:', err);
      alert('Failed to reset progress. Please try again.');
    } finally {
      setResetting(false);
    }
  };

  // Agent nodes mapping for visualizer
  const agents = [
    { id: 'CareerAdvisorAgent', label: 'Career Advisor', x: 50, y: 15, desc: 'Profiles interests & maps pathways' },
    { id: 'ResumeAnalyzerAgent', label: 'Resume Analyzer', x: 20, y: 35, desc: 'Scores ATS & parses metrics' },
    { id: 'SkillGapAgent', label: 'Skill Gap', x: 80, y: 35, desc: 'Identifies missing key skills' },
    { id: 'LearningRoadmapAgent', label: 'Roadmap Gen', x: 80, y: 65, desc: 'Generates 90-day learning schedules' },
    { id: 'JobMatchingAgent', label: 'Job Matcher', x: 20, y: 65, desc: 'Aligns profiles with active vacancies' },
    { id: 'InterviewPrepAgent', label: 'Interview Prep', x: 50, y: 85, desc: 'Conducts & grades mock sessions' },
    { id: 'CareerCoachAgent', label: 'Career Coach', x: 50, y: 50, desc: 'Coordinates chats & guidelines' },
  ];

  useEffect(() => {
    async function loadDashboardData() {
      try {
        const userRes = await API.get('/api/auth/me');
        const user = userRes.data;
        setStats({
          careerScore: user.career_score || 0,
          skillScore: user.skill_score || 0,
          resumeScore: user.resume_score || 0,
          interviewScore: user.interview_score || 0,
          targetRole: user.target_role || 'Not Set',
        });
        
        // Load recent agent transaction logs
        const logRes = await API.get('/api/logs');
        setRecentLogs(logRes.data.slice(0, 5));
        
        // Randomly highlight active agent for visual demo
        if (logRes.data.length > 0) {
          const latestAgent = logRes.data[0].sender_agent;
          setActiveAgent(latestAgent);
        } else {
          setActiveAgent('CareerCoachAgent');
        }
      } catch (err) {
        console.error('Failed to load dashboard metrics:', err);
      } finally {
        setLoading(false);
      }
    }
    loadDashboardData();

    // Minor interval to simulate ongoing background agent polling
    const interval = setInterval(() => {
      const activeOptions = ['CareerAdvisorAgent', 'SkillGapAgent', 'LearningRoadmapAgent', 'ResumeAnalyzerAgent', 'CareerCoachAgent', null];
      const random = activeOptions[Math.floor(Math.random() * activeOptions.length)];
      setActiveAgent(random);
    }, 4500);

    return () => clearInterval(interval);
  }, []);

  const chartData = [
    { subject: 'System Design', A: stats.skillScore ? Math.max(stats.skillScore - 15, 20) : 0, B: 90, fullMark: 100 },
    { subject: 'Coding Std', A: stats.skillScore ? Math.max(stats.skillScore - 5, 30) : 0, B: 95, fullMark: 100 },
    { subject: 'DB Tuning', A: stats.skillScore ? Math.max(stats.skillScore - 25, 15) : 0, B: 85, fullMark: 100 },
    { subject: 'Cloud Native', A: stats.skillScore ? Math.max(stats.skillScore - 35, 10) : 0, B: 80, fullMark: 100 },
    { subject: 'CI/CD Pipelines', A: stats.skillScore ? Math.max(stats.skillScore - 20, 25) : 0, B: 90, fullMark: 100 },
    { subject: 'API Integrity', A: stats.skillScore ? stats.skillScore : 0, B: 95, fullMark: 100 },
  ];

  const barData = [
    { name: 'ATS Scan', score: stats.resumeScore || 0 },
    { name: 'Mock Quiz', score: stats.interviewScore || 0 },
    { name: 'Skill Matches', score: stats.skillScore || 0 },
  ];

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] space-y-4">
        <div className="w-12 h-12 rounded-full border-t-2 border-brand-500 animate-spin" />
        <p className="text-zinc-500 text-sm">Synchronizing career metrics...</p>
      </div>
    );
  }

  return (
    <div className="space-y-8">
      {/* Welcome Heading */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-3xl font-extrabold tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-white via-zinc-100 to-zinc-400">
            Career Intel Dashboard
          </h1>
          <p className="text-zinc-500 text-sm mt-1">
            Real-time analytics and Multi-Agent status for target role: <span className="text-brand-400 font-semibold">{stats.targetRole}</span>
          </p>
        </div>
        
        <div className="flex items-center gap-3">
          <button 
            onClick={() => setShowResetModal(true)} 
            className="flex items-center gap-2 px-4 py-2 rounded-lg border border-rose-500/30 bg-rose-500/10 hover:bg-rose-500/20 text-rose-400 font-semibold text-xs transition-all duration-200"
          >
            Reset Progress
          </button>
          <button 
            onClick={() => setActiveTab('profile')} 
            className="flex items-center gap-2 px-4 py-2 rounded-lg bg-brand-600 hover:bg-brand-500 text-white font-medium text-sm transition-all duration-200 shadow-lg shadow-brand-500/20"
          >
            Customize Role Targets
            <ArrowUpRight size={16} />
          </button>
        </div>
      </div>

      {/* Analytics Metrics cards Grid */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        {[
          { label: 'Profile Fit Score', value: `${stats.careerScore}%`, icon: Brain, color: 'text-purple-400', bg: 'from-purple-500/10 to-indigo-500/5', desc: 'Advisor Agent fit rating', tab: 'profile' },
          { label: 'Skill Coverage', value: `${stats.skillScore}%`, icon: CheckCircle, color: 'text-emerald-400', bg: 'from-emerald-500/10 to-cyan-500/5', desc: 'Verified technical capacity', tab: 'skill-gap' },
          { label: 'Resume ATS Score', value: `${stats.resumeScore}/100`, icon: FileText, color: 'text-indigo-400', bg: 'from-indigo-500/10 to-brand-500/5', desc: 'ATS parser optimization grade', tab: 'resume' },
          { label: 'Interview Readiness', value: `${stats.interviewScore}%`, icon: Award, color: 'text-amber-400', bg: 'from-amber-500/10 to-yellow-500/5', desc: 'Mock assessment result', tab: 'interview' },
        ].map((card, i) => {
          const Icon = card.icon;
          return (
            <div 
              key={i} 
              onClick={() => setActiveTab(card.tab)}
              className="glass-panel glass-panel-hover p-5 rounded-2xl cursor-pointer bg-gradient-to-br card-glow flex flex-col justify-between min-h-[140px]"
            >
              <div className="flex items-start justify-between">
                <span className="text-xs font-semibold text-zinc-500 uppercase tracking-wider">{card.label}</span>
                <div className={`p-2 rounded-lg bg-white/5 border border-white/5 ${card.color}`}>
                  <Icon size={18} />
                </div>
              </div>
              <div className="mt-4">
                <h3 className="text-2xl font-extrabold text-white">{card.value}</h3>
                <p className="text-[11px] text-zinc-500 mt-1">{card.desc}</p>
              </div>
            </div>
          );
        })}
      </div>

      {/* Network of Agents Visualizer & Analytics Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        
        {/* Multi-Agent Network Visualizer (Takes 2 Columns) */}
        <div className="lg:col-span-2 glass-panel p-6 rounded-2xl flex flex-col justify-between relative overflow-hidden">
          <div className="flex items-center justify-between border-b border-white/5 pb-4 mb-4">
            <div className="flex items-center gap-2">
              <Network size={18} className="text-brand-400" />
              <h2 className="font-bold text-zinc-200">Active Multi-Agent Orchestrator</h2>
            </div>
            <div className="flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-white/5 border border-white/5 text-[10px] text-brand-300">
              <Cpu size={12} className="animate-spin text-brand-400" />
              Gemini Orchestrated
            </div>
          </div>

          {/* Node Grid Layout */}
          <div className="relative h-72 md:h-80 border border-white/5 rounded-xl bg-zinc-950/40 overflow-hidden">
            {/* SVG Background Lines */}
            <svg className="absolute inset-0 w-full h-full pointer-events-none">
              {/* Draw connections to Center Agent (CareerCoach) */}
              {agents.map((agent) => {
                if (agent.id === 'CareerCoachAgent') return null;
                const activeLine = activeAgent === agent.id || activeAgent === 'CareerCoachAgent';
                return (
                  <line
                    key={agent.id}
                    x1={`${agent.x}%`}
                    y1={`${agent.y}%`}
                    x2="50%"
                    y2="50%"
                    stroke={activeLine ? '#8b5cf6' : 'rgba(255,255,255,0.04)'}
                    strokeWidth={activeLine ? '1.5' : '1'}
                    strokeDasharray={activeLine ? '4' : 'none'}
                    className={activeLine ? 'animate-[dash_20s_linear_infinite]' : ''}
                  />
                );
              })}
            </svg>

            {/* Agent Nodes */}
            {agents.map((agent) => {
              const isActive = activeAgent === agent.id;
              return (
                <div
                  key={agent.id}
                  style={{ left: `${agent.x}%`, top: `${agent.y}%` }}
                  className={`
                    absolute -translate-x-1/2 -translate-y-1/2 flex flex-col items-center group
                  `}
                >
                  <div className={`
                    w-10 h-10 rounded-full flex items-center justify-center border transition-all duration-300 relative
                    ${isActive 
                      ? 'bg-brand-600/30 border-brand-400 shadow-[0_0_15px_rgba(139,92,246,0.6)] animate-pulse' 
                      : 'bg-zinc-900 border-white/10 group-hover:border-white/20'}
                  `}>
                    <Cpu size={16} className={isActive ? 'text-brand-300' : 'text-zinc-400'} />
                    {isActive && (
                      <span className="absolute -top-1 -right-1 flex h-2.5 w-2.5">
                        <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-brand-400 opacity-75"></span>
                        <span className="relative inline-flex rounded-full h-2.5 w-2.5 bg-brand-500"></span>
                      </span>
                    )}
                  </div>
                  
                  {/* Tooltip-like label */}
                  <div className="mt-1 bg-zinc-900/95 border border-white/10 px-2 py-0.5 rounded text-[10px] font-semibold text-zinc-300 whitespace-nowrap shadow-xl">
                    {agent.label}
                  </div>
                  
                  {/* Hover detail block */}
                  <div className="absolute top-12 scale-0 group-hover:scale-100 transition-all duration-200 origin-top bg-zinc-900 border border-white/10 p-2 rounded-lg shadow-2xl z-30 w-44 text-[10px] text-zinc-400 pointer-events-none">
                    <p className="font-bold text-zinc-200">{agent.label}</p>
                    <p className="mt-0.5 leading-relaxed">{agent.desc}</p>
                  </div>
                </div>
              );
            })}
          </div>

          {/* Running step logger description */}
          <div className="mt-4 p-3 bg-zinc-950/60 border border-white/5 rounded-xl flex items-center justify-between">
            <div className="flex items-center gap-2 overflow-hidden">
              <span className="flex h-2 w-2 rounded-full bg-emerald-500 animate-pulse flex-shrink-0" />
              <p className="text-[11px] text-zinc-400 truncate font-mono">
                {activeAgent 
                  ? `[Orchestrator] Active state: Running task on node -> ${activeAgent}`
                  : '[Orchestrator] IDLE: Waiting for user actions...'}
              </p>
            </div>
            <button 
              onClick={() => setActiveTab('logs')}
              className="text-[10px] font-semibold text-brand-400 hover:text-brand-300 transition-colors flex-shrink-0"
            >
              Analyze Traces
            </button>
          </div>
        </div>

        {/* Radar Chart (Takes 1 Column) */}
        <div className="glass-panel p-6 rounded-2xl flex flex-col justify-between">
          <div className="border-b border-white/5 pb-4 mb-4">
            <h2 className="font-bold text-zinc-200">Skill Competency Mapping</h2>
            <p className="text-zinc-500 text-[11px] mt-0.5">Existing skills compared to target profile</p>
          </div>

          <div className="h-60 flex items-center justify-center">
            {stats.skillScore > 0 ? (
              <ResponsiveContainer width="100%" height="100%">
                <RadarChart cx="50%" cy="50%" outerRadius="75%" data={chartData}>
                  <PolarGrid stroke="rgba(255,255,255,0.05)" />
                  <PolarAngleAxis dataKey="subject" tick={{ fill: 'rgba(255,255,255,0.5)', fontSize: 9 }} />
                  <PolarRadiusAxis angle={30} domain={[0, 100]} tick={{ fill: 'rgba(255,255,255,0.3)', fontSize: 8 }} />
                  <Radar name="User Gaps" dataKey="A" stroke="#8b5cf6" fill="#8b5cf6" fillOpacity={0.3} />
                </RadarChart>
              </ResponsiveContainer>
            ) : (
              <div className="flex flex-col items-center justify-center text-center p-4">
                <Brain size={36} className="text-zinc-700 mb-2" />
                <p className="text-zinc-500 text-xs leading-relaxed">No assessment records found.<br />Run profile targets to see mappings.</p>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Bar Chart Summary & Agent Logs */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        
        {/* Score Progress Metrics */}
        <div className="glass-panel p-6 rounded-2xl flex flex-col justify-between">
          <div>
            <h2 className="font-bold text-zinc-200">System Integration Status</h2>
            <p className="text-zinc-500 text-[11px] mt-0.5">Aggregated metrics comparison</p>
          </div>

          <div className="h-56 mt-4">
            {stats.skillScore > 0 || stats.resumeScore > 0 ? (
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={barData} margin={{ top: 10, right: 10, left: -25, bottom: 0 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.03)" />
                  <XAxis dataKey="name" tick={{ fill: 'rgba(255,255,255,0.4)', fontSize: 10 }} />
                  <YAxis tick={{ fill: 'rgba(255,255,255,0.4)', fontSize: 10 }} domain={[0, 100]} />
                  <Tooltip 
                    contentStyle={{ backgroundColor: '#18181b', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '8px' }}
                    labelStyle={{ color: '#fff', fontWeight: 'bold' }}
                  />
                  <Bar dataKey="score" fill="url(#colorScore)" radius={[4, 4, 0, 0]}>
                    <defs>
                      <linearGradient id="colorScore" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor="#8b5cf6" stopOpacity={0.8}/>
                        <stop offset="95%" stopColor="#6366f1" stopOpacity={0.2}/>
                      </linearGradient>
                    </defs>
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            ) : (
              <div className="flex flex-col items-center justify-center text-center h-full">
                <p className="text-zinc-600 text-xs">Run assessment to enable chart metrics.</p>
              </div>
            )}
          </div>
        </div>

        {/* Live Agent Logs Stream */}
        <div className="lg:col-span-2 glass-panel p-6 rounded-2xl flex flex-col justify-between">
          <div className="flex items-center justify-between border-b border-white/5 pb-4 mb-4">
            <div>
              <h2 className="font-bold text-zinc-200">Recent Orchestration Logs</h2>
              <p className="text-zinc-500 text-[11px] mt-0.5">Subsystem transactions history</p>
            </div>
            <button 
              onClick={() => setActiveTab('logs')}
              className="text-xs font-semibold text-zinc-400 hover:text-white transition-colors"
            >
              View All
            </button>
          </div>

          <div className="space-y-3 min-h-[220px]">
            {recentLogs.length > 0 ? (
              recentLogs.map((log, index) => (
                <div key={index} className="p-3 bg-zinc-950/40 border border-white/5 rounded-xl flex items-center justify-between text-xs">
                  <div className="flex items-center gap-3 overflow-hidden">
                    <div className="px-2 py-0.5 rounded bg-brand-500/10 border border-brand-500/20 text-brand-400 font-mono text-[9px] uppercase">
                      {(log.sender_agent || '').replace('Agent', '')}
                    </div>
                    <div className="overflow-hidden">
                      <p className="text-zinc-200 font-medium truncate">{log.action}</p>
                      <p className="text-[10px] text-zinc-500 truncate mt-0.5">To: {(log.receiver_agent || '').replace('Agent', '')}</p>
                    </div>
                  </div>
                  <span className="text-[10px] text-zinc-500 font-mono flex-shrink-0 ml-4">
                    {new Date(log.timestamp).toLocaleTimeString()}
                  </span>
                </div>
              ))
            ) : (
              <div className="flex flex-col items-center justify-center text-center py-12">
                <Sparkles size={24} className="text-zinc-700 mb-2" />
                <p className="text-zinc-500 text-xs leading-relaxed">No orchestration records logs yet.<br />Trigger assessments or upload resumes to run agents.</p>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Reset progress confirmation modal */}
      {showResetModal && (
        <div className="fixed inset-0 bg-black/60 backdrop-blur-sm z-50 flex items-center justify-center p-4">
          <div className="glass-panel max-w-md w-full p-6 rounded-2xl border border-white/10 shadow-2xl space-y-6 animate-in fade-in zoom-in-95 duration-200">
            <div>
              <h3 className="text-lg font-bold text-white">Reset Career Journey?</h3>
              <p className="text-zinc-400 text-xs mt-2">
                You are about to reset your current career progress and start a new journey.
              </p>
            </div>
            
            <div className="p-4 rounded-xl bg-white/5 border border-white/5 space-y-2">
              <span className="text-[10px] font-bold text-zinc-500 uppercase tracking-wider">The following data will be archived:</span>
              <ul className="text-xs text-zinc-400 space-y-1 list-disc list-inside">
                <li>Profile data</li>
                <li>Resume analysis results</li>
                <li>Skill gap assessments</li>
                <li>Learning roadmaps</li>
                <li>Mock interview results</li>
                <li>Career readiness scores</li>
                <li>Dashboard statistics</li>
              </ul>
            </div>
            
            <p className="text-xs text-zinc-500 leading-relaxed">
              Your historical data will remain available in the History section. This action cannot be undone.
            </p>
            
            <div className="flex items-center justify-end gap-3 pt-2">
              <button 
                onClick={() => setShowResetModal(false)}
                disabled={resetting}
                className="px-4 py-2 rounded-xl text-xs font-semibold text-zinc-400 hover:text-white transition-colors bg-white/5 hover:bg-white/10 border border-white/5"
              >
                Cancel
              </button>
              <button 
                onClick={handleReset}
                disabled={resetting}
                className="px-4 py-2 rounded-xl text-xs font-semibold text-white bg-rose-600 hover:bg-rose-500 transition-colors shadow-lg shadow-rose-600/20 disabled:bg-rose-800"
              >
                {resetting ? 'Resetting...' : 'Reset & Archive'}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
