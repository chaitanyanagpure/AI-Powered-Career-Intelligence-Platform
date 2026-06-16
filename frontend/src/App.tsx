import React, { useState, useEffect } from 'react';
import API from './utils/api';
import Layout from './components/Layout';
import AuthPage from './pages/AuthPage';
import Home from './pages/Home';
import Dashboard from './pages/Dashboard';
import Profile from './pages/Profile';
import ResumeAnalyzer from './pages/ResumeAnalyzer';
import SkillGap from './pages/SkillGap';
import Roadmaps from './pages/Roadmaps';
import MockInterview from './pages/MockInterview';
import CareerChat from './pages/CareerChat';
import AgentLogs from './pages/AgentLogs';
import CareerHistory from './pages/CareerHistory';

export default function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [user, setUser] = useState<any>(null);
  const [activeTab, setActiveTab] = useState('dashboard');
  const [authView, setAuthView] = useState<'login' | 'register'>('login');

  // Custom router state tracking browser paths
  const [path, setPath] = useState(window.location.pathname);

  // Loading states
  const [loading, setLoading] = useState(true);
  const [authLoading, setAuthLoading] = useState(false);
  const [googleLoading, setGoogleLoading] = useState(false);
  const [authError, setAuthError] = useState('');

  useEffect(() => {
    bootstrapSession();

    // Listen to popstate for back/forward browser history
    const handleLocationChange = () => {
      setPath(window.location.pathname);
    };
    window.addEventListener('popstate', handleLocationChange);
    return () => window.removeEventListener('popstate', handleLocationChange);
  }, []);

  // Sync pathname and authView states when path changes
  useEffect(() => {
    if (path === '/login') {
      setAuthView('login');
    } else if (path === '/register') {
      setAuthView('register');
    }
  }, [path]);

  async function bootstrapSession() {
    const token = localStorage.getItem('access_token');
    if (token) {
      try {
        const res = await API.get('/api/auth/me');
        setUser(res.data);
        setIsAuthenticated(true);
      } catch (err) {
        console.error('Session boot failed:', err);
        localStorage.removeItem('access_token');
      }
    }
    setLoading(false);
  }

  // Helper navigate method
  const navigate = (newPath: string) => {
    window.history.pushState(null, '', newPath);
    setPath(newPath);
  };

  // ── Shared post-auth login flow ──────────────────────────────
  const finalizeAuth = async (access_token: string) => {
    localStorage.setItem('access_token', access_token);
    const userRes = await API.get('/api/auth/me');
    setUser(userRes.data);
    setIsAuthenticated(true);
    navigate('/');
  };

  // ── Email/password login ──────────────────────────────────────
  const handleLogin = async (
    e: React.FormEvent,
    email: string,
    password: string,
    _rememberMe: boolean
  ) => {
    e.preventDefault();
    setAuthLoading(true);
    setAuthError('');

    try {
      const res = await API.post('/api/auth/login', { email, password });
      // If rememberMe is false, token will expire on normal schedule;
      // we simply don't persist beyond the session cookie-equivalent by not
      // extending the token. localStorage is always used for simplicity.
      await finalizeAuth(res.data.access_token);
    } catch (err: any) {
      console.error(err);
      setAuthError(err.response?.data?.detail || 'Invalid email or password.');
    } finally {
      setAuthLoading(false);
    }
  };

  // ── Email registration ────────────────────────────────────────
  const handleRegister = async (
    e: React.FormEvent,
    email: string,
    password: string,
    fullName: string
  ) => {
    e.preventDefault();
    setAuthLoading(true);
    setAuthError('');

    try {
      await API.post('/api/auth/register', { email, password, full_name: fullName });
      // Auto-login after registration
      const loginRes = await API.post('/api/auth/login', { email, password });
      await finalizeAuth(loginRes.data.access_token);
    } catch (err: any) {
      console.error(err);
      setAuthError(err.response?.data?.detail || 'Registration failed. Try a different email.');
    } finally {
      setAuthLoading(false);
    }
  };

  // ── Google OAuth callback ─────────────────────────────────────
  const handleGoogleAuth = async (credential: string) => {
    setGoogleLoading(true);
    setAuthError('');

    try {
      const res = await API.post('/api/auth/google', { token: credential });
      await finalizeAuth(res.data.access_token);
    } catch (err: any) {
      console.error(err);
      setAuthError(
        err.response?.data?.detail ||
        'Google authentication failed. Please try again.'
      );
    } finally {
      setGoogleLoading(false);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('access_token');
    setIsAuthenticated(false);
    setUser(null);
    setActiveTab('dashboard');
    navigate('/');
  };

  const handleProfileUpdate = (updatedUser: any) => {
    setUser(updatedUser);
  };

  // ── Switch auth view (login ↔ register) ──────────────────────
  const handleSwitchView = (view: 'login' | 'register') => {
    setAuthView(view);
    setAuthError('');
    navigate(view === 'login' ? '/login' : '/register');
  };

  // ── Global loading spinner ────────────────────────────────────
  if (loading) {
    return (
      <div className="min-h-screen bg-dark-950 flex flex-col items-center justify-center space-y-4 relative overflow-hidden grid-bg">
        <div className="glow-spot w-72 h-72 bg-brand-500/10 top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2" />
        <div className="w-10 h-10 rounded-full border-t-2 border-brand-500 animate-spin" />
        <p className="text-zinc-500 font-mono text-[11px] uppercase tracking-wider">Loading Platform Modules…</p>
      </div>
    );
  }

  // ── ROUTING ───────────────────────────────────────────────────

  // 1. Authenticated layout
  if (isAuthenticated) {
    if (path === '/login' || path === '/register') {
      window.history.replaceState(null, '', '/');
      setTimeout(() => setPath('/'), 0);
    }

    return (
      <Layout activeTab={activeTab} setActiveTab={setActiveTab} user={user} onLogout={handleLogout}>
        {activeTab === 'dashboard'  && <Dashboard setActiveTab={setActiveTab} />}
        {activeTab === 'history'    && <CareerHistory setActiveTab={setActiveTab} />}
        {activeTab === 'profile'    && <Profile user={user} onProfileUpdate={handleProfileUpdate} />}
        {activeTab === 'resume'     && <ResumeAnalyzer user={user} />}
        {activeTab === 'skill-gap'  && <SkillGap setActiveTab={setActiveTab} />}
        {activeTab === 'roadmap'    && <Roadmaps />}
        {activeTab === 'interview'  && <MockInterview />}
        {activeTab === 'chat'       && <CareerChat user={user} />}
        {activeTab === 'logs'       && <AgentLogs />}
      </Layout>
    );
  }

  // 2. Auth pages (/login or /register)
  if (path === '/login' || path === '/register') {
    return (
      <AuthPage
        authView={authView}
        authError={authError}
        authLoading={authLoading}
        googleLoading={googleLoading}
        onLogin={handleLogin}
        onRegister={handleRegister}
        onGoogleAuth={handleGoogleAuth}
        onSwitchView={handleSwitchView}
      />
    );
  }

  // 3. Public home landing page
  return <Home onNavigateToAuth={(view) => { setAuthView(view); navigate(view === 'login' ? '/login' : '/register'); }} />;
}
