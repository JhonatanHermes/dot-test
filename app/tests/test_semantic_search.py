from fastapi.testclient import TestClient
from app.main import app
import pytest

client = TestClient(app)


def test_semantic_search_endpoint():
    # Test searching for something related to Python
    response = client.post(
        "/semantic-search/", json={"query": "Quem criou o Python?", "top_k": 2}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["query"] == "Quem criou o Python?"
    assert len(data["results"]) > 0
    # Check if the result contains Guido
    found_guido = any("Guido" in res["content"] for res in data["results"])
    assert found_guido is True
