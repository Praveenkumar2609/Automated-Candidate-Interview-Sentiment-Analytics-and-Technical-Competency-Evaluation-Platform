const test = require('node:test');
const assert = require('node:assert/strict');
const { createProfileStore, saveCandidateProfile, getCandidateProfile } = require('../src/profile');

test('saveCandidateProfile stores personal details, skills, resume metadata and job role', () => {
  const store = createProfileStore();
  const profile = saveCandidateProfile(store, 'user-1', {
    fullName: 'Nina Chen',
    phone: '555-1234',
    location: 'Seattle',
    resume: {
      fileName: 'nina_cv.pdf',
      originalName: 'nina_cv.pdf',
      size: 1200,
      uploadedAt: '2026-07-18T10:00:00.000Z'
    },
    skills: ['JavaScript', 'Node.js'],
    experience: '3 years in product engineering',
    jobRole: 'Frontend Engineer'
  });

  assert.equal(profile.fullName, 'Nina Chen');
  assert.equal(profile.skills.length, 2);
  assert.equal(profile.jobRole, 'Frontend Engineer');
  assert.equal(profile.resume.fileName, 'nina_cv.pdf');
});

test('getCandidateProfile returns the stored profile for a user', () => {
  const store = createProfileStore();
  saveCandidateProfile(store, 'user-2', {
    fullName: 'Ava Singh',
    phone: '555-9876',
    location: 'Austin',
    skills: ['Python', 'SQL'],
    experience: '2 years in data analytics',
    jobRole: 'Data Analyst'
  });

  const profile = getCandidateProfile(store, 'user-2');
  assert.equal(profile.fullName, 'Ava Singh');
  assert.equal(profile.jobRole, 'Data Analyst');
});
