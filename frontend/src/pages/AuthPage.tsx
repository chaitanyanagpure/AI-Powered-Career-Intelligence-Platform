import React, { useState, useEffect } from 'react';
import { useGoogleLogin, GoogleOAuthProvider } from '@react-oauth/google';
import {
  Mail, Lock, User as UserIcon, RefreshCw, Eye, EyeOff,
  Sparkles, Brain, FileText, TrendingUp, Map, Award, Compass,
  CheckCircle, ArrowRight, Zap, Shield, ChevronRight, AlertCircle
} from 'lucide-react';

/* ─────────────────────────────────────────────
   TYPES
───────────────────────────────────────────── */
interface AuthPageProps {
  authView: 'login' | 'register';
  authError: string;
  authLoading: boolean;
  googleLoading: boolean;
  onLogin: (e: React.FormEvent, email: string, password: string, rememberMe: boolean) => void;
  onRegister: (e: React.FormEvent, email: string, password: string, fullName: string) => void;
  onGoogleAuth: (accessToken: string) => void;
  onSwitchView: (view: 'login' | 'register') => void;
}

/* ─────────────────────────────────────────────
   GOOGLE CLIENT ID — from env
───────────────────────────────────────────── */
const GOOGLE_CLIENT_ID = import.meta.env.VITE_GOOGLE_CLIENT_ID as string | undefined;

/* ─────────────────────────────────────────────
   LEFT PANEL — Feature showcase
───────────────────────────────────────────── */
const features = [
  { icon: Brain,      label: 'AI Career Advisor',      desc: 'Personalized career path mapping'   },
  { icon: FileText,   label: 'Resume Intelligence',     desc: 'ATS scoring & deep analysis'        },
  { icon: TrendingUp, label: 'Skill Gap Analysis',      desc: 'Identify and bridge skill gaps'     },
  { icon: Map,        label: 'Learning Roadmaps',       desc: '90-day personalized study plans'    },
  { icon: Award,      label: 'Mock Interviews',         desc: 'Role-specific practice sessions'    },
  { icon: Compass,    label: 'AI Career Coach',         desc: 'Multi-agent coaching system'        },
];

const agents = ['CareerAdvisorAgent', 'ResumeAnalyzer', 'SkillGapAgent', 'CoachAgent'];

