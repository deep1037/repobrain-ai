from fastapi.testclient import TestClient
from app.main import app, store

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_validation_rejects_non_github():
    response = client.post("/api/repositories", json={"url": "http://localhost/repo"})
    assert response.status_code == 400


def test_search_and_chat_require_repository():
    response = client.post("/api/search", json={"query": "route"})
    assert response.status_code == 200
    assert response.json()["results"] == []
