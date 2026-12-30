import requests
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from . import models, schemas, ai
from .database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Local AI-Powered CRUD API")


# Health Check
@app.get("/health")
def health():
    return {"status": "ok"}


# CREATE Note
@app.post("/notes", status_code=201)
def create_note(data: schemas.NoteIn, db: Session = Depends(get_db)):
    note = models.Note(title=data.title, content=data.content)
    db.add(note)
    db.commit()
    db.refresh(note)
    return note


# READ All Notes
@app.get("/notes")
def get_notes(db: Session = Depends(get_db)):
    return db.query(models.Note).all()


# READ Single Note
@app.get("/notes/{note_id}")
def get_note(note_id: int, db: Session = Depends(get_db)):
    note = db.get(models.Note, note_id)

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    return note


# UPDATE Note
@app.put("/notes/{note_id}")
def update_note(note_id: int, data: schemas.NoteIn, db: Session = Depends(get_db)):
    note = db.get(models.Note, note_id)

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    note.title = data.title
    note.content = data.content
    db.commit()
    db.refresh(note)

    return note


# DELETE Note
@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    note = db.get(models.Note, note_id)

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    db.delete(note)
    db.commit()

    return {"message": "Note deleted successfully"}

# Ask AI
@app.post("/ai/ask")
def ask_ai(data: schemas.Question, db: Session = Depends(get_db)):

    try:
        answer = ai.ask_model(data.question)

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=503,
            detail="Ollama service is unavailable"
        )

    history = models.QAHistory(
        question=data.question,
        answer=answer
    )

    db.add(history)
    db.commit()
    db.refresh(history)

    return history


# Get AI History
@app.get("/ai/history")
def get_ai_history(db: Session = Depends(get_db)):
    return db.query(models.QAHistory).all()