function LeftPanel() {
  const [agentIdx, setAgentIdx] = useState(0);
  const [visibleFeatures, setVisibleFeatures] = useState<number[]>([]);

  useEffect(() => {
    features.forEach((_, i) => {
      setTimeout(() => setVisibleFeatures(prev => [...prev, i]), i * 90 + 200);
    });
  }, []);

  useEffect(() => {
    const t = setInterval(() => setAgentIdx(i => (i + 1) % agents.length), 1800);
    return () => clearInterval(t);
  }, []);

  return (
    <div className="hidden lg:flex flex-col justify-between h-full p-10 relative overflow-hidden">
      <div className="absolute inset-0 pointer-events-none">
        <div className="absolute -top-32 -left-32 w-80 h-80 rounded-full bg-brand-500/20 blur-[100px]" />
        <div className="absolute bottom-0 right-0 w-72 h-72 rounded-full bg-indigo-500/15 blur-[90px]" />
        <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-96 h-96 rounded-full bg-violet-500/8 blur-[120px]" />
      </div>

      <div className="relative z-10">
        <div className="flex items-center gap-3 mb-10">
          <div className="w-10 h-10 rounded-xl bg-brand-500/20 border border-brand-500/30 flex items-center justify-center shadow-lg shadow-brand-500/20">
            <img src="/favicon.svg" alt="CareerPilot AI" className="w-6 h-6 object-contain" />
          </div>
          <span className="font-extrabold text-xl tracking-wide bg-clip-text text-transparent bg-gradient-to-r from-white via-zinc-200 to-zinc-400">
            CareerPilot AI
          </span>
        </div>

        <h1 className="text-4xl font-extrabold leading-[1.15] mb-4">
          <span className="text-white">Your Personal </span>
          <span className="bg-clip-text text-transparent bg-gradient-to-r from-brand-400 via-violet-400 to-indigo-400">
            AI-Powered
          </span>
          <br />
          <span className="text-white">Career Intelligence</span>
          <br />
          <span className="text-zinc-400">Platform</span>
        </h1>
        <p className="text-zinc-500 text-sm leading-relaxed max-w-xs">
          Join thousands of professionals using AI to accelerate their careers with data-driven insights.
        </p>
      </div>

      <div className="relative z-10 space-y-2.5 my-8">
        {features.map((f, i) => {
          const Icon = f.icon;
          const visible = visibleFeatures.includes(i);
          return (
            <div
              key={i}
              className={`
                flex items-center gap-3.5 p-3 rounded-xl
                border border-white/5 bg-white/[0.03]
                transition-all duration-500
                ${visible ? 'opacity-100 translate-x-0' : 'opacity-0 -translate-x-4'}
              `}
            >
              <div className="w-8 h-8 rounded-lg bg-brand-500/10 border border-brand-500/20 flex items-center justify-center flex-shrink-0">
                <Icon size={14} className="text-brand-400" />
              </div>
              <div className="min-w-0">
                <p className="text-xs font-semibold text-zinc-200 leading-none mb-0.5">{f.label}</p>
                <p className="text-[10px] text-zinc-500 truncate">{f.desc}</p>
              </div>
              <CheckCircle size={13} className="text-brand-500/60 ml-auto flex-shrink-0" />
            </div>
          );
        })}
      </div>

      <div className="relative z-10">
        <div className="flex items-center gap-2 mb-2">
          <div className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
          <span className="text-[10px] font-bold text-zinc-500 uppercase tracking-widest">Multi-Agent System Active</span>
        </div>
        <div className="flex gap-2 flex-wrap">
          {agents.map((a, i) => (
            <span
              key={a}
              className={`
                px-2.5 py-1 rounded-full text-[10px] font-semibold border transition-all duration-500
                ${i === agentIdx
                  ? 'bg-brand-500/20 border-brand-500/40 text-brand-300 shadow-sm shadow-brand-500/20'
                  : 'bg-white/3 border-white/8 text-zinc-600'}
              `}
            >
              {a}
            </span>
          ))}
        </div>

        <div className="flex items-center gap-4 mt-6 pt-4 border-t border-white/5">
          <div className="flex items-center gap-1.5 text-[10px] text-zinc-500">
            <Shield size={11} className="text-emerald-500" />
            Enterprise Security
          </div>
          <div className="flex items-center gap-1.5 text-[10px] text-zinc-500">
            <Zap size={11} className="text-amber-500" />
            Gemini AI Powered
          </div>
        </div>
      </div>
    </div>
  );
}

/* ─────────────────────────────────────────────
   OR DIVIDER
───────────────────────────────────────────── */
function OrDivider() {
  return (
    <div className="relative flex items-center gap-3">
      <div className="flex-1 h-px bg-white/8" />
      <span className="text-[10px] font-semibold text-zinc-600 uppercase tracking-widest">or</span>
      <div className="flex-1 h-px bg-white/8" />
    </div>
  );
}

/* ─────────────────────────────────────────────
   INPUT FIELD
───────────────────────────────────────────── */
function InputField({
  id, label, icon: Icon, type, value, onChange, placeholder, required, children
}: {
  id: string; label: string; icon: React.ElementType; type: string;
  value: string; onChange: (v: string) => void; placeholder: string;
  required?: boolean; children?: React.ReactNode;
}) {
  return (
    <div className="space-y-1.5">
      <label htmlFor={id} className="text-[10px] font-bold text-zinc-500 uppercase tracking-wider flex items-center gap-1.5">
        <Icon size={11} />
        {label}
      </label>
      <div className="relative">
        <input
          id={id}
          type={type}
          value={value}
          onChange={e => onChange(e.target.value)}
          required={required}
          placeholder={placeholder}
          className="
            w-full h-11 px-4 pr-11 rounded-xl text-sm
            bg-zinc-900/60 border border-white/8
            text-zinc-100 placeholder-zinc-600
            focus:outline-none focus:border-brand-500/60 focus:ring-1 focus:ring-brand-500/30
            transition-all duration-200
          "
        />
        {children}
      </div>
    </div>
  );
}

