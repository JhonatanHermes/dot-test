from fastapi.testclient import TestClient
from app.main import app
import pytest

client = TestClient(app)


def test_semantic_search_endpoint():
    # Test searching for something related to Python
    response = client.post(
        "/semantic-search/", json={"query": "Criador do Python", "top_k": 5}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["query"] == "Criador do Python"
    assert len(data["results"]) > 0

    # Print results for debugging if it fails
    contents = [res["content"] for res in data["results"]]
    found_guido = any("Guido" in content for content in contents)
    assert found_guido is True, f"Guido not found in {contents}"
