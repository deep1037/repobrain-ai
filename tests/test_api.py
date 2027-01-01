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


def test_empty_vocabulary_indexing_is_safe():
    from pathlib import Path
    from unittest.mock import patch
    from app.main import ingest
    def fake_clone(args, **kwargs):
        target = Path(args[-1])
        target.mkdir()
        (target / "README.md").write_text("the and a")
    with patch("app.main.subprocess.run", side_effect=fake_clone):
        item = ingest("https://github.com/example/empty")
    assert item["stats"]["files"] == 1
    assert store[item["id"]]["vectorizer"] is None
    assert client.post("/api/search", json={"repository_id": item["id"], "query": "unknown"}).status_code == 200


def test_ingest_ignores_external_symlinks():
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from unittest.mock import patch
    from app.main import ingest
    with TemporaryDirectory() as td:
        outside = Path(td) / "synthetic.txt"
        outside.write_text("synthetic test marker")
        def fake_clone(args, **kwargs):
            target = Path(args[-1])
            target.mkdir()
            (target / "README.md").write_text("Safe example content")
            (target / "linked.md").symlink_to(outside)
        with patch("app.main.subprocess.run", side_effect=fake_clone):
            item = ingest("https://github.com/example/safety")
    assert [chunk["file"] for chunk in store[item["id"]]["chunks"]] == ["README.md"]


def test_url_validation_rejects_non_repository_paths():
    for url in ("https://github.com/user/repo/issues", "https://github.com/user/repo?x=1",
                "https://user@github.com/user/repo", "https://github.com/user/.."):
        assert client.post("/api/repositories", json={"url": url}).status_code == 400
