from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, Interview, InterviewQuestion, InterviewStatus
from app.schemas import InterviewCreate, InterviewResponse, QuestionCreate, QuestionResponse
from app.auth.security import get_current_user

router = APIRouter(prefix="/interviews", tags=["Interview Management"])

AI_QUESTION_BANKS = {
    "Frontend Engineer": [
        ("How do you optimize state management and rendering performance in React applications?", "Use memoization (React.memo, useMemo), keep state local, and avoid inline arrow functions in tight loops.", "Frontend Architecture", 120),
        ("Explain how browser event loop handles macrotasks and microtasks.", "Microtasks (Promises, queueMicrotask) run before the next macrotask (setTimeout, I/O) within the event loop tick.", "JavaScript Core", 90),
        ("What strategy do you use for CSS modularity and responsive web performance?", "Utility classes, CSS variables, container queries, and critical CSS inline loading.", "CSS & Performance", 90)
    ],
    "Backend Engineer": [
        ("How do you design REST API endpoints for high reliability and handle rate limiting?", "Use HTTP status codes, structured JSON error bodies, idempotent methods, and Redis token bucket rate limiting.", "API Architecture", 120),
        ("Compare relational database indexing B-trees vs hash indexes.", "B-trees support range queries and inequality operators; Hash indexes offer O(1) exact equality lookup but no ordering.", "Database Systems", 100),
        ("Describe how you prevent SQL injection and secure sensitive database connections.", "Use parameterized queries / ORM prepared statements, connection pooling, and environment secrets.", "Security", 90)
    ]
}

@router.post("", response_model=InterviewResponse, status_code=status.HTTP_201_CREATED)
def create_interview(
    interview_in: InterviewCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    interview = Interview(
        title=interview_in.title,
        role=interview_in.role,
        duration_minutes=interview_in.duration_minutes,
        created_by=current_user.id,
        status=InterviewStatus.SCHEDULED
    )
    db.add(interview)
    db.commit()
    db.refresh(interview)

    # Attach custom questions or generate AI questions if empty
    questions_to_add = interview_in.questions
    if not questions_to_add:
        default_q = AI_QUESTION_BANKS.get(interview_in.role, AI_QUESTION_BANKS["Frontend Engineer"])
        for text, exp, dom, timer in default_q:
            q = InterviewQuestion(
                interview_id=interview.id,
                question_text=text,
                expected_answer=exp,
                domain=dom,
                timer_seconds=timer
            )
            db.add(q)
    else:
        for q_in in questions_to_add:
            q = InterviewQuestion(
                interview_id=interview.id,
                question_text=q_in.question_text,
                expected_answer=q_in.expected_answer,
                domain=q_in.domain,
                timer_seconds=q_in.timer_seconds
            )
            db.add(q)

    db.commit()
    db.refresh(interview)
    return interview

@router.get("", response_model=List[InterviewResponse])
def list_interviews(db: Session = Depends(get_db)):
    return db.query(Interview).all()

@router.get("/{interview_id}", response_model=InterviewResponse)
def get_interview(interview_id: int, db: Session = Depends(get_db)):
    interview = db.query(Interview).filter(Interview.id == interview_id).first()
    if not interview:
        raise HTTPException(status_code=404, detail="Interview session not found.")
    return interview
