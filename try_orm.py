from sqlalchemy import select

from app.db import SessionLocal
from app.models import Note

with SessionLocal() as session:
    note = session.get(Note, 2)
    print(note.title, note.tags, note.author.name)

    car_notes = session.scalars(
        select(Note).where(Note.tags.contains(["car"]))
    ).all()
    print([n.title for n in car_notes])
