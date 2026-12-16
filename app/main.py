from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import SessionLocal
from app.models import Note

app = FastAPI(title="Semantic Notes")


def get_db():
    """Give each request its own session, and always close it afterwards."""
    with SessionLocal() as session:
        yield session


class NoteIn(BaseModel):
    title: str
    body: str | None = None
    tags: list[str] = []


class NoteOut(NoteIn):
    id: int

    model_config = {"from_attributes": True}   # build from a SQLAlchemy object


@app.post("/notes", response_model=NoteOut, status_code=201)
def create_note(data: NoteIn, db: Session = Depends(get_db)):
    note = Note(title=data.title, body=data.body, tags=data.tags)
    db.add(note)        
    db.commit()         
    db.refresh(note)    
    return note


@app.get("/notes/{note_id}", response_model=NoteOut)
def get_note(note_id: int, db: Session = Depends(get_db)):
    note = db.get(Note, note_id)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@app.get("/notes", response_model=list[NoteOut])
def list_notes(tag: str | None = None, limit: int = 20, db: Session = Depends(get_db)):
    query = select(Note).order_by(Note.id.desc()).limit(limit)
    if tag:
        query = query.where(Note.tags.contains([tag]))
    return db.scalars(query).all()


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int, db: Session = Depends(get_db)):
    note = db.get(Note, note_id)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    db.delete(note)
    db.commit()