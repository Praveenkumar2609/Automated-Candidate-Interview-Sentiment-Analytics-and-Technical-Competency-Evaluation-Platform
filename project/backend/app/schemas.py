from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from app.models import UserRole, InterviewStatus, SentimentLabel, Recommendation

# --- AUTH SCHEMAS ---
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    role: Optional[UserRole] = UserRole.CANDIDATE

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    role: UserRole
    created_at: datetime

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

# --- CANDIDATE PROFILE SCHEMAS ---
class CandidateProfileCreate(BaseModel):
    phone: Optional[str] = None
    location: Optional[str] = None
    target_role: Optional[str] = None
    experience_years: Optional[int] = 0
    bio: Optional[str] = None

class CandidateProfileResponse(BaseModel):
    id: int
    user_id: int
    phone: Optional[str]
    location: Optional[str]
    target_role: Optional[str]
    experience_years: int
    bio: Optional[str]
    created_at: datetime
    full_name: Optional[str] = None
    email: Optional[str] = None

    class Config:
        from_attributes = True

# --- INTERVIEW & QUESTION SCHEMAS ---
class QuestionCreate(BaseModel):
    question_text: str
    expected_answer: str
    domain: Optional[str] = "General Technical"
    weight: Optional[float] = 1.0
    timer_seconds: Optional[int] = 120

class QuestionResponse(QuestionCreate):
    id: int
    interview_id: int

    class Config:
        from_attributes = True

class InterviewCreate(BaseModel):
    title: str
    role: str
    duration_minutes: Optional[int] = 30
    questions: Optional[List[QuestionCreate]] = []

class InterviewResponse(BaseModel):
    id: int
    title: str
    role: str
    status: InterviewStatus
    created_by: int
    duration_minutes: int
    created_at: datetime
    questions: List[QuestionResponse] = []

    class Config:
        from_attributes = True

# --- ANSWER & EVALUATION SCHEMAS ---
class AnswerSubmit(BaseModel):
    interview_id: int
    question_id: int
    text_response: Optional[str] = None
    duration_seconds: Optional[int] = 0

class AnswerEvaluationResponse(BaseModel):
    answer_id: int
    question_id: int
    transcript: str
    sentiment_label: SentimentLabel
    sentiment_score: float
    confidence_score: float
    communication_score: float
    semantic_similarity: float
    technical_score: float
    feedback: str

# --- REPORT SCHEMAS ---
class ReportResponse(BaseModel):
    id: int
    interview_id: int
    candidate_id: int
    overall_score: float
    technical_avg: float
    communication_avg: float
    confidence_avg: float
    recommendation: Recommendation
    pdf_path: Optional[str]
    generated_at: datetime

    class Config:
        from_attributes = True

# --- ADMIN ANALYTICS SCHEMAS ---
class AdminAnalyticsResponse(BaseModel):
    total_candidates: int
    total_interviews: int
    completed_interviews: int
    average_overall_score: float
    sentiment_distribution: dict
    top_candidates: List[dict]
