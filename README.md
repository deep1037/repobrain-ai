# repobrain-ai
AI-powered codebase intelligence platform with RAG-based repository question answering
# RepoBrain AI

AI-powered repository intelligence MVP. It ingests public GitHub repositories, parses Python AST symbols and source text, performs hybrid-style local retrieval, and returns file/line citations.

## Features

- HTTPS GitHub repository validation
- GitHub repository indexing with file and size limits
- Python AST function, class and symbol extraction
- Semantic-style local term retrieval with symbol boosts
- Context-aware chat response with source citations
- Repository statistics and exportable JSON reports
- Polished responsive dashboard

## Quick start

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open `http://localhost:8000/ui/`.

## API

```bash
curl -X POST http://localhost:8000/api/repositories \
  -H 'content-type: application/json' \
  -d '{"url":"https://github.com/pallets/flask"}'
curl -X POST http://localhost:8000/api/search \
  -H 'content-type: application/json' \
  -d '{"repository_id":"pallets-flask","query":"application context"}'
```

## Architecture

```mermaid
flowchart LR
  UI[Dashboard] --> API[FastAPI]
  API --> Git[GitHub Clone]
  API --> Parser[AST + Source Parser]
  Parser --> Store[In-memory Index]
  API --> Retrieval[Token and Symbol Retrieval]
  Retrieval --> Citations[File and Line Citations]
```

## Limitations

The MVP indexes one process in memory and uses TF-IDF embeddings for local semantic retrieval. Set `OPENAI_COMPATIBLE_LLM_URL` to connect an OpenAI-compatible local open-source LLM; without it, chat returns context citations only. PostgreSQL and persistent FAISS/Chroma indexing are deployment upgrades.
