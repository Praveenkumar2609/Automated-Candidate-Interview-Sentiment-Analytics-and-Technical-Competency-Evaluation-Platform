import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.database import Base, engine
from app.api import auth, candidates, interviews, evaluation, reports, admin

# Create uploads directory structure
os.makedirs("uploads/resumes", exist_ok=True)
os.makedirs("uploads/audio", exist_ok=True)
os.makedirs("uploads/reports", exist_ok=True)

# Create database tables automatically
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Automated Candidate Interview Sentiment Analytics and Technical Competency Evaluation Platform",
    version="1.0.0",
    description="Full-stack AI platform combining Speech-to-Text, Sentiment Analysis, Technical Semantic Scoring, and PDF Reporting."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static file serving for uploaded files
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# API Routers
app.include_router(auth.router, prefix="/api")
app.include_router(candidates.router, prefix="/api")
app.include_router(interviews.router, prefix="/api")
app.include_router(evaluation.router, prefix="/api")
app.include_router(reports.router, prefix="/api")
app.include_router(admin.router, prefix="/api")

@app.get("/")
def read_root():
    return {
        "status": "online",
        "platform": "Automated Candidate Interview Sentiment Analytics and Technical Competency Evaluation Platform",
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=False)
