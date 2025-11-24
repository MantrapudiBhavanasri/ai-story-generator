# app/main.py
from . import storygen as storygen    # use local generator only
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from . import models, schemas, crud, storygen_openai
from .database import engine, Base, get_db
from typing import List, Optional


# Create DB tables on start (simple - for production use migrations like Alembic)
Base.metadata.create_all(bind=engine)


app = FastAPI(title="AI Interactive Story Generator")


@app.post("/generate", response_model=schemas.StoryRead)
def generate_and_save(story_in: schemas.StoryCreate, db: Session = Depends(get_db)):
    """Generate a story and save it to the DB. Returns the saved record."""
    # generate content
    content = storygen_openai.generate_story(story_in.genre, story_in.mood, story_in.characters, story_in.prompt_extra)
    title = story_in.title or storygen_openai.generate_title(story_in.genre, story_in.mood, story_in.characters)


    # persist
    saved = crud.create_story(db, title=title, genre=story_in.genre or "", mood=story_in.mood or "", characters=story_in.characters or [], content=content)
    return saved


@app.get("/stories/{story_id}", response_model=schemas.StoryRead)
def read_story(story_id: int, db: Session = Depends(get_db)):
    db_story = crud.get_story(db, story_id)
    if not db_story:
        raise HTTPException(status_code=404, detail="Story not found")
    # convert characters CSV -> list
    # pydantic model will use orm_mode to read attributes
    db_story.characters = db_story.characters.split(",") if db_story.characters else []
    return db_story


@app.get("/search", response_model=schemas.StorySearchResults)
def search(
    q: Optional[str] = Query(None),
    genre: Optional[str] = Query(None),
    mood: Optional[str] = Query(None),
    limit: int = Query(10, ge=1),
    db: Session = Depends(get_db),
):
    """Search stories by query, genre and mood; return list of matched stories and a count."""
    results = crud.search_stories(db, q=q, genre=genre, mood=mood, limit=limit)
    # convert characters CSV -> list for each result
    for item in results:
        item.characters = item.characters.split(",") if item.characters else []
    return {"results": results, "count": len(results)}