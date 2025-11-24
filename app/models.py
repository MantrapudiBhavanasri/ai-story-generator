# app/models.py
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from .database import Base


class Story(Base):
    __tablename__ = "stories"


    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    genre = Column(String(50), index=True)
    mood = Column(String(50), index=True)
    characters = Column(String(500)) # comma-separated list for simple storage
    content = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())