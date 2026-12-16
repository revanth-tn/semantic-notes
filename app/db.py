import os 
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg://notes:notes@localhost:5433/notes")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
