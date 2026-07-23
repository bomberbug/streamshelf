import os

# Configure test environment BEFORE importing the app.
os.environ["DATABASE_URL"] = "sqlite://"  # in-memory
os.environ["CACHE_ENABLED"] = "0"

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import database
from app.database import Base
from app.models import Title

# Single shared in-memory SQLite connection across sessions.
engine = create_engine(
    "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
)
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

# Point the app's session factory at the test engine.
database.engine = engine
database.SessionLocal = TestingSessionLocal

from app.main import app  # noqa: E402  (import after patching)


@pytest.fixture(autouse=True)
def fresh_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    db.add_all(
        [
            Title(name="Alpha Station", type="movie", genre="Sci-Fi", release_year=2015, rating=8.0, description="A crew stranded in deep space."),
            Title(name="Beta Comedy Hour", type="show", genre="Comedy", release_year=2020, rating=7.0, description="Sketches and stand-up."),
            Title(name="Gamma Heist", type="movie", genre="Thriller", release_year=2019, rating=8.5, description="A vault, a plan, a betrayal."),
            Title(name="Delta Space Docs", type="show", genre="Sci-Fi", release_year=2021, rating=6.5, description="Documentary about space programs."),
        ]
    )
    db.commit()
    db.close()
    yield


@pytest.fixture()
def client():
    with TestClient(app) as c:
        yield c


@pytest.fixture()
def auth_headers(client):
    resp = client.post(
        "/api/auth/register",
        json={"email": "test@example.com", "password": "supersecret1"},
    )
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
