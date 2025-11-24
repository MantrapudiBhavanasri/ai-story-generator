# app/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os


# SQLite URL: using file-based DB `stories.db` in project root
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./stories.db")


# Connect args for SQLite to allow multithreading (useful for uvicorn dev)
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()


# Dependency for FastAPI endpoints
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()