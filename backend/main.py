# backend/main.py
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, HttpUrl
from sqlalchemy.orm import Session
from typing import Dict, Any, List

from dotenv import load_dotenv
load_dotenv()  # Load .env before importing DB engine

from database import SessionLocal, create_tables, Quiz
from scraper import scrape_wikipedia
from llm_quiz_generator import create_quiz_from_article

import json

# Create DB tables on startup
create_tables()

app = FastAPI(title="AI WikiQuiz Generator - Backend")

# -----------------------
# CORS CONFIG (Frontend)
# -----------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # In production, restrict to frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------
# DATABASE SESSION
# -----------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -----------------------
# Pydantic Models
# -----------------------
class GenerateRequest(BaseModel):
    url: HttpUrl


class GenerateResponse(BaseModel):
    quiz_id: int
    url: HttpUrl
    title: str
    quiz: Dict[str, Any]


# -----------------------
# ROOT / TEST ENDPOINTS
# -----------------------
@app.get("/", status_code=200)
def read_root():
    return {"message": "Backend is running successfully!"}


@app.get("/test-scrape", status_code=200)
def test_scraper(url: str):
    try:
        title, content = scrape_wikipedia(url)
        return {
            "title": title,
            "content_preview": content[:500] + "..."
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/test-save", status_code=201)
def save_test_quiz(db: Session = Depends(get_db)):
    sample_data = {"summary": "This is a sample quiz.", "questions": []}
    quiz = Quiz(
        url="https://example.com",
        title="Sample Quiz",
        scraped_content="Sample scraped content",
        full_quiz_data=json.dumps(sample_data),
    )
    db.add(quiz)
    db.commit()
    db.refresh(quiz)
    return {"message": "Sample quiz saved!", "quiz_id": quiz.id}


# -----------------------------
# REAL AI QUIZ GENERATOR
# -----------------------------
@app.post("/generate", response_model=GenerateResponse, status_code=201)
def generate_quiz(request: GenerateRequest, db: Session = Depends(get_db)):

    url = str(request.url)

    # STEP 1: SCRAPE WIKIPEDIA
    try:
        title, cleaned_text = scrape_wikipedia(url)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Scraper error: {e}")

    if not cleaned_text or len(cleaned_text.strip()) < 50:
        raise HTTPException(status_code=422, detail="Article content is too short.")

    # STEP 2: GENERATE QUIZ VIA GEMINI
    try:
        quiz_data = create_quiz_from_article(
            article_title=title,
            article_text=cleaned_text
        )
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"LLM error: {e}")

    # STEP 3: SAVE TO DB
    try:
        quiz_record = Quiz(
            url=url,
            title=quiz_data.get("title", title),
            scraped_content=cleaned_text,
            full_quiz_data=json.dumps(quiz_data, ensure_ascii=False),
        )
        db.add(quiz_record)
        db.commit()
        db.refresh(quiz_record)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {e}")

    # STEP 4: RETURN RESPONSE
    return GenerateResponse(
        quiz_id=quiz_record.id,
        url=url,
        title=quiz_record.title,
        quiz=quiz_data
    )


# --------------------------------------------
# FETCH A SINGLE QUIZ BY ID
# --------------------------------------------
@app.get("/quiz/{quiz_id}", status_code=200)
def get_quiz_by_id(quiz_id: int, db: Session = Depends(get_db)):

    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")

    return {
        "quiz_id": quiz.id,
        "url": quiz.url,
        "title": quiz.title,
        "date_generated": quiz.date_generated,
        "quiz": json.loads(quiz.full_quiz_data)
    }


# --------------------------------------------
# GET QUIZ HISTORY (PAGINATED)
# --------------------------------------------
@app.get("/history", status_code=200)
def get_quiz_history(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):

    quizzes = (
        db.query(Quiz)
        .order_by(Quiz.date_generated.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

    return {
        "count": len(quizzes),
        "items": [
            {
                "quiz_id": q.id,
                "url": q.url,
                "title": q.title,
                "date_generated": q.date_generated
            }
            for q in quizzes
        ]
    }


# --------------------------------------------
# FULL QUIZ HISTORY (WITH QUIZ JSON)
# --------------------------------------------
@app.get("/history/full", status_code=200)
def get_full_history(db: Session = Depends(get_db)):

    quizzes = db.query(Quiz).order_by(Quiz.date_generated.desc()).all()

    return [
        {
            "quiz_id": q.id,
            "url": q.url,
            "title": q.title,
            "date_generated": q.date_generated,
            "quiz": json.loads(q.full_quiz_data)
        }
        for q in quizzes
    ]
