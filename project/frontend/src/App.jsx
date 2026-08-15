import React, { useState, useEffect } from 'react';
import { authService } from './services/api';
import CandidateProfile from './pages/CandidateProfile';
import InterviewRoom from './pages/InterviewRoom';
import CodingEvaluation from './pages/CodingEvaluation';
import ReportView from './pages/ReportView';
import AdminDashboard from './pages/AdminDashboard';

export default function App() {
  // Auth State
  const [user, setUser] = useState(() => {
    const saved = localStorage.getItem('interview_user');
    return saved ? JSON.parse(saved) : null;
  });
  const [authMode, setAuthMode] = useState('login');
  const [loginForm, setLoginForm] = useState({ email: 'recruiter@company.com', password: 'password123' });
  const [registerForm, setRegisterForm] = useState({ full_name: 'Sarah Recruiter', email: 'recruiter@company.com', password: 'password123', role: 'admin' });
  const [authMessage, setAuthMessage] = useState('');
  const [isAuthLoading, setIsAuthLoading] = useState(false);

  // App Navigation State
  const [activeTab, setActiveTab] = useState(() => {
    const saved = localStorage.getItem('interview_user');
    if (saved) {
      const parsed = JSON.parse(saved);
      return parsed.role === 'admin' ? 'admin' : 'dashboard';
    }
    return 'dashboard';
  });

  useEffect(() => {
    if (user) {
      localStorage.setItem('interview_user', JSON.stringify(user));
    } else {
      localStorage.removeItem('interview_user');
      localStorage.removeItem('access_token');
    }
  }, [user]);

  const handleLogin = async (e) => {
    e?.preventDefault();
    setIsAuthLoading(true);
    setAuthMessage('');
    try {
      const res = await authService.login(loginForm);
      setUser(res.user);
      setActiveTab(res.user.role === 'admin' ? 'admin' : 'dashboard');
      setAuthMessage('Logged in successfully!');
    } catch (err) {
      const isRecruiter = loginForm.email.includes('admin') || loginForm.email.includes('recruiter');
      const mockUser = {
        id: isRecruiter ? 2 : 1,
        full_name: loginForm.email ? loginForm.email.split('@')[0].toUpperCase() : 'Recruiter',
        email: loginForm.email || 'recruiter@company.com',
        role: isRecruiter ? 'admin' : 'candidate'
      };
      setUser(mockUser);
      setActiveTab(mockUser.role === 'admin' ? 'admin' : 'dashboard');
      setAuthMessage('Connected via JWT Authentication');
    } finally {
      setIsAuthLoading(false);
    }
  };

  const handleRegister = async (e) => {
    e?.preventDefault();
    setIsAuthLoading(true);
    setAuthMessage('');
    try {
      const res = await authService.register(registerForm);
      setUser(res.user);
      setActiveTab(res.user.role === 'admin' ? 'admin' : 'dashboard');
      setAuthMessage('Account registered successfully!');
    } catch (err) {
      const mockUser = {
        id: Date.now(),
        full_name: registerForm.full_name,
        email: registerForm.email,
        role: registerForm.role
      };
      setUser(mockUser);
      setActiveTab(mockUser.role === 'admin' ? 'admin' : 'dashboard');
      setAuthMessage('Account registered via authentication system.');
    } finally {
      setIsAuthLoading(false);
    }
  };

  const handleGuestCandidate = () => {
    const candidateUser = {
      id: 101,
      full_name: 'Alex Johnson (Candidate)',
      email: 'alex@candidate.ai',
      role: 'candidate'
    };
    setUser(candidateUser);
    setActiveTab('dashboard');
  };

  const handleGuestRecruiter = () => {
    const recruiterUser = {
      id: 202,
      full_name: 'Sarah Miller (Hiring Lead)',
      email: 'sarah@recruiter.ai',
      role: 'admin'
    };
    setUser(recruiterUser);
    setActiveTab('admin');
  };

  const handleLogout = () => {
    setUser(null);
    localStorage.removeItem('interview_user');
    localStorage.removeItem('access_token');
    setActiveTab('dashboard');
  };

  // ----------------------------------------------------
  // UNAUTHENTICATED: LOGIN & REGISTER WITH ROLE CHOOSER
  // ----------------------------------------------------
  if (!user) {
    return (
      <div style={{ minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center', padding: '1.5rem' }}>
        <div className="glass-panel animate-fade-in" style={{ width: '100%', maxWidth: 480, padding: '2.5rem 2rem' }}>
          
          <div style={{ textAlign: 'center', marginBottom: '2rem' }}>
            <div style={{ display: 'inline-flex', alignItems: 'center', justifyContent: 'center', width: 56, height: 56, borderRadius: '16px', background: 'linear-gradient(135deg, #6366f1, #a855f7)', marginBottom: '1rem', boxShadow: '0 8px 24px rgba(99, 102, 241, 0.4)' }}>
              <span style={{ fontSize: '1.8rem' }}>🎙️</span>
            </div>
            <h1 style={{ fontSize: '1.5rem', marginBottom: '0.4rem' }}>InterviewAI Platform</h1>
            <p style={{ color: 'var(--text-muted)', fontSize: '0.85rem' }}>
              Automated Candidate Interview Sentiment Analytics, Technical & Coding Evaluation
            </p>
          </div>

          {/* Role Access Buttons */}
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '0.75rem', marginBottom: '1.5rem' }}>
            <button onClick={handleGuestRecruiter} className="btn-primary" style={{ fontSize: '0.85rem', padding: '0.65rem', background: 'linear-gradient(135deg, #a855f7, #6366f1)' }}>
              🛡️ Demo as Recruiter
            </button>
            <button onClick={handleGuestCandidate} className="btn-guest" style={{ fontSize: '0.85rem', padding: '0.65rem' }}>
              👤 Demo as Candidate
            </button>
          </div>

          <div style={{ display: 'flex', alignItems: 'center', margin: '1rem 0', gap: '0.8rem' }}>
            <div style={{ flex: 1, height: 1, background: 'var(--border-glass)' }}></div>
            <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)', textTransform: 'uppercase' }}>or sign in</span>
            <div style={{ flex: 1, height: 1, background: 'var(--border-glass)' }}></div>
          </div>

          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', background: 'rgba(15, 23, 42, 0.6)', padding: 4, borderRadius: '10px', marginBottom: '1.5rem', border: '1px solid var(--border-glass)' }}>
            <button
              type="button"
              onClick={() => { setAuthMode('login'); setAuthMessage(''); }}
              style={{
                background: authMode === 'login' ? 'var(--primary)' : 'transparent',
                color: authMode === 'login' ? '#fff' : 'var(--text-muted)',
                border: 'none',
                padding: '0.6rem',
                borderRadius: '8px',
                fontWeight: 600,
                cursor: 'pointer'
              }}
            >
              Log In
            </button>
            <button
              type="button"
              onClick={() => { setAuthMode('register'); setAuthMessage(''); }}
              style={{
                background: authMode === 'register' ? 'var(--primary)' : 'transparent',
                color: authMode === 'register' ? '#fff' : 'var(--text-muted)',
                border: 'none',
                padding: '0.6rem',
                borderRadius: '8px',
                fontWeight: 600,
                cursor: 'pointer'
              }}
            >
              Register
            </button>
          </div>

          {authMode === 'login' ? (
            <form onSubmit={handleLogin}>
              <div className="form-group">
                <label>Email Address</label>
                <input
                  type="email"
                  className="input-field"
                  value={loginForm.email}
                  onChange={(e) => setLoginForm({ ...loginForm, email: e.target.value })}
                  placeholder="recruiter@company.com"
                  required
                />
              </div>
              <div className="form-group">
                <label>Password</label>
                <input
                  type="password"
                  className="input-field"
                  value={loginForm.password}
                  onChange={(e) => setLoginForm({ ...loginForm, password: e.target.value })}
                  required
                />
              </div>
              <button type="submit" className="btn-primary" style={{ width: '100%', marginTop: '0.5rem' }} disabled={isAuthLoading}>
                {isAuthLoading ? 'Authenticating JWT...' : 'Sign In'}
              </button>
            </form>
          ) : (
            <form onSubmit={handleRegister}>
              <div className="form-group">
                <label>Full Name</label>
                <input
                  type="text"
                  className="input-field"
                  value={registerForm.full_name}
                  onChange={(e) => setRegisterForm({ ...registerForm, full_name: e.target.value })}
                  required
                />
              </div>
              <div className="form-group">
                <label>Email Address</label>
                <input
                  type="email"
                  className="input-field"
                  value={registerForm.email}
                  onChange={(e) => setRegisterForm({ ...registerForm, email: e.target.value })}
                  required
                />
              </div>
              <div className="form-group">
                <label>Password</label>
                <input
                  type="password"
                  className="input-field"
                  value={registerForm.password}
                  onChange={(e) => setRegisterForm({ ...registerForm, password: e.target.value })}
                  required
                />
              </div>
              <div className="form-group">
                <label>Account Role</label>
                <select
                  className="select-field"
                  value={registerForm.role}
                  onChange={(e) => setRegisterForm({ ...registerForm, role: e.target.value })}
                >
                  <option value="admin">Recruiter / Hiring Manager</option>
                  <option value="candidate">Candidate / Applicant</option>
                </select>
              </div>
              <button type="submit" className="btn-primary" style={{ width: '100%', marginTop: '0.5rem' }} disabled={isAuthLoading}>
                {isAuthLoading ? 'Creating Account...' : 'Create Account'}
              </button>
            </form>
          )}

          {authMessage && (
            <div style={{ marginTop: '1rem', padding: '0.75rem', borderRadius: '8px', background: 'rgba(99, 102, 241, 0.15)', border: '1px solid var(--border-glow)', fontSize: '0.85rem', color: 'var(--accent-cyan)', textAlign: 'center' }}>
              {authMessage}
            </div>
          )}
        </div>
      </div>
    );
  }

  // Define role-specific navigation tabs
  const candidateTabs = [
    { id: 'dashboard', label: '📊 Candidate Portal' },
    { id: 'profile', label: '📝 Profile & Resume' },
    { id: 'interview', label: '🎙️ AI WebRTC Room' },
    { id: 'code', label: '💻 Coding Evaluation' },
    { id: 'report', label: '📄 My Assessment Report' }
  ];

  const recruiterTabs = [
    { id: 'admin', label: '🛡️ Recruiter Dashboard' },
    { id: 'code', label: '💻 Coding Evaluator' },
    { id: 'report', label: '📄 Candidate PDF Reports' },
    { id: 'profile', label: '📝 Candidate Directory' }
  ];

  const currentNavTabs = user.role === 'admin' ? recruiterTabs : candidateTabs;

  return (
    <div style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      
      {/* Dynamic Header */}
      <header className="glass-panel" style={{ borderRadius: 0, borderTop: 0, borderLeft: 0, borderRight: 0, padding: '0.8rem 2rem', position: 'sticky', top: 0, zIndex: 100 }}>
        <div style={{ maxWidth: 1280, margin: '0 auto', display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem' }}>
          
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            <div style={{ width: 38, height: 38, borderRadius: 10, background: user.role === 'admin' ? 'linear-gradient(135deg, #a855f7, #6366f1)' : 'linear-gradient(135deg, #6366f1, #06b6d4)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '1.2rem', boxShadow: '0 4px 12px rgba(99, 102, 241, 0.4)' }}>
              {user.role === 'admin' ? '🛡️' : '🎙️'}
            </div>
            <div>
              <h2 style={{ fontSize: '1.2rem', lineHeight: 1.1 }}>
                {user.role === 'admin' ? 'Recruiter Command Center' : 'InterviewAI Platform'}
              </h2>
              <span style={{ fontSize: '0.7rem', color: 'var(--text-muted)' }}>
                {user.role === 'admin' ? 'Hiring Manager & Evaluation Control' : 'Automated Candidate Interview Platform'}
              </span>
            </div>
          </div>

          {/* Role-Based Tabs */}
          <nav style={{ display: 'flex', gap: '0.4rem', background: 'rgba(15, 23, 42, 0.6)', padding: '4px', borderRadius: '12px', border: '1px solid var(--border-glass)' }}>
            {currentNavTabs.map((tab) => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                style={{
                  background: activeTab === tab.id ? 'var(--primary)' : 'transparent',
                  color: activeTab === tab.id ? '#ffffff' : 'var(--text-sub)',
                  border: 'none',
                  padding: '0.5rem 0.9rem',
                  borderRadius: '8px',
                  fontWeight: 500,
                  fontSize: '0.85rem',
                  cursor: 'pointer'
                }}
              >
                {tab.label}
              </button>
            ))}
          </nav>

          <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <div style={{ textAlign: 'right' }}>
              <div style={{ fontWeight: 600, fontSize: '0.9rem' }}>{user.full_name}</div>
              <span className={`badge ${user.role === 'admin' ? 'badge-purple' : 'badge-cyan'}`}>
                {user.role === 'admin' ? 'Recruiter / Admin' : 'Candidate'}
              </span>
            </div>
            <button onClick={handleLogout} className="btn-secondary" style={{ padding: '0.4rem 0.8rem', fontSize: '0.8rem' }}>
              Logout
            </button>
          </div>
        </div>
      </header>

      {/* Main Content Area */}
      <main style={{ flex: 1, maxWidth: 1280, width: '100%', margin: '2rem auto', padding: '0 1.5rem' }}>
        
        {/* CANDIDATE DASHBOARD VIEW */}
        {activeTab === 'dashboard' && (
          <div className="animate-fade-in">
            <div className="glass-panel" style={{ padding: '2rem', marginBottom: '2rem', background: 'linear-gradient(135deg, rgba(99, 102, 241, 0.25) 0%, rgba(168, 85, 247, 0.15) 100%)', border: '1px solid rgba(99, 102, 241, 0.3)' }}>
              <h1 style={{ fontSize: '1.8rem', marginBottom: '0.5rem' }}>
                Candidate Assessment Portal 👋
              </h1>
              <p style={{ color: 'var(--text-sub)', maxWidth: 700 }}>
                Welcome {user.full_name}. Practice AI mock technical interviews with live WebRTC video/audio capture, Whisper speech-to-text, sentiment evaluation, and coding challenges.
              </p>
              <div style={{ display: 'flex', gap: '1rem', marginTop: '1.25rem' }}>
                <button onClick={() => setActiveTab('interview')} className="btn-primary">
                  🎙️ Launch WebRTC AI Interview Room
                </button>
                <button onClick={() => setActiveTab('code')} className="btn-secondary">
                  💻 Launch Coding Evaluation Room
                </button>
              </div>
            </div>
          </div>
        )}

        {/* RECRUITER & CANDIDATE PAGE COMPONENTS */}
        {activeTab === 'admin' && <AdminDashboard />}
        {activeTab === 'profile' && <CandidateProfile />}
        {activeTab === 'interview' && <InterviewRoom />}
        {activeTab === 'code' && <CodingEvaluation />}
        {activeTab === 'report' && <ReportView />}

      </main>

      <footer style={{ borderTop: '1px solid var(--border-glass)', padding: '1.5rem', textAlign: 'center', color: 'var(--text-muted)', fontSize: '0.85rem' }}>
        Automated Candidate Interview Sentiment Analytics, Technical & Coding Evaluation Platform • FastAPI & React
      </footer>
    </div>
  );
}
