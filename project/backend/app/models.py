from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Float, DateTime, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
import enum

from app.database import Base

class UserRole(str, enum.Enum):
    CANDIDATE = "candidate"
    ADMIN = "admin"

class InterviewStatus(str, enum.Enum):
    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

class SentimentLabel(str, enum.Enum):
    POSITIVE = "Positive"
    NEUTRAL = "Neutral"
    NEGATIVE = "Negative"

class Recommendation(str, enum.Enum):
    SELECT = "Select"
    HOLD = "Hold"
    REJECT = "Reject"

# 1. Users Model
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    role = Column(SQLEnum(UserRole), default=UserRole.CANDIDATE, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    candidate_profile = relationship("Candidate", back_populates="user", uselist=False, cascade="all, delete-orphan")
    interviews_created = relationship("Interview", back_populates="creator", cascade="all, delete-orphan")

# 2. Candidates Model
class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    phone = Column(String(50), nullable=True)
    location = Column(String(255), nullable=True)
    target_role = Column(String(100), nullable=True)
    experience_years = Column(Integer, default=0)
    bio = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="candidate_profile")
    resumes = relationship("Resume", back_populates="candidate", cascade="all, delete-orphan")
    answers = relationship("InterviewAnswer", back_populates="candidate", cascade="all, delete-orphan")
    reports = relationship("Report", back_populates="candidate", cascade="all, delete-orphan")

# 3. Resumes Model
class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)
    candidate_id = Column(Integer, ForeignKey("candidates.id", ondelete="CASCADE"), nullable=False)
    filename = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)
    parsed_skills = Column(Text, nullable=True)
    uploaded_at = Column(DateTime, default=datetime.utcnow)

    candidate = relationship("Candidate", back_populates="resumes")

# 4. Interviews Model
class Interview(Base):
    __tablename__ = "interviews"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    role = Column(String(100), nullable=False)
    status = Column(SQLEnum(InterviewStatus), default=InterviewStatus.SCHEDULED)
    created_by = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    duration_minutes = Column(Integer, default=30)
    created_at = Column(DateTime, default=datetime.utcnow)

    creator = relationship("User", back_populates="interviews_created")
    questions = relationship("InterviewQuestion", back_populates="interview", cascade="all, delete-orphan")
    answers = relationship("InterviewAnswer", back_populates="interview", cascade="all, delete-orphan")
    reports = relationship("Report", back_populates="interview", cascade="all, delete-orphan")

# 5. Interview Questions Model
class InterviewQuestion(Base):
    __tablename__ = "interview_questions"

    id = Column(Integer, primary_key=True, index=True)
    interview_id = Column(Integer, ForeignKey("interviews.id", ondelete="CASCADE"), nullable=False)
    question_text = Column(Text, nullable=False)
    expected_answer = Column(Text, nullable=False)
    domain = Column(String(100), default="General Technical")
    weight = Column(Float, default=1.0)
    timer_seconds = Column(Integer, default=120)

    interview = relationship("Interview", back_populates="questions")
    answers = relationship("InterviewAnswer", back_populates="question", cascade="all, delete-orphan")

# 6. Interview Answers Model
class InterviewAnswer(Base):
    __tablename__ = "interview_answers"

    id = Column(Integer, primary_key=True, index=True)
    interview_id = Column(Integer, ForeignKey("interviews.id", ondelete="CASCADE"), nullable=False)
    candidate_id = Column(Integer, ForeignKey("candidates.id", ondelete="CASCADE"), nullable=False)
    question_id = Column(Integer, ForeignKey("interview_questions.id", ondelete="CASCADE"), nullable=False)
    audio_file_path = Column(String(500), nullable=True)
    text_response = Column(Text, nullable=True)
    duration_seconds = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

    interview = relationship("Interview", back_populates="answers")
    candidate = relationship("Candidate", back_populates="answers")
    question = relationship("InterviewQuestion", back_populates="answers")
    transcript = relationship("Transcript", back_populates="answer", uselist=False, cascade="all, delete-orphan")
    sentiment = relationship("SentimentResult", back_populates="answer", uselist=False, cascade="all, delete-orphan")
    technical_score = relationship("TechnicalScore", back_populates="answer", uselist=False, cascade="all, delete-orphan")

# 7. Transcripts Model
class Transcript(Base):
    __tablename__ = "transcripts"

    id = Column(Integer, primary_key=True, index=True)
    answer_id = Column(Integer, ForeignKey("interview_answers.id", ondelete="CASCADE"), unique=True, nullable=False)
    raw_transcript = Column(Text, nullable=False)
    word_count = Column(Integer, default=0)
    confidence_score = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)

    answer = relationship("InterviewAnswer", back_populates="transcript")

# 8. Sentiment Results Model
class SentimentResult(Base):
    __tablename__ = "sentiment_results"

    id = Column(Integer, primary_key=True, index=True)
    answer_id = Column(Integer, ForeignKey("interview_answers.id", ondelete="CASCADE"), unique=True, nullable=False)
    sentiment_label = Column(SQLEnum(SentimentLabel), nullable=False, default=SentimentLabel.NEUTRAL)
    sentiment_score = Column(Float, default=0.0)
    confidence_score = Column(Float, default=0.0)
    communication_score = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)

    answer = relationship("InterviewAnswer", back_populates="sentiment")

# 9. Technical Scores Model
class TechnicalScore(Base):
    __tablename__ = "technical_scores"

    id = Column(Integer, primary_key=True, index=True)
    answer_id = Column(Integer, ForeignKey("interview_answers.id", ondelete="CASCADE"), unique=True, nullable=False)
    semantic_similarity = Column(Float, default=0.0)
    technical_score = Column(Float, default=0.0)
    feedback = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    answer = relationship("InterviewAnswer", back_populates="technical_score")

# 10. Reports Model
class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    interview_id = Column(Integer, ForeignKey("interviews.id", ondelete="CASCADE"), nullable=False)
    candidate_id = Column(Integer, ForeignKey("candidates.id", ondelete="CASCADE"), nullable=False)
    overall_score = Column(Float, default=0.0)
    technical_avg = Column(Float, default=0.0)
    communication_avg = Column(Float, default=0.0)
    confidence_avg = Column(Float, default=0.0)
    recommendation = Column(SQLEnum(Recommendation), default=Recommendation.HOLD)
    pdf_path = Column(String(500), nullable=True)
    generated_at = Column(DateTime, default=datetime.utcnow)

    interview = relationship("Interview", back_populates="reports")
    candidate = relationship("Candidate", back_populates="reports")
