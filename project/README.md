# Automated Candidate Interview Sentiment Analytics and Technical Competency Evaluation Platform

This project is a full-stack starter implementation for an AI-assisted hiring platform.

## Structure
- frontend/: React + Vite application
- backend/: FastAPI + SQLAlchemy + JWT authentication
- database/: SQL schema starter

## Backend setup
1. Install Python dependencies:
   `pip install -r backend/requirements.txt`
2. Create a MySQL database named `interview_ai`.
3. Start the API:
   `uvicorn app.main:app --reload --app-dir backend`

## Frontend setup
1. Install frontend dependencies:
   `npm install`
2. Start Vite:
   `npm run dev`

## Notes
- The current implementation includes authentication endpoints and a React registration form.
- Future modules will add profile management, AI interview generation, speech-to-text, sentiment analysis, and reporting.
