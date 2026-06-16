import React, { useState, useEffect, useRef } from 'react';
import {
  LayoutDashboard,
  UserCircle,
  FileText,
  TrendingUp,
  Map,
  Terminal,
  LogOut,
  Menu,
  X,
  Compass,
  Award,
  History,
  ChevronLeft,
  ChevronRight,
} from 'lucide-react';

interface LayoutProps {
  children: React.ReactNode;
  activeTab: string;
  setActiveTab: (tab: string) => void;
  user: any;
  onLogout: () => void;
}

const getInitials = (name: string) => {
  if (!name) return 'U';
  const parts = name.trim().split(/\s+/);
  if (parts.length === 1) return parts[0].substring(0, 2).toUpperCase();
  return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase();
};

const STORAGE_KEY = 'careerpilot_sidebar_collapsed';

const menuItems = [
  { id: 'dashboard',  name: 'Dashboard',           icon: LayoutDashboard },
  { id: 'history',   name: 'Career History',        icon: History         },
  { id: 'profile',   name: 'Profile Setup',         icon: UserCircle      },
  { id: 'resume',    name: 'Resume Analyzer',       icon: FileText        },
  { id: 'skill-gap', name: 'Skill Gap Analysis',    icon: TrendingUp      },
  { id: 'roadmap',   name: 'Learning Roadmap',      icon: Map             },
  { id: 'interview', name: 'Mock Interviews',       icon: Award           },
  { id: 'chat',      name: 'AI Career Coach',       icon: Compass         },
  { id: 'logs',      name: 'Agent Network Logs',    icon: Terminal        },
];

// ── Tooltip wrapper shown in collapsed desktop mode ───────────────────────────
function Tooltip({ label, children }: { label: string; children: React.ReactNode }) {
  const [visible, setVisible] = useState(false);
  const timerRef = useRef<ReturnType<typeof setTimeout> | null>(null);

  const show = () => {
    timerRef.current = setTimeout(() => setVisible(true), 120);
  };
  const hide = () => {
    if (timerRef.current) clearTimeout(timerRef.current);
    setVisible(false);
  };

  return (
    <span className="relative flex items-center" onMouseEnter={show} onMouseLeave={hide}>
      {children}
      {visible && (
        <span
          className="
            pointer-events-none absolute left-full ml-3 z-[999]
            px-2.5 py-1.5 rounded-lg
            bg-zinc-800 border border-white/10
            text-xs font-semibold text-zinc-100
            whitespace-nowrap
            shadow-xl
            animate-fade-in
          "
        >
          {label}
          {/* arrow */}
          <span className="absolute right-full top-1/2 -translate-y-1/2 border-4 border-transparent border-r-zinc-800" />
        </span>
      )}
    </span>
  );
}

