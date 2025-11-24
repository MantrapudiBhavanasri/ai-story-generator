# app/schemas.py
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class StoryCreate(BaseModel):
    title: str
    genre: Optional[str] = None
    mood: Optional[str] = None
    characters: Optional[List[str]] = []
    prompt_extra: Optional[str] = None # optional free text to bias generation


class StoryRead(BaseModel):
    id: int
    title: str
    genre: Optional[str]
    mood: Optional[str]
    characters: List[str]
    content: str
    created_at: datetime


class Config:
    orm_mode = True


class StorySearchResults(BaseModel):
    results: List[StoryRead]