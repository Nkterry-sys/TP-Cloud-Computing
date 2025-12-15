from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import SessionLocal, engine
from .models import Base, Note
from .schemas import NoteCreate, NoteOut

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/notes", response_model=NoteOut)
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    n = Note(content=note.content)
    db.add(n)
    db.commit()
    db.refresh(n)
    return n

@app.get("/notes")
def list_notes(db: Session = Depends(get_db)):
    return db.query(Note).all()
