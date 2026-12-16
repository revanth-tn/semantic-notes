from datetime import datetime

from sqlalchemy import ForeignKey, String, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass

class Author(Base):
    __tablename__ = "authors"
    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str]
    email:Mapped[str] = mapped_column(String, unique=True)
    notes:Mapped[list["Note"]] = relationship(back_populates="author")


class Note(Base):
    __tablename__="notes"
    id:Mapped[int]=mapped_column(primary_key=True)
    title:Mapped[str]
    body:Mapped[str | None]
    tags: Mapped[list] = mapped_column(JSONB, default=list)
    created_at:Mapped[datetime]=mapped_column(server_default=func.now())
    author_id: Mapped[int | None] = mapped_column(ForeignKey("authors.id"))
    
    author: Mapped[Author | None] = relationship(back_populates="notes")