/* ─────────────────────────────────────────────
   INNER AUTH CARD — uses useGoogleLogin hook
   (must be inside GoogleOAuthProvider)
───────────────────────────────────────────── */
function AuthCard({
  authView,
  authError,
  authLoading,
  googleLoading,
  onLogin,
  onRegister,
  onGoogleAuth,
  onSwitchView,
}: AuthPageProps) {
  const [email, setEmail]           = useState('');
  const [password, setPassword]     = useState('');
  const [fullName, setFullName]     = useState('');
  const [showPwd, setShowPwd]       = useState(false);
  const [rememberMe, setRememberMe] = useState(false);
  const [mounted, setMounted]       = useState(false);
  const [gError, setGError]         = useState('');

  useEffect(() => { setTimeout(() => setMounted(true), 30); }, []);

  const switchView = (v: 'login' | 'register') => {
    setEmail(''); setPassword(''); setFullName(''); setShowPwd(false); setGError('');
    onSwitchView(v);
  };

  /* ── Google OAuth popup via @react-oauth/google ── */
  const googleLogin = useGoogleLogin({
    onSuccess: (tokenResponse) => {
      setGError('');
      // Pass the access_token; backend will call Google userinfo to verify
      onGoogleAuth(tokenResponse.access_token);
    },
    onError: (error) => {
      console.error('Google OAuth error:', error);
      if ((error as any)?.error === 'popup_closed_by_user') {
        // User closed the popup — not a hard error, just silently reset
        setGError('');
      } else {
        setGError('Google sign-in failed. Please try again or use email.');
      }
    },
    onNonOAuthError: (error) => {
      console.error('Google non-OAuth error:', error);
      if (error.type === 'popup_closed') {
        setGError('');
      } else if (error.type === 'popup_failed_to_open') {
        setGError('Could not open Google popup. Check your browser pop-up blocker.');
      } else {
        setGError('Google sign-in encountered an issue. Please try again.');
      }
    },
    flow: 'implicit',
  });

  const isLogin = authView === 'login';

  // Combined error: prop error takes priority, then local Google error
  const displayError = authError || gError;

  return (
    <div className="flex-1 flex flex-col items-center justify-center p-6 sm:p-10 relative z-10">

      {/* Mobile logo */}
      <div className="lg:hidden flex flex-col items-center mb-8 text-center">
        <div className="w-12 h-12 rounded-2xl bg-brand-500/15 border border-brand-500/25 flex items-center justify-center mb-3 shadow-lg shadow-brand-500/10">
          <img src="/favicon.svg" alt="CareerPilot AI" className="w-7 h-7 object-contain" />
        </div>
        <h1 className="font-extrabold text-2xl tracking-wide bg-clip-text text-transparent bg-gradient-to-r from-white via-zinc-200 to-zinc-400">
          CareerPilot AI
        </h1>
        <p className="text-xs text-zinc-500 mt-1">Your AI-Powered Career Intelligence Platform</p>
      </div>

      {/* Card wrapper with fade-up animation */}
      <div
        className={`
          w-full max-w-md
          transition-all duration-500 ease-out
          ${mounted ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-4'}
        `}
      >
        {/* Heading */}
        <div className="mb-6">
          <h2 className="text-2xl font-extrabold text-white">
            {isLogin ? 'Welcome back' : 'Create your account'}
          </h2>
          <p className="text-zinc-500 text-sm mt-1">
            {isLogin
              ? 'Continue your AI-powered career journey'
              : 'Start your intelligent career transformation today'}
          </p>
        </div>

        {/* Glass card */}
        <div className="bg-zinc-900/60 backdrop-blur-xl border border-white/8 rounded-2xl p-7 shadow-2xl shadow-black/40">

          {/* ── Google Sign-In Button ── */}
          <button
            type="button"
            id="google-signin-btn"
            onClick={() => {
              setGError('');
              googleLogin();
            }}
            disabled={googleLoading || authLoading}
            className="
              w-full flex items-center justify-center gap-3
              h-11 px-4 rounded-xl
              bg-white hover:bg-zinc-50
              border border-zinc-200
              text-zinc-800 font-semibold text-sm
              transition-all duration-200
              shadow-sm hover:shadow-md
              disabled:opacity-60 disabled:cursor-not-allowed
              active:scale-[0.99]
              select-none
            "
          >
            {googleLoading ? (
              <>
                <RefreshCw size={16} className="animate-spin text-zinc-500" />
                <span>Connecting to Google…</span>
              </>
            ) : (
              <>
                {/* Official Google 'G' SVG */}
                <svg width="18" height="18" viewBox="0 0 18 18" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
                  <path d="M17.64 9.2c0-.637-.057-1.251-.164-1.84H9v3.481h4.844c-.209 1.125-.843 2.078-1.796 2.717v2.258h2.908c1.702-1.567 2.684-3.874 2.684-6.615z" fill="#4285F4"/>
                  <path d="M9 18c2.43 0 4.467-.806 5.956-2.184l-2.908-2.258c-.806.54-1.837.86-3.048.86-2.344 0-4.328-1.584-5.036-3.711H.957v2.332C2.438 15.983 5.482 18 9 18z" fill="#34A853"/>
                  <path d="M3.964 10.707c-.18-.54-.282-1.117-.282-1.707s.102-1.167.282-1.707V4.961H.957C.347 6.175 0 7.55 0 9s.347 2.825.957 4.039l3.007-2.332z" fill="#FBBC05"/>
                  <path d="M9 3.58c1.321 0 2.508.454 3.44 1.345l2.582-2.58C13.463.891 11.426 0 9 0 5.482 0 2.438 2.017.957 4.961L3.964 6.293C4.672 4.166 6.656 3.58 9 3.58z" fill="#EA4335"/>
                </svg>
                <span>Continue with Google</span>
              </>
            )}
          </button>

          {/* No Client ID warning */}
          {!GOOGLE_CLIENT_ID && (
            <div className="mt-2 flex items-center gap-1.5 text-[10px] text-amber-500/80">
              <AlertCircle size={11} />
              Google Sign-In not configured — add VITE_GOOGLE_CLIENT_ID to frontend/.env
            </div>
          )}

          {/* Divider */}
          <div className="my-5">
            <OrDivider />
          </div>

          {/* Error alert */}
          {displayError && (
            <div
              key={displayError}
              className="
                mb-4 flex items-start gap-2.5
                p-3.5 rounded-xl
                bg-rose-500/10 border border-rose-500/20
                text-rose-400 text-xs font-medium
                animate-[shake_0.35s_ease-in-out]
              "
            >
              <span className="mt-0.5 flex-shrink-0 w-3.5 h-3.5 rounded-full border border-rose-400/50 flex items-center justify-center text-[9px] font-bold">!</span>
              {displayError}
            </div>
          )}

          {/* ── LOGIN FORM ── */}
          {isLogin ? (
            <form onSubmit={e => onLogin(e, email, password, rememberMe)} className="space-y-4">
              <InputField
                id="login-email" label="Email Address" icon={Mail}
                type="email" value={email} onChange={setEmail}
                placeholder="name@domain.com" required
              />
              <InputField
                id="login-password" label="Password" icon={Lock}
                type={showPwd ? 'text' : 'password'} value={password}
                onChange={setPassword} placeholder="••••••••" required
              >
                <button
                  type="button"
                  onClick={() => setShowPwd(v => !v)}
                  className="absolute right-3 top-1/2 -translate-y-1/2 text-zinc-500 hover:text-zinc-300 transition-colors"
                  aria-label={showPwd ? 'Hide password' : 'Show password'}
                >
                  {showPwd ? <EyeOff size={15} /> : <Eye size={15} />}
                </button>
              </InputField>

              <div className="flex items-center justify-between">
                <label className="flex items-center gap-2 cursor-pointer select-none">
                  <input
                    type="checkbox"
                    checked={rememberMe}
                    onChange={e => setRememberMe(e.target.checked)}
                    className="w-3.5 h-3.5 accent-brand-500 rounded"
                  />
                  <span className="text-[11px] text-zinc-500">Remember me</span>
                </label>
                <button
                  type="button"
                  className="text-[11px] text-brand-400 hover:text-brand-300 transition-colors font-medium"
                  onClick={() => alert('Password reset — coming soon! For now, create a new account.')}
                >
                  Forgot password?
                </button>
              </div>

              <button
                type="submit"
                disabled={authLoading || googleLoading}
                className="
                  w-full h-11 flex items-center justify-center gap-2
                  rounded-xl bg-brand-600 hover:bg-brand-500
                  text-white font-semibold text-sm
                  transition-all duration-200 mt-1
                  shadow-lg shadow-brand-500/25
                  disabled:opacity-60 disabled:cursor-not-allowed
                  active:scale-[0.99]
                "
              >
                {authLoading ? <RefreshCw size={15} className="animate-spin" /> : <ArrowRight size={15} />}
                {authLoading ? 'Signing in…' : 'Sign In'}
              </button>
            </form>
          ) : (
            /* ── REGISTER FORM ── */
            <form onSubmit={e => onRegister(e, email, password, fullName)} className="space-y-4">
              <InputField
                id="reg-name" label="Full Name" icon={UserIcon}
                type="text" value={fullName} onChange={setFullName}
                placeholder="e.g. Jane Smith" required
              />
              <InputField
                id="reg-email" label="Email Address" icon={Mail}
                type="email" value={email} onChange={setEmail}
                placeholder="name@domain.com" required
              />
              <InputField
                id="reg-password" label="Password" icon={Lock}
                type={showPwd ? 'text' : 'password'} value={password}
                onChange={setPassword} placeholder="Create a secure password" required
              >
                <button
                  type="button"
                  onClick={() => setShowPwd(v => !v)}
                  className="absolute right-3 top-1/2 -translate-y-1/2 text-zinc-500 hover:text-zinc-300 transition-colors"
                  aria-label={showPwd ? 'Hide password' : 'Show password'}
                >
                  {showPwd ? <EyeOff size={15} /> : <Eye size={15} />}
                </button>
              </InputField>

              <p className="text-[10px] text-zinc-600 -mt-1 leading-relaxed">
                Use at least 8 characters. Your data is encrypted and secure.
              </p>

              <button
                type="submit"
                disabled={authLoading || googleLoading}
                className="
                  w-full h-11 flex items-center justify-center gap-2
                  rounded-xl bg-brand-600 hover:bg-brand-500
                  text-white font-semibold text-sm
                  transition-all duration-200 mt-1
                  shadow-lg shadow-brand-500/25
                  disabled:opacity-60 disabled:cursor-not-allowed
                  active:scale-[0.99]
                "
              >
                {authLoading ? <RefreshCw size={15} className="animate-spin" /> : <Sparkles size={15} />}
                {authLoading ? 'Creating account…' : 'Create Account'}
              </button>
            </form>
          )}

          {/* Switch view */}
          <div className="mt-5 pt-5 border-t border-white/5 text-center">
            <span className="text-xs text-zinc-500">
              {isLogin ? "Don't have an account? " : 'Already have an account? '}
            </span>
            <button
              onClick={() => switchView(isLogin ? 'register' : 'login')}
              className="text-xs font-semibold text-brand-400 hover:text-brand-300 transition-colors inline-flex items-center gap-0.5"
            >
              {isLogin ? 'Sign Up' : 'Sign In'}
              <ChevronRight size={12} />
            </button>
          </div>
        </div>

        {/* Recruiter hint */}
        <div className="mt-4 text-center text-[10px] text-zinc-600 leading-relaxed px-4">
          <span className="font-semibold text-zinc-500">Recruiter Quick Access:</span>{' '}
          Use any email and password to instantly register and explore the full platform.
        </div>
      </div>
    </div>
  );
}

