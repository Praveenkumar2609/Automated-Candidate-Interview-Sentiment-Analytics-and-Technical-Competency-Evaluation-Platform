import os
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, Candidate, Resume
from app.schemas import CandidateProfileCreate, CandidateProfileResponse
from app.auth.security import get_current_user

router = APIRouter(prefix="/candidates", tags=["Candidate Profile"])

UPLOAD_DIR = "uploads/resumes"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.get("/profile", response_model=CandidateProfileResponse)
def get_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(Candidate).filter(Candidate.user_id == current_user.id).first()
    if not profile:
        profile = Candidate(user_id=current_user.id, target_role="Software Engineer")
        db.add(profile)
        db.commit()
        db.refresh(profile)

    res = CandidateProfileResponse.from_orm(profile)
    res.full_name = current_user.full_name
    res.email = current_user.email
    return res

@router.post("/profile", response_model=CandidateProfileResponse)
def update_profile(
    profile_in: CandidateProfileCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(Candidate).filter(Candidate.user_id == current_user.id).first()
    if not profile:
        profile = Candidate(user_id=current_user.id)
        db.add(profile)

    for field, value in profile_in.dict(exclude_unset=True).items():
        setattr(profile, field, value)

    db.commit()
    db.refresh(profile)

    res = CandidateProfileResponse.from_orm(profile)
    res.full_name = current_user.full_name
    res.email = current_user.email
    return res

@router.post("/resume", status_code=status.HTTP_201_CREATED)
async def upload_resume(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF resume files are accepted.")

    profile = db.query(Candidate).filter(Candidate.user_id == current_user.id).first()
    if not profile:
        profile = Candidate(user_id=current_user.id)
        db.add(profile)
        db.commit()

    file_path = os.path.join(UPLOAD_DIR, f"user_{current_user.id}_{file.filename}")
    with open(file_path, "wb") as buffer:
        content = await file.read()
        buffer.write(content)

    resume_entry = Resume(
        candidate_id=profile.id,
        filename=file.filename,
        file_path=file_path,
        parsed_skills="React, Node.js, Python, SQL, REST APIs"
    )
    db.add(resume_entry)
    db.commit()
    db.refresh(resume_entry)

    return {
        "message": "Resume uploaded successfully.",
        "filename": file.filename,
        "parsed_skills": resume_entry.parsed_skills
    }
