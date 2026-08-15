import os
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, Candidate, Interview, InterviewQuestion, InterviewAnswer, Transcript, SentimentResult, TechnicalScore
from app.schemas import AnswerEvaluationResponse
from app.auth.security import get_current_user
from app.ai.speech_to_text import transcribe_audio
from app.ai.sentiment import analyze_sentiment
from app.ai.competency import evaluate_technical_competency
from app.ai.code_evaluator import evaluate_code_submission

router = APIRouter(prefix="/interviews", tags=["Evaluation Engine"])

AUDIO_UPLOAD_DIR = "uploads/audio"
os.makedirs(AUDIO_UPLOAD_DIR, exist_ok=True)

class CodeSubmissionRequest(BaseModel):
    code_text: str
    language: str = "python"
    problem_title: Optional[str] = "Two Sum Solution"

@router.post("/evaluate-code")
def evaluate_code(
    body: CodeSubmissionRequest,
    current_user: User = Depends(get_current_user)
):
    return evaluate_code_submission(
        code_text=body.code_text,
        language=body.language,
        problem_title=body.problem_title
    )

@router.post("/{interview_id}/record-answer", response_model=AnswerEvaluationResponse)
async def record_and_evaluate_answer(
    interview_id: int,
    question_id: int = Form(...),
    text_response: Optional[str] = Form(None),
    duration_seconds: Optional[int] = Form(120),
    audio_file: Optional[UploadFile] = File(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    interview = db.query(Interview).filter(Interview.id == interview_id).first()
    if not interview:
        raise HTTPException(status_code=404, detail="Interview not found.")

    question = db.query(InterviewQuestion).filter(InterviewQuestion.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found.")

    candidate = db.query(Candidate).filter(Candidate.user_id == current_user.id).first()
    if not candidate:
        candidate = Candidate(user_id=current_user.id)
        db.add(candidate)
        db.commit()
        db.refresh(candidate)

    audio_path = None
    if audio_file:
        audio_path = os.path.join(AUDIO_UPLOAD_DIR, f"ans_{current_user.id}_{question_id}_{audio_file.filename}")
        with open(audio_path, "wb") as buffer:
            content = await audio_file.read()
            buffer.write(content)

    answer = InterviewAnswer(
        interview_id=interview_id,
        candidate_id=candidate.id,
        question_id=question_id,
        audio_file_path=audio_path,
        text_response=text_response,
        duration_seconds=duration_seconds
    )
    db.add(answer)
    db.commit()
    db.refresh(answer)

    # Speech-to-Text via Whisper
    stt_res = transcribe_audio(audio_file_path=audio_path, fallback_text=text_response)
    transcript_record = Transcript(
        answer_id=answer.id,
        raw_transcript=stt_res["raw_transcript"],
        word_count=stt_res["word_count"],
        confidence_score=stt_res["confidence_score"]
    )
    db.add(transcript_record)

    # Sentiment Analysis via Hugging Face
    sent_res = analyze_sentiment(stt_res["raw_transcript"])
    sentiment_record = SentimentResult(
        answer_id=answer.id,
        sentiment_label=sent_res["sentiment_label"],
        sentiment_score=sent_res["sentiment_score"],
        confidence_score=sent_res["confidence_score"],
        communication_score=sent_res["communication_score"]
    )
    db.add(sentiment_record)

    # Technical Competency Evaluation
    comp_res = evaluate_technical_competency(
        candidate_answer=stt_res["raw_transcript"],
        expected_answer=question.expected_answer
    )
    tech_record = TechnicalScore(
        answer_id=answer.id,
        semantic_similarity=comp_res["semantic_similarity"],
        technical_score=comp_res["technical_score"],
        feedback=comp_res["feedback"]
    )
    db.add(tech_record)

    db.commit()

    return {
        "answer_id": answer.id,
        "question_id": question_id,
        "transcript": stt_res["raw_transcript"],
        "sentiment_label": sent_res["sentiment_label"],
        "sentiment_score": sent_res["sentiment_score"],
        "confidence_score": sent_res["confidence_score"],
        "communication_score": sent_res["communication_score"],
        "semantic_similarity": comp_res["semantic_similarity"],
        "technical_score": comp_res["technical_score"],
        "feedback": comp_res["feedback"]
    }