/* ─────────────────────────────────────────────
   AUTH PAGE (top-level export)
   Wraps AuthCard with GoogleOAuthProvider
───────────────────────────────────────────── */
export default function AuthPage(props: AuthPageProps) {
  if (!GOOGLE_CLIENT_ID) {
    // Render without provider if no client ID — Google button will show warning inline
    return (
      <div className="min-h-screen bg-dark-950 text-zinc-100 flex relative overflow-hidden">
        <div className="absolute inset-0 pointer-events-none">
          <div className="absolute top-0 left-0 w-[600px] h-[600px] rounded-full bg-brand-500/5 blur-[160px]" />
          <div className="absolute bottom-0 right-0 w-[500px] h-[500px] rounded-full bg-indigo-500/5 blur-[140px]" />
        </div>
        <div className="absolute inset-0 grid-bg opacity-40 pointer-events-none" />
        <div className="hidden lg:block w-[480px] flex-shrink-0 border-r border-white/5 bg-zinc-900/30">
          <LeftPanel />
        </div>
        <AuthCardNoGoogle {...props} />
      </div>
    );
  }

  return (
    <GoogleOAuthProvider clientId={GOOGLE_CLIENT_ID}>
      <div className="min-h-screen bg-dark-950 text-zinc-100 flex relative overflow-hidden">
        <div className="absolute inset-0 pointer-events-none">
          <div className="absolute top-0 left-0 w-[600px] h-[600px] rounded-full bg-brand-500/5 blur-[160px]" />
          <div className="absolute bottom-0 right-0 w-[500px] h-[500px] rounded-full bg-indigo-500/5 blur-[140px]" />
        </div>
        <div className="absolute inset-0 grid-bg opacity-40 pointer-events-none" />
        <div className="hidden lg:block w-[480px] flex-shrink-0 border-r border-white/5 bg-zinc-900/30">
          <LeftPanel />
        </div>
        <AuthCard {...props} />
      </div>
    </GoogleOAuthProvider>
  );
}