export default function Layout({ children, activeTab, setActiveTab, user, onLogout }: LayoutProps) {
  // ── Desktop collapsed state – persisted in localStorage ──────────────────
  const [collapsed, setCollapsed] = useState<boolean>(() => {
    try {
      return localStorage.getItem(STORAGE_KEY) === 'true';
    } catch {
      return false;
    }
  });

  // ── Mobile drawer open state ───────────────────────────────────────────────
  const [mobileOpen, setMobileOpen] = useState(false);

  // Persist desktop preference
  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY, String(collapsed));
    } catch { /* ignore */ }
  }, [collapsed]);

  // Lock body/html scroll while authenticated
  useEffect(() => {
    document.documentElement.classList.add('auth-active');
    document.body.classList.add('auth-active');
    const rootEl = document.getElementById('root');
    if (rootEl) rootEl.classList.add('auth-active');
    return () => {
      document.documentElement.classList.remove('auth-active');
      document.body.classList.remove('auth-active');
      if (rootEl) rootEl.classList.remove('auth-active');
    };
  }, []);

  // Reset scroll on tab change
  useEffect(() => {
    window.scrollTo(0, 0);
    const mainEl = document.querySelector('main');
    if (mainEl) mainEl.scrollTop = 0;
  }, [activeTab]);

  // Close mobile drawer on larger breakpoint resize
  useEffect(() => {
    const mq = window.matchMedia('(min-width: 1024px)');
    const handler = (e: MediaQueryListEvent) => { if (e.matches) setMobileOpen(false); };
    mq.addEventListener('change', handler);
    return () => mq.removeEventListener('change', handler);
  }, []);

  const handleNavClick = (id: string) => {
    setActiveTab(id);
    setMobileOpen(false); // always close mobile drawer on nav
  };

  // ── Sidebar inner content (shared between desktop + mobile) ───────────────
  const SidebarContent = ({ isCollapsed }: { isCollapsed: boolean }) => (
    <div className="flex flex-col h-full">

      {/* ── Brand Header ── */}
      <div
        className={`
          h-16 flex items-center border-b border-white/5 flex-shrink-0
          transition-all duration-300
          ${isCollapsed ? 'justify-center px-0' : 'justify-between px-5'}
        `}
      >
        {/* Logo always visible */}
        <div className={`flex items-center gap-2.5 min-w-0 ${isCollapsed ? 'justify-center' : ''}`}>
          <img
            src="/favicon.svg"
            alt="CareerPilot AI"
            className="w-7 h-7 object-contain flex-shrink-0"
          />
          {/* Text label – hidden when collapsed */}
          <span
            className={`
              font-extrabold text-base tracking-wider bg-clip-text text-transparent
              bg-gradient-to-r from-white via-zinc-200 to-zinc-400
              overflow-hidden whitespace-nowrap
              transition-all duration-300
              ${isCollapsed ? 'w-0 opacity-0' : 'w-auto opacity-100'}
            `}
          >
            CareerPilot AI
          </span>
        </div>

        {/* Mobile close button */}
        {!isCollapsed && (
          <button
            className="lg:hidden text-zinc-400 hover:text-white flex-shrink-0"
            onClick={() => setMobileOpen(false)}
            aria-label="Close sidebar"
          >
            <X size={20} />
          </button>
        )}
      </div>

      {/* ── Navigation Links ── */}
      <nav className={`flex-1 py-3 space-y-0.5 overflow-y-auto overflow-x-hidden ${isCollapsed ? 'px-2' : 'px-3'}`}>
        {menuItems.map((item) => {
          const Icon = item.icon;
          const isActive = activeTab === item.id;

          const btn = (
            <button
              key={item.id}
              onClick={() => handleNavClick(item.id)}
              aria-label={item.name}
              className={`
                group w-full flex items-center rounded-xl text-sm font-medium
                transition-all duration-200 relative
                ${isCollapsed ? 'justify-center p-3' : 'gap-3 px-3 py-2.5'}
                ${isActive
                  ? 'bg-brand-500/15 text-brand-300 border border-brand-500/25 shadow-lg shadow-brand-500/5'
                  : 'text-zinc-400 hover:bg-white/5 hover:text-zinc-200 border border-transparent'}
              `}
            >
              <Icon
                size={18}
                className={`flex-shrink-0 transition-colors duration-200 ${isActive ? 'text-brand-400' : 'text-zinc-400 group-hover:text-zinc-200'}`}
              />
              {!isCollapsed && (
                <span className="truncate transition-all duration-200">{item.name}</span>
              )}
              {/* Active indicator dot for collapsed */}
              {isCollapsed && isActive && (
                <span className="absolute right-1 top-1 w-1.5 h-1.5 rounded-full bg-brand-400" />
              )}
            </button>
          );

          // Wrap with tooltip only in collapsed desktop mode
          return isCollapsed ? (
            <Tooltip key={item.id} label={item.name}>
              {btn}
            </Tooltip>
          ) : (
            <React.Fragment key={item.id}>{btn}</React.Fragment>
          );
        })}
      </nav>

      {/* ── User Profile Footer ── */}
      <div
        className={`
          border-t border-white/5 bg-zinc-950/40 flex-shrink-0
          transition-all duration-300
          ${isCollapsed ? 'p-2' : 'p-4 space-y-3'}
        `}
      >
        {isCollapsed ? (
          /* Collapsed: just avatar + logout icon stacked */
          <div className="flex flex-col items-center gap-2">
            {user?.avatar && user.avatar.includes('/static/avatars/') ? (
              <img src={user.avatar} alt="Avatar" className="w-9 h-9 rounded-full border border-white/10 object-cover" />
            ) : (
              <div className="w-9 h-9 rounded-full bg-gradient-to-tr from-brand-600 to-indigo-600 flex items-center justify-center font-bold text-white text-xs border border-white/10 select-none flex-shrink-0">
                {getInitials(user?.full_name || '')}
              </div>
            )}
            <Tooltip label="Logout">
              <button
                onClick={onLogout}
                className="p-2 rounded-lg text-rose-400/70 hover:bg-rose-500/10 hover:text-rose-300 transition-all duration-200"
                aria-label="Logout"
              >
                <LogOut size={15} />
              </button>
            </Tooltip>
          </div>
        ) : (
          /* Expanded: full user card */
          <>
            <div className="flex items-center gap-3">
              {user?.avatar && user.avatar.includes('/static/avatars/') ? (
                <img src={user.avatar} alt="Avatar" className="w-10 h-10 rounded-full border border-white/10 object-cover" />
              ) : (
                <div className="w-10 h-10 rounded-full bg-gradient-to-tr from-brand-600 to-indigo-600 flex items-center justify-center font-bold text-white text-xs border border-white/10 select-none flex-shrink-0">
                  {getInitials(user?.full_name || '')}
                </div>
              )}
              <div className="overflow-hidden">
                <p className="text-sm font-semibold text-zinc-200 truncate">{user?.full_name || 'Guest User'}</p>
                <p className="text-xs text-zinc-500 truncate">{user?.target_role || 'No target role set'}</p>
              </div>
            </div>
            <button
              onClick={onLogout}
              className="w-full flex items-center gap-2 px-3 py-2 rounded-lg text-xs font-semibold text-rose-400/80 hover:bg-rose-500/10 hover:text-rose-300 border border-transparent hover:border-rose-500/20 transition-all duration-200"
            >
              <LogOut size={14} />
              Logout Account
            </button>
          </>
        )}
      </div>
    </div>
  );

  const isChat = activeTab === 'chat';

  return (
    <div className="h-full w-full bg-dark-950 text-zinc-100 flex relative overflow-hidden grid-bg">
      {/* Decorative Blur Spheres */}
      <div className="glow-spot w-[400px] h-[400px] bg-brand-500/10 -top-40 -left-40" />
      <div className="glow-spot w-[500px] h-[500px] bg-indigo-500/5 -bottom-60 -right-60" />

      {/* ════════════════════════════════════════════
          MOBILE: backdrop overlay
      ════════════════════════════════════════════ */}
      {mobileOpen && (
        <div
          className="fixed inset-0 bg-black/60 backdrop-blur-sm z-40 lg:hidden"
          onClick={() => setMobileOpen(false)}
          aria-hidden="true"
        />
      )}

      {/* ════════════════════════════════════════════
          MOBILE: slide-in drawer (fixed, full-height)
      ════════════════════════════════════════════ */}
      <aside
        className={`
          fixed inset-y-0 left-0 w-64
          glass-panel border-r border-white/5
          z-50 flex flex-col
          transform transition-transform duration-300 ease-in-out
          lg:hidden
          ${mobileOpen ? 'translate-x-0' : '-translate-x-full'}
        `}
        aria-label="Mobile navigation"
      >
        <SidebarContent isCollapsed={false} />
      </aside>

      {/* ════════════════════════════════════════════
          DESKTOP: static collapsible sidebar
      ════════════════════════════════════════════ */}
      <aside
        className={`
          hidden lg:flex flex-col flex-shrink-0
          glass-panel border-r border-white/5
          h-full relative
          transition-all duration-300 ease-in-out
          ${collapsed ? 'w-[68px]' : 'w-64'}
        `}
        aria-label="Desktop navigation"
      >
        <SidebarContent isCollapsed={collapsed} />

        {/* ── Collapse / Expand toggle button ── */}
        <button
          onClick={() => setCollapsed(c => !c)}
          aria-label={collapsed ? 'Expand sidebar' : 'Collapse sidebar'}
          className={`
            absolute -right-3.5 top-[4.5rem]
            w-7 h-7 rounded-full
            bg-zinc-800 border border-white/10
            flex items-center justify-center
            text-zinc-400 hover:text-white hover:bg-zinc-700
            shadow-lg shadow-black/30
            transition-all duration-200
            z-10
          `}
        >
          {collapsed ? <ChevronRight size={14} /> : <ChevronLeft size={14} />}
        </button>
      </aside>

      {/* ════════════════════════════════════════════
          MAIN CONTENT PANEL
      ════════════════════════════════════════════ */}
      <div className="flex-1 flex flex-col h-full min-w-0 overflow-hidden">

        {/* Mobile top header bar */}
        <header className="h-16 lg:hidden flex items-center justify-between px-5 border-b border-white/5 glass-panel flex-shrink-0">
          <div className="flex items-center gap-2.5">
            <img src="/favicon.svg" alt="CareerPilot AI" className="w-7 h-7 object-contain" />
            <span className="font-extrabold text-base tracking-wider">CareerPilot AI</span>
          </div>
          <button
            className="p-2 bg-white/5 rounded-lg border border-white/10 text-zinc-300 hover:text-white"
            onClick={() => setMobileOpen(true)}
            aria-label="Open navigation menu"
          >
            <Menu size={20} />
          </button>
        </header>

        {/* Dynamic page container */}
        <main
          className={`
            flex-1 min-h-0
            ${isChat
              ? 'overflow-hidden flex flex-col'
              : 'overflow-y-auto p-6 lg:p-8'}
          `}
        >
          <div
            className={
              isChat
                ? 'flex-1 min-h-0 flex flex-col w-full'
                : 'max-w-6xl mx-auto w-full'
            }
          >
            {children}
          </div>
        </main>
      </div>
    </div>
  );
}
