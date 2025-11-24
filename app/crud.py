# app/crud.py
from sqlalchemy.orm import Session
from . import models, schemas
from typing import List


def create_story(db: Session, title: str, genre: str, mood: str, characters: List[str], content: str):
    ch_csv = ",".join(characters)
    db_story = models.Story(title=title, genre=genre, mood=mood, characters=ch_csv, content=content)
    db.add(db_story)
    db.commit()
    db.refresh(db_story)
    return db_story


def get_story(db: Session, story_id: int):
    return db.query(models.Story).filter(models.Story.id == story_id).first()


def search_stories(db: Session, q: str = None, genre: str = None, mood: str = None, limit: int = 20):
    query = db.query(models.Story)
    if q:
        likeq = f"%{q}%"
        query = query.filter(models.Story.content.ilike(likeq) | models.Story.title.ilike(likeq))
    if genre:
        query = query.filter(models.Story.genre == genre)
    if mood:
        query = query.filter(models.Story.mood == mood)
    return query.order_by(models.Story.created_at.desc()).limit(limit).all()