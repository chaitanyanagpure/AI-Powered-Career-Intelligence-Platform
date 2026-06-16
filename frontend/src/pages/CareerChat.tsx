import { useState, useRef, useEffect } from 'react';
import { 
  Send, Sparkles, Cpu, ChevronDown, ChevronUp, Compass, Bot,
  Plus, Search, Trash2, Edit3, Check, X, MessageSquare 
} from 'lucide-react';
import API from '../utils/api';

interface Message {
  sender: 'user' | 'coach';
  text: string;
  suggestedQuestions?: string[];
  agentLogs?: any[];
}

interface ChatSession {
  id: string;
  title: string;
  created_at: string;
  updated_at: string;
  last_message_preview?: string;
  agents_used?: string[];
}

const getInitials = (name: string) => {
  if (!name) return 'U';
  const parts = name.trim().split(/\s+/);
  if (parts.length === 1) return parts[0].substring(0, 2).toUpperCase();
  return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase();
};

export default function CareerChat({ user }: { user: any }) {
  // Chat List & Active Session States
  const [sessions, setSessions] = useState<ChatSession[]>([]);
  const [activeSessionId, setActiveSessionId] = useState<string | null>(null);
  const [sessionsLoading, setSessionsLoading] = useState(true);

  // Search & Edit States
  const [searchQuery, setSearchQuery] = useState('');
  const [editingSessionId, setEditingSessionId] = useState<string | null>(null);
  const [editTitleText, setEditTitleText] = useState('');
  const [sessionToDelete, setSessionToDelete] = useState<string | null>(null);

  // Layout Mobile Toggles
  const [historyOpen, setHistoryOpen] = useState(false);

  // Chat Conversation States
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [openLogIdx, setOpenLogIdx] = useState<number | null>(null);
  
  const messageListRef = useRef<HTMLDivElement>(null);

  const promptSuggestions = [
    { text: "Bridge my skill gaps", icon: Sparkles },
    { text: "Mock interview practice", icon: Compass },
    { text: "Rate my resume ATS", icon: Cpu },
    { text: "Build my learning roadmap", icon: Bot },
  ];

  // Load chat session list on mount
  useEffect(() => {
    fetchSessions();
  }, []);

  // Fetch session messages when activeSessionId changes
  useEffect(() => {
    if (activeSessionId) {
      loadActiveSessionMessages(activeSessionId);
    } else {
      resetToDefaultGreeting();
    }
    setOpenLogIdx(null);
  }, [activeSessionId]);

  // Keep scroll focused at the bottom
  useEffect(() => {
    scrollToBottom();
  }, [messages, loading]);

  const fetchSessions = async (selectSessionId?: string) => {
    try {
      setSessionsLoading(true);
      const res = await API.get('/api/chat/sessions');
      setSessions(res.data);
      
      // Auto-select session if list is loaded and no active session is set
      if (res.data.length > 0) {
        if (selectSessionId) {
          setActiveSessionId(selectSessionId);
        } else if (!activeSessionId) {
          setActiveSessionId(res.data[0].id);
        }
      }
    } catch (err) {
      console.error("Failed to load chat history sessions:", err);
    } finally {
      setSessionsLoading(false);
    }
  };

  const loadActiveSessionMessages = async (sid: string) => {
    setLoading(true);
    try {
      const res = await API.get(`/api/chat/sessions/${sid}/messages`);
      if (res.data.length > 0) {
        setMessages(res.data);
      } else {
        resetToDefaultGreeting();
      }
    } catch (err) {
      console.error("Failed to load session messages:", err);
    } finally {
      setLoading(false);
    }
  };

  const resetToDefaultGreeting = () => {
    setMessages([
      {
        sender: 'coach',
        text: "Hello! I'm your AI Career Coach, coordinating a network of 7 specialized agents to help you discover career paths, optimize your resume, bridge skill gaps, and practice interviews. What's the biggest challenge you're facing in your job search right now?",
        suggestedQuestions: [
          "What are the top skills for my target role?",
          "How can I improve my resume?",
          "Help me prepare for an interview",
          "Show me my skill gaps"
        ]
      }
    ]);
  };

  const scrollToBottom = () => {
    if (messageListRef.current) {
      const container = messageListRef.current;
      setTimeout(() => {
        container.scrollTo({
          top: container.scrollHeight,
          behavior: 'smooth'
        });
      }, 50);
    }
  };

  const handleSendMessage = async (textToSend: string) => {
    if (!textToSend.trim() || loading) return;

    const userMsg: Message = { sender: 'user', text: textToSend };
    setMessages((prev) => [...prev, userMsg]);
    setInput('');
    setLoading(true);

    try {
      const formData = new FormData();
      formData.append('message', textToSend);
      if (activeSessionId) {
        formData.append('session_id', activeSessionId);
      }

      const res = await API.post('/api/chat/message', formData);
      const resData = res.data;

      const coachMsg: Message = {
        sender: 'coach',
        text: resData.response,
        suggestedQuestions: resData.suggested_questions,
        agentLogs: resData.agentLogs || []
      };

      setMessages((prev) => [...prev, coachMsg]);
      setOpenLogIdx(messages.length + 1);

      // Auto-assign active session ID if this was a new conversation
      if (!activeSessionId) {
        await fetchSessions(resData.session_id);
      } else {
        await fetchSessions(activeSessionId);
      }
    } catch (err) {
      console.error(err);
      setMessages((prev) => [
        ...prev,
        {
          sender: 'coach',
          text: "I ran into a connection issue while coordinating our agents. Please make sure the backend is active and try again."
        }
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleRenameSession = async (sid: string, newTitle: string) => {
    if (!newTitle.trim()) return;
    try {
      const formData = new FormData();
      formData.append('title', newTitle);
      await API.put(`/api/chat/sessions/${sid}`, formData);
      setEditingSessionId(null);
      fetchSessions(activeSessionId || undefined);
    } catch (err) {
      console.error("Failed to rename session:", err);
    }
  };

  const handleDeleteSession = async (sid: string) => {
    try {
      await API.delete(`/api/chat/sessions/${sid}`);
      if (activeSessionId === sid) {
        setActiveSessionId(null);
      }
      fetchSessions();
    } catch (err) {
      console.error("Failed to delete session:", err);
    }
  };

  const handleStartNewChat = () => {
    setActiveSessionId(null);
    resetToDefaultGreeting();
    setHistoryOpen(false);
  };

  // Group chat history list by date for display
  const getGroupedSessions = () => {
    const groups: { [key: string]: ChatSession[] } = {
      'Today': [],
      'Yesterday': [],
      'Last 7 Days': [],
      'Older': []
    };

    const now = new Date();
    const today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    const yesterday = new Date(today.getTime() - 24 * 60 * 60 * 1000);
    const sevenDaysAgo = new Date(today.getTime() - 7 * 24 * 60 * 60 * 1000);

    const filtered = sessions.filter(s => 
      s.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
      (s.last_message_preview && s.last_message_preview.toLowerCase().includes(searchQuery.toLowerCase()))
    );

    filtered.forEach(s => {
      const sDate = new Date(s.updated_at);
      if (sDate >= today) {
        groups['Today'].push(s);
      } else if (sDate >= yesterday) {
        groups['Yesterday'].push(s);
      } else if (sDate >= sevenDaysAgo) {
        groups['Last 7 Days'].push(s);
      } else {
        groups['Older'].push(s);
      }
    });

    return groups;
  };

  const groupedSessions = getGroupedSessions();
  const activeSession = sessions.find(s => s.id === activeSessionId);

  return (
    <div className="flex-1 min-h-0 flex w-full overflow-hidden bg-zinc-950/20 relative">
      
      {/* ── Chat List Panel (Sidebar) ────────────────────────────────────── */}
      {/* Mobile Backdrop overlay */}
      {historyOpen && (
        <div 
          className="fixed inset-0 bg-black/60 backdrop-blur-sm z-30 lg:hidden"
          onClick={() => setHistoryOpen(false)}
        />
      )}

      <aside className={`
        fixed inset-y-0 left-0 w-72 bg-zinc-950/95 border-r border-white/5 z-40 flex flex-col p-4
        transform transition-transform duration-300 lg:translate-x-0 lg:static lg:h-full lg:bg-zinc-950/20
        ${historyOpen ? 'translate-x-0' : '-translate-x-full lg:translate-x-0'}
      `}>
        {/* Mobile Header in Drawer */}
        <div className="flex lg:hidden items-center justify-between pb-3 border-b border-white/5 mb-4">
          <span className="font-bold text-sm text-zinc-200">Conversation History</span>
          <button onClick={() => setHistoryOpen(false)} className="text-zinc-400 hover:text-white">
            <X size={18} />
          </button>
        </div>

        {/* New Chat Button */}
        <button
          onClick={handleStartNewChat}
          className="w-full flex items-center justify-center gap-2 py-2.5 rounded-xl bg-brand-600/20 hover:bg-brand-600/35 border border-brand-500/25 text-brand-300 hover:text-brand-200 text-xs font-semibold transition-all duration-200 shadow-md mb-4 flex-shrink-0"
        >
          <Plus size={14} />
          New Chat
        </button>

        {/* Search Bar */}
        <div className="relative mb-4 flex-shrink-0">
          <Search size={14} className="absolute left-3.5 top-3 text-zinc-500" />
          <input 
            type="text"
            placeholder="Search conversations..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full bg-zinc-950/40 border border-white/5 rounded-xl pl-9 pr-4 py-2.5 text-xs placeholder-zinc-600 focus:outline-none focus:border-brand-500/50 transition-colors"
          />
        </div>

        {/* Grouped Conversations Scrollable Area */}
        <div className="flex-1 overflow-y-auto pr-1 space-y-4">
          {sessionsLoading && sessions.length === 0 ? (
            <div className="py-8 text-center text-zinc-600 text-xs font-mono uppercase tracking-wider">
              Loading chat sessions...
            </div>
          ) : Object.keys(groupedSessions).every(k => groupedSessions[k].length === 0) ? (
            <div className="py-8 text-center text-zinc-600 text-xs">
              No conversations found.
            </div>
          ) : (
            Object.keys(groupedSessions).map(groupKey => {
              const list = groupedSessions[groupKey];
              if (list.length === 0) return null;

              return (
                <div key={groupKey} className="space-y-1.5">
                  <p className="text-[10px] font-bold text-zinc-500 uppercase tracking-wider px-2 mb-1.5">{groupKey}</p>
                  <div className="space-y-1">
                    {list.map(s => {
                      const isActive = s.id === activeSessionId;
                      const isEditing = editingSessionId === s.id;

                      return (
                        <div
                          key={s.id}
                          onClick={() => {
                            if (!isEditing) {
                              setActiveSessionId(s.id);
                              setHistoryOpen(false);
                            }
                          }}
                          className={`
                            w-full text-left px-3 py-2.5 rounded-xl flex items-center justify-between transition-all duration-200
                            group/item border border-transparent select-none cursor-pointer
                            ${isActive 
                              ? 'bg-brand-500/10 border-brand-500/20 text-brand-300' 
                              : 'hover:bg-white/5 text-zinc-300 hover:text-zinc-100'}
                          `}
                        >
                          {isEditing ? (
                            <div 
                              className="flex items-center gap-1.5 w-full pr-1"
                              onClick={(e) => e.stopPropagation()}
                            >
                              <input 
                                type="text"
                                value={editTitleText}
                                onChange={(e) => setEditTitleText(e.target.value)}
                                onKeyDown={(e) => {
                                  if (e.key === 'Enter') handleRenameSession(s.id, editTitleText);
                                  if (e.key === 'Escape') setEditingSessionId(null);
                                }}
                                className="bg-zinc-950/80 border border-brand-500/30 rounded px-1.5 py-0.5 text-xs text-zinc-200 focus:outline-none w-full"
                                autoFocus
                              />
                              <button 
                                onClick={() => handleRenameSession(s.id, editTitleText)}
                                className="text-emerald-400 hover:text-emerald-300 flex-shrink-0"
                              >
                                <Check size={13} />
                              </button>
                              <button 
                                onClick={() => setEditingSessionId(null)}
                                className="text-zinc-500 hover:text-zinc-300 flex-shrink-0"
                              >
                                <X size={13} />
                              </button>
                            </div>
                          ) : (
                            <>
                              <div className="overflow-hidden pr-2 flex-1">
                                <p className="text-xs font-semibold truncate leading-snug">{s.title}</p>
                                <p className="text-[10px] text-zinc-500 truncate mt-0.5 leading-snug">
                                  {s.last_message_preview || "No messages yet"}
                                </p>
                              </div>
                              <div className="opacity-0 group-hover/item:opacity-100 flex items-center gap-2 flex-shrink-0 transition-opacity">
                                <button
                                  onClick={(e) => {
                                    e.stopPropagation();
                                    setEditingSessionId(s.id);
                                    setEditTitleText(s.title);
                                  }}
                                  className="text-zinc-500 hover:text-brand-400 transition-colors"
                                  title="Rename"
                                >
                                  <Edit3 size={12} />
                                </button>
                                <button
                                  onClick={(e) => {
                                    e.stopPropagation();
                                    setSessionToDelete(s.id);
                                  }}
                                  className="text-zinc-500 hover:text-rose-400 transition-colors"
                                  title="Delete"
                                >
                                  <Trash2 size={12} />
                                </button>
                              </div>
                            </>
                          )}
                        </div>
                      );
                    })}
                  </div>
                </div>
              );
            })
          )}
        </div>
      </aside>

      {/* ── Main Chat Workspace ─────────────────────────────────────────── */}
      <div className="flex-1 min-h-0 flex flex-col glass-panel border-0 lg:border-l lg:border-white/5 overflow-hidden">

        {/* Workspace Header */}
        <div className="flex-shrink-0 h-14 border-b border-white/5 px-4 sm:px-6 flex items-center justify-between bg-zinc-950/40">
          <div className="flex items-center gap-2.5 min-w-0">
            {/* History Drawer Toggle (Mobile Only) */}
            <button 
              onClick={() => setHistoryOpen(true)}
              className="lg:hidden p-2 bg-white/5 rounded-lg border border-white/10 text-zinc-300 hover:text-white mr-1.5 flex items-center justify-center flex-shrink-0"
            >
              <MessageSquare size={16} />
            </button>

            <div className="w-8 h-8 rounded-full bg-gradient-to-tr from-brand-600 to-indigo-500 flex items-center justify-center shadow-lg shadow-brand-500/20 flex-shrink-0">
              <Bot size={15} className="text-white" />
            </div>
            <div className="min-w-0">
              <p className="font-bold text-zinc-100 text-sm leading-none truncate">
                {activeSession ? activeSession.title : "AI Career Coach"}
              </p>
              
              {activeSession && activeSession.agents_used && activeSession.agents_used.length > 0 ? (
                <p className="text-[10px] text-zinc-500 mt-1 flex items-center gap-1.5 truncate">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse inline-block flex-shrink-0" />
                  Agents: {activeSession.agents_used.map(a => a.replace('Agent', '')).join(', ')}
                </p>
              ) : (
                <p className="text-[10px] text-zinc-500 mt-1 flex items-center gap-1.5">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse inline-block flex-shrink-0" />
                  Orchestrating 7 specialized agents
                </p>
              )}
            </div>
          </div>

          <div className="hidden sm:flex items-center gap-1.5 flex-shrink-0">
            {['Resume', 'SkillGap', 'Roadmap', 'Interview', 'Jobs'].map((agent) => (
              <span key={agent} className="px-2 py-0.5 rounded-full bg-brand-500/10 border border-brand-500/15 text-brand-400 text-[9px] font-bold uppercase tracking-wider">
                {agent}
              </span>
            ))}
          </div>
        </div>

        {/* Message Area */}
        <div 
          ref={messageListRef}
          className="flex-1 overflow-y-auto px-4 sm:px-8 lg:px-12 py-6 space-y-6"
        >
          <div className="max-w-4xl mx-auto space-y-6">
            {messages.map((msg, idx) => {
              const isCoach = msg.sender === 'coach';
              return (
                <div
                  key={idx}
                  className={`flex gap-3 ${isCoach ? 'items-start' : 'items-start flex-row-reverse'}`}
                >
                  {/* Avatar */}
                  {isCoach ? (
                    <div className="flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center border bg-brand-500/10 border-brand-500/20 text-brand-400">
                      <Bot size={14} />
                    </div>
                  ) : (
                    <div className="flex-shrink-0 w-8 h-8 rounded-full overflow-hidden flex items-center justify-center">
                      {user?.avatar && user.avatar.includes('/static/avatars/') ? (
                        <img 
                          src={user.avatar} 
                          alt="User Avatar" 
                          className="w-full h-full object-cover border border-white/10"
                        />
                      ) : (
                        <div className="w-full h-full bg-gradient-to-tr from-brand-600 to-indigo-600 flex items-center justify-center font-bold text-white text-[10px] border border-white/10 select-none">
                          {getInitials(user?.full_name || '')}
                        </div>
                      )}
                    </div>
                  )}

                  {/* Bubble + extras */}
                  <div className={`space-y-2 max-w-[75%] ${isCoach ? '' : 'items-end flex flex-col'}`}>
                    <div className={`
                      px-4 py-3 rounded-2xl text-sm leading-relaxed whitespace-pre-wrap
                      ${isCoach
                        ? 'bg-zinc-900/60 border border-white/8 text-zinc-200 rounded-tl-sm'
                        : 'bg-gradient-to-br from-brand-600 to-indigo-600 text-white shadow-lg shadow-brand-500/15 rounded-tr-sm'}
                    `}>
                      {msg.text}
                    </div>

                    {/* Agent reasoning trace */}
                    {isCoach && msg.agentLogs && msg.agentLogs.length > 0 && (
                      <div className="w-full border border-white/5 rounded-xl overflow-hidden bg-zinc-950/50">
                        <button
                          onClick={() => setOpenLogIdx(openLogIdx === idx ? null : idx)}
                          className="w-full px-3 py-2 flex items-center justify-between text-[10px] font-mono text-zinc-500 hover:text-zinc-300 transition-colors"
                        >
                          <span className="flex items-center gap-1.5">
                            <Cpu size={11} className="text-brand-400 animate-pulse" />
                            Agent reasoning trace ({msg.agentLogs.length} steps)
                          </span>
                          {openLogIdx === idx ? <ChevronUp size={11} /> : <ChevronDown size={11} />}
                        </button>
                        {openLogIdx === idx && (
                          <div className="px-3 pb-3 pt-1 border-t border-white/5 space-y-1.5 text-[10px] font-mono max-h-36 overflow-y-auto">
                            {msg.agentLogs.map((log: any, lIdx: number) => (
                              <div key={lIdx} className="text-zinc-600">
                                <span className="text-brand-400">[{(log.sender_agent || '').replace('Agent', '')} → {(log.receiver_agent || '').replace('Agent', '')}]</span>{' '}
                                <span className="text-zinc-400">{log.action}</span>
                              </div>
                            ))}
                          </div>
                        )}
                      </div>
                    )}

                    {/* Suggested follow-ups */}
                    {isCoach && msg.suggestedQuestions && msg.suggestedQuestions.length > 0 && (
                      <div className="flex flex-wrap gap-1.5 pt-1">
                        {msg.suggestedQuestions.map((q, qIdx) => (
                          <button
                            key={qIdx}
                            onClick={() => handleSendMessage(q)}
                            className="px-3 py-1.5 rounded-lg bg-white/5 border border-white/8 hover:border-brand-500/30 hover:bg-brand-500/5 text-[11px] text-zinc-400 hover:text-zinc-200 transition-all duration-200"
                          >
                            {q}
                          </button>
                        ))}
                      </div>
                    )}
                  </div>
                </div>
              );
            })}

            {/* Typing indicator */}
            {loading && (
              <div className="flex gap-3 items-start">
                <div className="flex-shrink-0 w-8 h-8 rounded-full bg-brand-500/10 border border-brand-500/20 text-brand-400 flex items-center justify-center animate-pulse">
                  <Bot size={14} />
                </div>
                <div className="px-4 py-3 bg-zinc-900/60 border border-white/8 rounded-2xl rounded-tl-sm flex items-center gap-2.5">
                  <div className="flex gap-1">
                    <span className="w-1.5 h-1.5 rounded-full bg-brand-400 animate-bounce" style={{ animationDelay: '0ms' }} />
                    <span className="w-1.5 h-1.5 rounded-full bg-brand-400 animate-bounce" style={{ animationDelay: '150ms' }} />
                    <span className="w-1.5 h-1.5 rounded-full bg-brand-400 animate-bounce" style={{ animationDelay: '300ms' }} />
                  </div>
                  <span className="text-xs text-zinc-500">Orchestrating agents…</span>
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Quick prompt chips */}
        {!loading && messages.length === 1 && (
          <div className="flex-shrink-0 px-4 sm:px-8 lg:px-12 py-3 border-t border-white/5 bg-zinc-950/30">
            <div className="max-w-4xl mx-auto flex flex-wrap gap-2">
              <span className="text-[10px] text-zinc-600 self-center uppercase tracking-wider font-semibold mr-1">Try:</span>
              {promptSuggestions.map((item, i) => {
                const Icon = item.icon;
                return (
                  <button
                    key={i}
                    onClick={() => handleSendMessage(item.text)}
                    className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-zinc-900/50 border border-white/8 hover:border-brand-500/25 hover:bg-brand-500/5 text-[11px] text-zinc-400 hover:text-zinc-200 transition-all duration-200"
                  >
                    <Icon size={11} className="text-brand-400" />
                    {item.text}
                  </button>
                );
              })}
            </div>
          </div>
        )}

        {/* Input Panel */}
        <div className="flex-shrink-0 border-t border-white/5 bg-zinc-950/50 px-4 sm:px-8 lg:px-12 py-4">
          <form
            onSubmit={(e) => { e.preventDefault(); handleSendMessage(input); }}
            className="max-w-4xl mx-auto flex gap-3"
          >
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              disabled={loading}
              className="flex-1 bg-zinc-900/60 border border-white/10 rounded-xl px-4 py-3 text-sm text-zinc-200 focus:outline-none focus:border-brand-500/60 focus:ring-1 focus:ring-brand-500/20 transition-all placeholder-zinc-600 disabled:opacity-50"
              placeholder="Ask anything about your career progression, resume edits, or interview prep…"
            />
            <button
              type="submit"
              disabled={loading || !input.trim()}
              className="px-5 py-3 rounded-xl bg-brand-600 hover:bg-brand-500 disabled:bg-brand-900 disabled:text-zinc-600 text-white font-semibold text-sm transition-all flex items-center gap-2 shadow-lg shadow-brand-500/20"
            >
              <Send size={15} />
              <span className="hidden sm:inline">Send</span>
            </button>
          </form>
          <p className="max-w-4xl mx-auto text-[10px] text-zinc-700 mt-2">
            Powered by CareerPilot AI multi-agent orchestration · Responses are AI-generated
          </p>
        </div>
      </div>

      {/* ── Confirmation Modal: Delete Chat Session ────────────────────── */}
      {sessionToDelete && (
        <div className="fixed inset-0 z-[100] flex items-center justify-center p-4">
          <div 
            className="absolute inset-0 bg-black/70 backdrop-blur-sm" 
            onClick={() => setSessionToDelete(null)} 
          />
          <div className="relative w-full max-w-sm bg-zinc-950 border border-white/10 rounded-2xl p-6 shadow-2xl shadow-black/80 z-10 text-center space-y-4 card-glow">
            <div className="w-12 h-12 rounded-full bg-rose-500/10 border border-rose-500/20 text-rose-400 flex items-center justify-center mx-auto">
              <Trash2 size={20} />
            </div>
            <div>
              <h3 className="font-bold text-white text-base">Delete Chat?</h3>
              <p className="text-zinc-500 text-xs mt-1 leading-relaxed">
                This action cannot be undone. All conversation history and logs for this session will be permanently deleted.
              </p>
            </div>
            <div className="flex gap-3 pt-2">
              <button 
                onClick={() => setSessionToDelete(null)}
                className="flex-1 py-2.5 rounded-xl bg-white/5 border border-white/8 text-zinc-400 hover:text-white text-xs font-semibold transition-all hover:bg-white/10 duration-200"
              >
                Cancel
              </button>
              <button 
                onClick={() => {
                  if (sessionToDelete) handleDeleteSession(sessionToDelete);
                  setSessionToDelete(null);
                }}
                className="flex-1 py-2.5 rounded-xl bg-rose-600 hover:bg-rose-500 text-white text-xs font-semibold transition-all shadow-lg shadow-rose-500/20 duration-200"
              >
                Delete
              </button>
            </div>
          </div>
        </div>
      )}

    </div>
  );
}
