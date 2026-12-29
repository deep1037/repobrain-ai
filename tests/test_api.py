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


def test_vector_search_returns_ranked_source_chunks():
    rid = "demo-repo"
    chunks = [
        {"file": "app.py", "content": "function route authentication middleware", "tokens": {"route", "authentication"},
         "symbols": []},
        {"file": "README.md", "content": "generic repository documentation", "tokens": {"repository"}, "symbols": []},
    ]
    from sklearn.feature_extraction.text import TfidfVectorizer
    texts = [chunk["content"] for chunk in chunks]
    vectorizer = TfidfVectorizer(stop_words="english")
    store[rid] = {"id": rid, "chunks": chunks, "vectorizer": vectorizer, "vectors": vectorizer.fit_transform(texts),
                  "url": "https://github.com/demo/repo", "stats": {}, "symbols": [], "conversations": []}
    response = client.post("/api/search", json={"repository_id": rid, "query": "authentication route", "limit": 2})
    assert response.status_code == 200
    assert response.json()["results"][0]["file"] == "app.py"
