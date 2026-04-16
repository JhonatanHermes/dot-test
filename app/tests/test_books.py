from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import pytest
from app.main import app
from app.core.database import Base, get_db

# Test database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_create_book():
    response = client.post(
        "/books/",
        json={
            "title": "Clean Code",
            "author": "Robert C. Martin",
            "published_date": "2008-08-01",
            "summary": "A Handbook of Agile Software Craftsmanship",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Clean Code"
    assert "id" in data


def test_list_books():
    client.post(
        "/books/",
        json={
            "title": "The Pragmatic Programmer",
            "author": "Andrew Hunt",
            "published_date": "1999-10-30",
            "summary": "From Journeyman to Master",
        },
    )
    response = client.get("/books/")
    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_search_books():
    client.post(
        "/books/",
        json={
            "title": "Python Crash Course",
            "author": "Eric Matthes",
            "published_date": "2015-11-01",
            "summary": "A Hands-On, Project-Based Introduction to Programming",
        },
    )
    # Search by title
    response = client.get("/books/search?title=Python")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Python Crash Course"

    # Search by author
    response = client.get("/books/search?author=Eric")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["author"] == "Eric Matthes"
