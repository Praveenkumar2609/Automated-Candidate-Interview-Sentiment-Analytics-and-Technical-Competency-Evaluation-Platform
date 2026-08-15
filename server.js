const express = require('express');
const cors = require('cors');
const session = require('express-session');
const { createAuthStore, registerUser, authenticateUser } = require('./src/auth');
const { createProfileStore, saveCandidateProfile, getCandidateProfile } = require('./src/profile');

const app = express();
const port = process.env.PORT || 3000;
const authStore = createAuthStore();
const profileStore = createProfileStore();

app.use(cors());
app.use(express.json());
app.use(session({
  secret: 'interview-platform-secret',
  resave: false,
  saveUninitialized: false
}));

app.use(express.static('public'));

app.get('/', (req, res) => {
  res.sendFile('index.html', { root: 'public' });
});

app.post('/api/register', async (req, res) => {
  const result = await registerUser(authStore, req.body);
  if (!result.success) {
    return res.status(400).json(result);
  }

  req.session.user = result.user;
  return res.status(201).json(result);
});

app.post('/api/login', async (req, res) => {
  const result = await authenticateUser(authStore, req.body.email, req.body.password);
  if (!result.success) {
    return res.status(401).json(result);
  }

  req.session.user = result.user;
  return res.json(result);
});

app.get('/api/me', (req, res) => {
  if (!req.session.user) {
    return res.status(401).json({ success: false, message: 'Not authenticated' });
  }

  return res.json({ success: true, user: req.session.user });
});

app.post('/api/profile', (req, res) => {
  if (!req.session.user) {
    return res.status(401).json({ success: false, message: 'Not authenticated' });
  }

  const profile = saveCandidateProfile(profileStore, req.session.user.id, req.body);
  return res.status(201).json({ success: true, profile });
});

app.get('/api/profile', (req, res) => {
  if (!req.session.user) {
    return res.status(401).json({ success: false, message: 'Not authenticated' });
  }

  const profile = getCandidateProfile(profileStore, req.session.user.id);
  return res.json({ success: true, profile });
});

app.listen(port, () => {
  console.log(`Server running on http://localhost:${port}`);
});
