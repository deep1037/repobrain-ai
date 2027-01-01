<div align="center">

# 🧠 RepoBrain AI

### Turn unfamiliar codebases into searchable engineering knowledge.

A Python-powered repository intelligence and retrieval-augmented generation MVP that indexes public GitHub repositories, understands code structure, ranks relevant evidence, and returns traceable source citations.

[![CI](https://github.com/deep1037/repobrain-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/deep1037/repobrain-ai/actions/workflows/ci.yml) · [MIT License](LICENSE) · Python 3.11+ · FastAPI · scikit-learn

**[🚀 Try the live interactive demo](https://deep1037.github.io/repobrain-ai/)** · **[📚 Source code](app/main.py)** · **[🧪 CI tests](https://github.com/deep1037/repobrain-ai/actions)**

</div>

## 🎯 The problem

When joining a project, finding the right function, understanding an API, or tracing a business rule can take longer than writing the change itself. Generic AI answers can also be difficult to verify.

RepoBrain addresses that problem with repository-aware retrieval. Instead of asking a model to invent an explanation, it finds relevant source files and symbols, returns code excerpts with line numbers, and optionally sends that evidence to a compatible LLM for an answer.

## ⚡ Experience it live

**[Open RepoBrain AI](https://deep1037.github.io/repobrain-ai/)** — no signup or API key required.

The public browser demo uses a genuine exported Python TF-IDF index of RepoBrain itself: **9 indexed source/document files, 1,923 vocabulary terms**, and actual lexical, vector and symbol scoring computed in your browser. Try:

| 🔎 Query | What you can inspect |
| --- | --- |
| `validate_github_url` | GitHub URL validation and input boundaries |
| `extract_symbols` | Python AST function and class extraction |
| `is_symlink` | Safe traversal and exclusion of symlinks |
| `TfidfVectorizer` | Local sparse retrieval implementation |
| `test_ingest_ignores_external_symlinks` | Regression coverage for directory traversal |

Every result links to a concrete file and line in the indexed commit. The demo is a **fixed snapshot**, not a hosted clone service or a generative chatbot. The full FastAPI application below supports on-demand public repository ingestion and optional LLM responses locally.

## ✨ What RepoBrain can do

| Capability | Implementation |
| --- | --- |
| 📥 Repository ingestion | Validates GitHub HTTPS owner/repository URLs, performs a shallow Git clone and indexes eligible source files |
| 🌳 Structural analysis | Extracts Python function, async function and class definitions via AST; basic symbol rules for supported non-Python source |
| 🔍 Hybrid-style retrieval | Combines TF-IDF cosine similarity, token-set cosine overlap and symbol-name boosts |
| 📌 Verifiable evidence | Ranked file paths, line numbers, relevance scores and short source snippets |
| 💬 Context-grounded chat | Retrieves five source hits; optional OpenAI-compatible LLM receives source context; citation-only fallback works without a model |
| 📊 Repository intelligence | Statistics, language counts, symbol inventory, conversation history and JSON report endpoints |
| 🛡️ Defensive ingestion | HTTPS GitHub validation, file limits, symlink exclusion, path containment, clone timeout and disabled interactive credential prompts |

## 🏗️ Architecture

```mermaid
flowchart LR
    A[Public GitHub URL] --> B[FastAPI ingestion API]
    B --> C{Validate URL}
    C -->|Valid| D[Shallow Git clone]
    C -->|Invalid| E[HTTP 400]
    D --> F[Filter source files and enforce limits]
    F --> G[AST and symbol extraction]
    F --> H[TF-IDF index and token sets]
    G --> I[In-memory repository store]
    H --> I
    J[Developer question] --> K[Local retrieval]
    I --> K
    K --> L[Ranked files and source citations]
    L --> M[Evidence-only response]
    L --> N[Optional compatible LLM]
    N --> O[Context-grounded answer]
```

### 🧮 How ranking works

```text
relevance = 0.35 × token-set cosine
          + 0.65 × TF-IDF cosine similarity
          + 0.50 × number of matching symbol names
```

1. Tokenize the query and source text.
2. Convert the query using the fitted, normalized TF-IDF vocabulary (unigrams and bigrams).
3. Blend vector similarity with token overlap and reward an explicit symbol-name match.
4. Sort positive-scoring files and return a bounded list with source excerpts.

TF-IDF here is **sparse lexical retrieval**, not neural embeddings or a vector database. Scores measure relevance, not probability or answer accuracy.

## 🛠️ Technology stack

| Layer | Technology |
| --- | --- |
| API and validation | Python, FastAPI, Pydantic, Uvicorn |
| Parsing | Python AST, regular expressions, Git |
| Retrieval | scikit-learn TF-IDF, cosine similarity, token overlap |
| Optional generation | HTTPX + OpenAI-compatible LLM endpoint |
| Interface | HTML, CSS, JavaScript |
| Testing & delivery | Pytest, FastAPI TestClient, GitHub Actions, Docker, GitHub Pages |

## 🚀 Run locally

**Prerequisites:** Python 3.11+, Git, and an internet connection for installing dependencies and cloning public repositories. No paid API keys are required for indexing or retrieval.

### 🪟 Windows PowerShell

```powershell
git clone https://github.com/deep1037/repobrain-ai.git
cd repobrain-ai
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### 🐧 macOS / Linux

```bash
git clone https://github.com/deep1037/repobrain-ai.git
cd repobrain-ai
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open **http://localhost:8000/ui/** for the local index dashboard, or **http://localhost:8000/docs** for interactive Swagger API requests.

### 🐳 Docker

```bash
docker compose up --build
```

Visit the same local URLs. Use `docker compose down` to stop the service. The full application is intended for local development; do not expose it publicly without authentication, rate limits and resource isolation.

## 🔌 API reference

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/health` | Application health and indexed repository count |
| POST | `/api/repositories` | Validate and index a public GitHub repository |
| GET | `/api/repositories` | List indexed repositories |
| GET | `/api/repositories/{repository_id}` | Repository statistics, symbols and conversation history |
| POST | `/api/search` | Ranked source excerpts and citations |
| POST | `/api/chat` | Retrieved evidence and optional LLM answer |
| GET | `/api/repositories/{repository_id}/report` | JSON repository report |

### Example: index → retrieve → cite

```bash
curl -X POST http://localhost:8000/api/repositories \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://github.com/deep1037/repobrain-ai"}'

curl -X POST http://localhost:8000/api/search \
  -H 'Content-Type: application/json' \
  -d '{"repository_id":"deep1037-repobrain-ai","query":"extract_symbols","limit":5}'
```

Results contain the repository ID, file path, line number, relevance score and a short snippet. The live demo exposes the same ranking approach on its pre-indexed snapshot.

### 🤖 Optional LLM integration

Configure an **OpenAI-compatible chat completions URL** in the process environment before starting Uvicorn. For example, in Bash:

```bash
export OPENAI_COMPATIBLE_LLM_URL="http://localhost:11434/v1/chat/completions"
export OPENAI_COMPATIBLE_LLM_MODEL="your-local-model-name"
# Set OPENAI_COMPATIBLE_LLM_KEY only if your endpoint requires it.
```

In PowerShell, set the corresponding variables using `$env:VARIABLE_NAME = "value"`. See [the environment example](.env.example). Never commit credentials. Without an LLM URL, the chat endpoint still returns retrieved evidence and source citations.

## 🧪 Testing & validation

```bash
python -m pytest -q
python -m compileall -q app tests
```

The current API regression suite covers health, non-GitHub URL rejection, empty-style searches, TF-IDF ranking, empty vocabulary handling, symlink exclusion and URL-path validation. **7 API tests passed** in the [verified GitHub Actions build](https://github.com/deep1037/repobrain-ai/actions/runs/53194413570). The browser index was independently compared with the Python ranking implementation on **six source queries**, including file-line citation and score checks.

## 📁 Project structure

```text
repobrain-ai/
├── app/main.py              # FastAPI, ingestion, AST, ranking & chat
├── static/                  # Local dashboard assets
├── tests/test_api.py        # API and security regression tests
├── docs/                    # Design, learning guides and live demo
│   ├── index.html           # Self-contained GitHub Pages retrieval demo
│   ├── SYSTEM_DESIGN.md
│   ├── INTERVIEW.md
│   ├── LEARN.md
│   └── RESUME.md
├── .github/workflows/ci.yml  # Automated checks
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
└── README.md
```

## 🔐 Design choices and limitations

- Indexes up to 500 eligible files, skips files larger than 500,000 bytes, and uses the first 5,000 characters per file for the TF-IDF index. These limits do not bound the entire initial clone download.
- Index data and chat history are in memory and reset when the server restarts. Source files are represented as file-level chunks rather than token-window chunks.
- Files are inspected rather than executed by the indexing pipeline; symlinks and paths escaping the cloned repository are excluded. Retrieved repository content is untrusted context for an optional LLM.
- The MVP has no multi-tenant authentication, distributed index or production resource isolation. It should be run locally, not exposed as an unrestricted public ingestion endpoint.
- Retrieval line selection is a heuristic. Citations enable inspection, but they do not guarantee a correct answer.

## 🗺️ What I would build next

- [ ] Function-aware chunking and more precise line selection
- [ ] Persistent indices and per-repository isolation
- [ ] Dense embedding retrieval and reranking, evaluated against a reference question set
- [ ] Authentication, request quotas and isolated ingestion workers
- [ ] Incremental indexing and reproducible retrieval-quality benchmarks

## 📖 Documentation

[System design](docs/SYSTEM_DESIGN.md) · [Learning guide](docs/LEARN.md) · [Interview notes](docs/INTERVIEW.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

---

<div align="center">

**Built by [Deepak Kumar Sharma](https://github.com/deep1037)** · AI/ML & Python engineering

[Connect on LinkedIn](https://www.linkedin.com/in/deepaksharmaaiml/) · [Try RepoBrain](https://deep1037.github.io/repobrain-ai/)

</div>
