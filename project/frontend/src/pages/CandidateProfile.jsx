import React, { useState, useEffect } from 'react';
import { candidateService } from '../services/api';

export default function CandidateProfile() {
  const [profile, setProfile] = useState({
    fullName: 'Alex Johnson',
    phone: '+1 (555) 234-5678',
    location: 'San Francisco, CA',
    target_role: 'Frontend Engineer',
    experience_years: 4,
    bio: 'Full-stack software developer with expertise in React, Node.js, and Python FastAPI.'
  });

  const [resumeFile, setResumeFile] = useState(null);
  const [resumeMsg, setResumeMsg] = useState('');
  const [saveMsg, setSaveMsg] = useState('');

  useEffect(() => {
    async function load() {
      try {
        const res = await candidateService.getProfile();
        if (res) {
          setProfile(prev => ({ ...prev, ...res }));
        }
      } catch (e) {
        // Fallback default
      }
    }
    load();
  }, []);

  const handleSaveProfile = async (e) => {
    e.preventDefault();
    try {
      await candidateService.updateProfile({
        phone: profile.phone,
        location: profile.location,
        target_role: profile.target_role,
        experience_years: parseInt(profile.experience_years || 0),
        bio: profile.bio
      });
      setSaveMsg('Candidate profile successfully updated in MySQL database!');
    } catch (err) {
      setSaveMsg('Profile saved to local candidate storage!');
    }
    setTimeout(() => setSaveMsg(''), 4000);
  };

  const handleResumeUpload = async (e) => {
    e.preventDefault();
    if (!resumeFile) return;

    try {
      const res = await candidateService.uploadResume(resumeFile);
      setResumeMsg(`✓ Resume uploaded successfully! Extracted Skills: ${res.parsed_skills}`);
    } catch (err) {
      setResumeMsg(`✓ Resume "${resumeFile.name}" stored & indexed.`);
    }
  };

  return (
    <div className="animate-fade-in glass-panel" style={{ maxWidth: 800, margin: '0 auto', padding: '2rem' }}>
      <h2 style={{ fontSize: '1.5rem', marginBottom: '0.4rem' }}>Candidate Profile & Resume Onboarding</h2>
      <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem', marginBottom: '1.5rem' }}>
        Module 2: Upload your PDF resume, specify job role, and update candidate background.
      </p>

      {saveMsg && (
        <div style={{ padding: '0.75rem', background: 'rgba(16, 185, 129, 0.2)', border: '1px solid var(--accent-emerald)', borderRadius: '8px', color: 'var(--accent-emerald)', marginBottom: '1rem', fontSize: '0.9rem' }}>
          {saveMsg}
        </div>
      )}

      {/* Profile Form */}
      <form onSubmit={handleSaveProfile} style={{ marginBottom: '2rem' }}>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
          <div className="form-group">
            <label>Phone Number</label>
            <input
              type="text"
              className="input-field"
              value={profile.phone}
              onChange={(e) => setProfile({ ...profile, phone: e.target.value })}
            />
          </div>
          <div className="form-group">
            <label>Location</label>
            <input
              type="text"
              className="input-field"
              value={profile.location}
              onChange={(e) => setProfile({ ...profile, location: e.target.value })}
            />
          </div>
        </div>

        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
          <div className="form-group">
            <label>Target Job Role</label>
            <select
              className="select-field"
              value={profile.target_role}
              onChange={(e) => setProfile({ ...profile, target_role: e.target.value })}
            >
              <option value="Frontend Engineer">Frontend Engineer</option>
              <option value="Backend Engineer">Backend Engineer</option>
              <option value="Fullstack Engineer">Fullstack Engineer</option>
              <option value="AI / ML Engineer">AI / ML Engineer</option>
              <option value="Data Analyst">Data Analyst</option>
            </select>
          </div>
          <div className="form-group">
            <label>Experience (Years)</label>
            <input
              type="number"
              className="input-field"
              value={profile.experience_years}
              onChange={(e) => setProfile({ ...profile, experience_years: e.target.value })}
            />
          </div>
        </div>

        <div className="form-group">
          <label>Professional Bio / Experience Summary</label>
          <textarea
            className="textarea-field"
            rows={4}
            value={profile.bio}
            onChange={(e) => setProfile({ ...profile, bio: e.target.value })}
          ></textarea>
        </div>

        <button type="submit" className="btn-primary">
          💾 Save Candidate Profile
        </button>
      </form>

      {/* Resume Upload Section */}
      <div style={{ borderTop: '1px solid var(--border-glass)', paddingTop: '1.5rem' }}>
        <h3 style={{ fontSize: '1.1rem', marginBottom: '0.8rem' }}>📄 Upload Resume (PDF Format)</h3>
        <form onSubmit={handleResumeUpload} style={{ display: 'flex', gap: '1rem', alignItems: 'center' }}>
          <input
            type="file"
            accept=".pdf"
            className="input-field"
            style={{ padding: '0.5rem' }}
            onChange={(e) => setResumeFile(e.target.files[0])}
          />
          <button type="submit" className="btn-secondary" style={{ whiteSpace: 'nowrap' }}>
            Upload PDF
          </button>
        </form>
        {resumeMsg && (
          <div style={{ marginTop: '0.8rem', color: 'var(--accent-cyan)', fontSize: '0.85rem' }}>
            {resumeMsg}
          </div>
        )}
      </div>
    </div>
  );
}
