# tests/test_api.py
from fastapi.testclient import TestClient
from app.main import app
from app.database import Base, engine, SessionLocal
import os
import tempfile
import sqlalchemy

# Use a temporary SQLite DB for tests
def setup_module(module):
    # create tables in a temporary DB file
    Base.metadata.create_all(bind=engine)

def teardown_module(module):
    # cleanup (remove the local database file if desired)
    try:
        os.remove("stories.db")
    except OSError:
        pass

def test_health():
    client = TestClient(app)
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}

def test_generate_and_read_story():
    client = TestClient(app)
    body = {
        "title": "Test Tale",
        "genre": "fantasy",
        "mood": "happy",
        "characters": ["Asha","Rohan"],
        "prompt_extra": "They found a strange key."
    }
    r = client.post("/generate", json=body)
    assert r.status_code == 200
    data = r.json()
    assert data["title"] == "Test Tale"
    assert "content" in data
    sid = data["id"]

    # read back
    r2 = client.get(f"/stories/{sid}")
    assert r2.status_code == 200
    d2 = r2.json()
    assert d2["id"] == sid
    assert isinstance(d2["characters"], list)
