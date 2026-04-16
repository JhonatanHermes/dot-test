from fastapi.testclient import TestClient
from app.main import app
import pytest

client = TestClient(app)


def test_chat_endpoint():
    response = client.post(
        "/chat/", json={"message": "Como criar uma lista em Python?"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "response" in data
    # Should contain either the mock response or a real one
    assert len(data["response"]) > 0
