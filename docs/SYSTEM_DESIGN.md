# System Design

FastAPI exposes ingestion, search, chat and reporting APIs. The MVP stores repositories in memory for reproducible local operation. Production should use PostgreSQL metadata, object storage for snapshots, a chunk table, FAISS or Chroma embeddings, a job queue for indexing and an open-source LLM behind a retrieval-only context boundary.
