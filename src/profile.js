function createProfileStore() {
  return {
    profiles: []
  };
}

function saveCandidateProfile(store, userId, profileData) {
  const existingIndex = store.profiles.findIndex((profile) => profile.userId === userId);
  const profile = {
    userId,
    fullName: profileData.fullName || '',
    phone: profileData.phone || '',
    location: profileData.location || '',
    resume: profileData.resume || null,
    skills: profileData.skills || [],
    experience: profileData.experience || '',
    jobRole: profileData.jobRole || ''
  };

  if (existingIndex >= 0) {
    store.profiles[existingIndex] = profile;
  } else {
    store.profiles.push(profile);
  }

  return profile;
}

function getCandidateProfile(store, userId) {
  return store.profiles.find((profile) => profile.userId === userId) || null;
}

module.exports = {
  createProfileStore,
  saveCandidateProfile,
  getCandidateProfile
};
