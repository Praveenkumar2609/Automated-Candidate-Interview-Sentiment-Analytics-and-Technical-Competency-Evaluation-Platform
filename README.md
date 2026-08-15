# Automated Candidate Interview Sentiment Analytics and Technical Competency Evaluation Platform

A full-stack AI platform built with **Python FastAPI**, **SQLAlchemy ORM (MySQL / SQLite)**, **React (Vite)**, **Whisper Speech-to-Text**, **Hugging Face Sentiment Analysis**, **Sentence Transformers Semantic Scoring**, **WebRTC Audio/Video Capture**, and **Chart.js Recruiter Analytics**.

---

## 🚀 Key Modules & System Architecture

| Module | Feature Name | Description & Tech Stack |
| :--- | :--- | :--- |
| **Module 1** | User Authentication | Candidate & Admin Registration, Login with JWT, Password Hashing (Bcrypt), Role-Based Access Control |
| **Module 2** | Candidate Profile | Profile management, PDF Resume Upload, Skills indexing & target role assignment |
| **Module 3** | Interview Management | Recruiter interview creation, AI dynamic technical question generation, question timer |
| **Module 4** | Video & Audio Capture | WebRTC browser webcam preview, live microphone recording, audio chunk exporter |
| **Module 5** | Speech-to-Text | OpenAI Whisper speech recognition engine converting candidate responses to text transcript |
| **Module 6** | Sentiment Analysis | Hugging Face NLP model classifying Positive, Neutral, Negative, Confidence score & Communication clarity |
| **Module 7** | Technical Evaluation | Sentence Transformers semantic similarity comparing answers to expected answers with technical score out of 100 & AI advice |
| **Module 8** | Performance Scoring | Aggregate score computation (Technical 50%, Communication 30%, Confidence 20%) & Candidate ranking |
| **Module 9** | Report Generation | Summary report with strengths/weaknesses and PDF export using ReportLab |
| **Module 10** | Admin Dashboard | Candidate search, score comparison, question management, Chart.js analytics dashboard |

---

## 🗄️ Database Tables (`database/schema.sql` & SQLAlchemy)

1. `users`: User accounts, emails, Bcrypt hashed passwords, and roles (`candidate`, `admin`).
2. `candidates`: Extended candidate profiles, locations, roles, experience.
3. `resumes`: PDF resume file paths and parsed skills.
4. `interviews`: Scheduled and completed interview sessions.
5. `interview_questions`: Technical questions, expected answers, domains, and timers.
6. `interview_answers`: Candidate text & recorded WebRTC audio responses.
7. `transcripts`: Whisper speech-to-text transcript output and word count.
8. `sentiment_results`: Hugging Face sentiment label, sentiment score, communication score.
9. `technical_scores`: Sentence Transformers semantic similarity score, technical grade out of 100, and AI feedback.
10. `reports`: Overall candidate score, recommendation (`Select`, `Hold`, `Reject`), and ReportLab PDF path.

---

## 🛠️ Project Structure

```
project/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   └── WebRTCRecorder.jsx
│   │   ├── pages/
│   │   │   ├── CandidateProfile.jsx
│   │   │   ├── InterviewRoom.jsx
│   │   │   ├── ReportView.jsx
│   │   │   └── AdminDashboard.jsx
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   └── package.json
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── auth.py
│   │   │   ├── candidates.py
│   │   │   ├── interviews.py
│   │   │   ├── evaluation.py
│   │   │   ├── reports.py
│   │   │   └── admin.py
│   │   ├── ai/
│   │   │   ├── speech_to_text.py
│   │   │   ├── sentiment.py
│   │   │   ├── competency.py
│   │   │   └── report_generator.py
│   │   ├── auth/
│   │   │   └── security.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── main.py
│   ├── uploads/
│   └── requirements.txt
│
├── database/
│   └── schema.sql
└── README.md
```

---

## 💻 Running the Application

### 1. Backend Setup (FastAPI & SQLAlchemy)
```bash
cd project/backend
pip install -r requirements.txt
python -m app.main
```
Backend API server runs on: `http://localhost:8000` (Interactive API documentation available at `http://localhost:8000/docs`).

### 2. Frontend Setup (React & Vite)
```bash
cd project/frontend
npm install
npm run dev
```
Frontend web application runs on: `http://localhost:5173`
