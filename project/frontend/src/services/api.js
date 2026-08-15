import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 5000
});

// Interceptor to attach JWT token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
}, (error) => Promise.reject(error));

export const authService = {
  register: async (userData) => {
    const res = await api.post('/auth/register', userData);
    if (res.data.access_token) {
      localStorage.setItem('access_token', res.data.access_token);
    }
    return res.data;
  },
  login: async (credentials) => {
    const res = await api.post('/auth/login', credentials);
    if (res.data.access_token) {
      localStorage.setItem('access_token', res.data.access_token);
    }
    return res.data;
  },
  getMe: async () => {
    const res = await api.get('/auth/me');
    return res.data;
  }
};

export const candidateService = {
  getProfile: async () => {
    const res = await api.get('/candidates/profile');
    return res.data;
  },
  updateProfile: async (profileData) => {
    const res = await api.post('/candidates/profile', profileData);
    return res.data;
  },
  uploadResume: async (file) => {
    const formData = new FormData();
    formData.append('file', file);
    const res = await api.post('/candidates/resume', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    return res.data;
  }
};

export const interviewService = {
  createInterview: async (interviewData) => {
    const res = await api.post('/interviews', interviewData);
    return res.data;
  },
  getInterview: async (id) => {
    const res = await api.get(`/interviews/${id}`);
    return res.data;
  },
  submitAnswer: async (interviewId, questionId, textResponse, audioBlob = null, duration = 120) => {
    const formData = new FormData();
    formData.append('question_id', questionId);
    if (textResponse) formData.append('text_response', textResponse);
    formData.append('duration_seconds', duration);
    if (audioBlob) {
      formData.append('audio_file', audioBlob, `recording_${Date.now()}.webm`);
    }

    const res = await api.post(`/interviews/${interviewId}/record-answer`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    return res.data;
  },
  evaluateCode: async (codeText, language = 'python', problemTitle = 'Two Sum Solution') => {
    const res = await api.post('/interviews/evaluate-code', {
      code_text: codeText,
      language,
      problem_title: problemTitle
    });
    return res.data;
  }
};

export const reportService = {
  getReport: async (interviewId) => {
    const res = await api.get(`/reports/${interviewId}`);
    return res.data;
  },
  getAdminAnalytics: async () => {
    const res = await api.get('/admin/analytics');
    return res.data;
  },
  searchCandidates: async (query = '') => {
    const res = await api.get('/admin/candidates', { params: { query } });
    return res.data;
  }
};

export default api;