/* ─────────────────────────────────────────────
   Fallback when no GOOGLE_CLIENT_ID is set —
   same UI but Google button shows a config alert
───────────────────────────────────────────── */
function AuthCardNoGoogle(props: AuthPageProps) {
  const [email, setEmail]           = useState('');
  const [password, setPassword]     = useState('');
  const [fullName, setFullName]     = useState('');
  const [showPwd, setShowPwd]       = useState(false);
  const [rememberMe, setRememberMe] = useState(false);
  const [mounted, setMounted]       = useState(false);

  useEffect(() => { setTimeout(() => setMounted(true), 30); }, []);

  const switchView = (v: 'login' | 'register') => {
    setEmail(''); setPassword(''); setFullName(''); setShowPwd(false);
    props.onSwitchView(v);
  };

  const isLogin = props.authView === 'login';

  return (
    <div className="flex-1 flex flex-col items-center justify-center p-6 sm:p-10 relative z-10">
      <div className="lg:hidden flex flex-col items-center mb-8 text-center">
        <div className="w-12 h-12 rounded-2xl bg-brand-500/15 border border-brand-500/25 flex items-center justify-center mb-3 shadow-lg shadow-brand-500/10">
          <img src="/favicon.svg" alt="CareerPilot AI" className="w-7 h-7 object-contain" />
        </div>
        <h1 className="font-extrabold text-2xl tracking-wide bg-clip-text text-transparent bg-gradient-to-r from-white via-zinc-200 to-zinc-400">
          CareerPilot AI
        </h1>
        <p className="text-xs text-zinc-500 mt-1">Your AI-Powered Career Intelligence Platform</p>
      </div>

      <div className={`w-full max-w-md transition-all duration-500 ease-out ${mounted ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-4'}`}>
        <div className="mb-6">
          <h2 className="text-2xl font-extrabold text-white">{isLogin ? 'Welcome back' : 'Create your account'}</h2>
          <p className="text-zinc-500 text-sm mt-1">{isLogin ? 'Continue your AI-powered career journey' : 'Start your intelligent career transformation today'}</p>
        </div>

        <div className="bg-zinc-900/60 backdrop-blur-xl border border-white/8 rounded-2xl p-7 shadow-2xl shadow-black/40">
          {/* Google button — disabled, shows config info */}
          <button
            type="button"
            disabled
            title="Add VITE_GOOGLE_CLIENT_ID to frontend/.env to enable Google Sign-In"
            className="
              w-full flex items-center justify-center gap-3 h-11 px-4 rounded-xl
              bg-zinc-100 border border-zinc-300
              text-zinc-400 font-semibold text-sm
              cursor-not-allowed opacity-60 select-none
            "
          >
            <svg width="18" height="18" viewBox="0 0 18 18" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
              <path d="M17.64 9.2c0-.637-.057-1.251-.164-1.84H9v3.481h4.844c-.209 1.125-.843 2.078-1.796 2.717v2.258h2.908c1.702-1.567 2.684-3.874 2.684-6.615z" fill="#4285F4"/>
              <path d="M9 18c2.43 0 4.467-.806 5.956-2.184l-2.908-2.258c-.806.54-1.837.86-3.048.86-2.344 0-4.328-1.584-5.036-3.711H.957v2.332C2.438 15.983 5.482 18 9 18z" fill="#34A853"/>
              <path d="M3.964 10.707c-.18-.54-.282-1.117-.282-1.707s.102-1.167.282-1.707V4.961H.957C.347 6.175 0 7.55 0 9s.347 2.825.957 4.039l3.007-2.332z" fill="#FBBC05"/>
              <path d="M9 3.58c1.321 0 2.508.454 3.44 1.345l2.582-2.58C13.463.891 11.426 0 9 0 5.482 0 2.438 2.017.957 4.961L3.964 6.293C4.672 4.166 6.656 3.58 9 3.58z" fill="#EA4335"/>
            </svg>
            Continue with Google
          </button>
          <p className="text-[10px] text-amber-500/80 flex items-center gap-1 mt-1.5">
            <AlertCircle size={11} />
            Set VITE_GOOGLE_CLIENT_ID in frontend/.env to enable
          </p>

          <div className="my-5"><OrDivider /></div>

          {props.authError && (
            <div className="mb-4 flex items-start gap-2.5 p-3.5 rounded-xl bg-rose-500/10 border border-rose-500/20 text-rose-400 text-xs font-medium animate-[shake_0.35s_ease-in-out]">
              <span className="mt-0.5 flex-shrink-0 w-3.5 h-3.5 rounded-full border border-rose-400/50 flex items-center justify-center text-[9px] font-bold">!</span>
              {props.authError}
            </div>
          )}

          {isLogin ? (
            <form onSubmit={e => props.onLogin(e, email, password, rememberMe)} className="space-y-4">
              <InputField id="login-email2" label="Email Address" icon={Mail} type="email" value={email} onChange={setEmail} placeholder="name@domain.com" required />
              <InputField id="login-password2" label="Password" icon={Lock} type={showPwd ? 'text' : 'password'} value={password} onChange={setPassword} placeholder="••••••••" required>
                <button type="button" onClick={() => setShowPwd(v => !v)} className="absolute right-3 top-1/2 -translate-y-1/2 text-zinc-500 hover:text-zinc-300 transition-colors">
                  {showPwd ? <EyeOff size={15} /> : <Eye size={15} />}
                </button>
              </InputField>
              <div className="flex items-center justify-between">
                <label className="flex items-center gap-2 cursor-pointer select-none">
                  <input type="checkbox" checked={rememberMe} onChange={e => setRememberMe(e.target.checked)} className="w-3.5 h-3.5 accent-brand-500 rounded" />
                  <span className="text-[11px] text-zinc-500">Remember me</span>
                </label>
                <button type="button" className="text-[11px] text-brand-400 hover:text-brand-300 transition-colors font-medium" onClick={() => alert('Password reset — coming soon!')}>Forgot password?</button>
              </div>
              <button type="submit" disabled={props.authLoading} className="w-full h-11 flex items-center justify-center gap-2 rounded-xl bg-brand-600 hover:bg-brand-500 text-white font-semibold text-sm transition-all duration-200 mt-1 shadow-lg shadow-brand-500/25 disabled:opacity-60 active:scale-[0.99]">
                {props.authLoading ? <RefreshCw size={15} className="animate-spin" /> : <ArrowRight size={15} />}
                {props.authLoading ? 'Signing in…' : 'Sign In'}
              </button>
            </form>
          ) : (
            <form onSubmit={e => props.onRegister(e, email, password, fullName)} className="space-y-4">
              <InputField id="reg-name2" label="Full Name" icon={UserIcon} type="text" value={fullName} onChange={setFullName} placeholder="e.g. Jane Smith" required />
              <InputField id="reg-email2" label="Email Address" icon={Mail} type="email" value={email} onChange={setEmail} placeholder="name@domain.com" required />
              <InputField id="reg-password2" label="Password" icon={Lock} type={showPwd ? 'text' : 'password'} value={password} onChange={setPassword} placeholder="Create a secure password" required>
                <button type="button" onClick={() => setShowPwd(v => !v)} className="absolute right-3 top-1/2 -translate-y-1/2 text-zinc-500 hover:text-zinc-300 transition-colors">
                  {showPwd ? <EyeOff size={15} /> : <Eye size={15} />}
                </button>
              </InputField>
              <p className="text-[10px] text-zinc-600 -mt-1 leading-relaxed">Use at least 8 characters. Your data is encrypted and secure.</p>
              <button type="submit" disabled={props.authLoading} className="w-full h-11 flex items-center justify-center gap-2 rounded-xl bg-brand-600 hover:bg-brand-500 text-white font-semibold text-sm transition-all duration-200 mt-1 shadow-lg shadow-brand-500/25 disabled:opacity-60 active:scale-[0.99]">
                {props.authLoading ? <RefreshCw size={15} className="animate-spin" /> : <Sparkles size={15} />}
                {props.authLoading ? 'Creating account…' : 'Create Account'}
              </button>
            </form>
          )}

          <div className="mt-5 pt-5 border-t border-white/5 text-center">
            <span className="text-xs text-zinc-500">{isLogin ? "Don't have an account? " : 'Already have an account? '}</span>
            <button onClick={() => switchView(isLogin ? 'register' : 'login')} className="text-xs font-semibold text-brand-400 hover:text-brand-300 transition-colors inline-flex items-center gap-0.5">
              {isLogin ? 'Sign Up' : 'Sign In'}<ChevronRight size={12} />
            </button>
          </div>
        </div>

        <div className="mt-4 text-center text-[10px] text-zinc-600 leading-relaxed px-4">
          <span className="font-semibold text-zinc-500">Recruiter Quick Access:</span>{' '}
          Use any email and password to instantly register and explore the full platform.
        </div>
      </div>
    </div>
  );
}
