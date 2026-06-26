# Cloud-Native RAG Assistant

A retrieval-augmented generation (RAG) service that answers questions over your own documents and cites the sources it used. Built with FastAPI, Postgres + pgvector, local embeddings, and the Google Gemini API (free tier), and designed to be deployed cloud-natively on Kubernetes.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Postgres](https://img.shields.io/badge/Postgres%20%2B%20pgvector-4169E1?logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-4285F4?logo=google&logoColor=white)

## What it does

You drop documents (`.txt`, `.md`, `.pdf`) into a folder. The service splits them into chunks, embeds each chunk into a vector, and stores them in Postgres using the pgvector extension. When you ask a question, it embeds the question, finds the most similar chunks by vector search, and asks Gemini to answer using only those chunks — with citations back to the source. If the answer isn't in the documents, it says so rather than making something up.

## Why these choices

- **Postgres + pgvector** instead of a separate vector database: reuses a database I already know, keeps the stack simple, and shows vector search and relational data living together.
- **Local embeddings** (`sentence-transformers`): embedding runs on the machine for free, so there is no per-query embedding cost.
- **Gemini free tier** for answer generation: runs the whole project at zero cost.
- **Provider isolated in one file** (`app/llm.py`): swapping to a different LLM is a single-file change.
- **Source citations**: the model is instructed to cite the numbered chunks it used, so answers are traceable rather than a black box.
- **HNSW index** on the vector column for fast approximate nearest-neighbour search.

## Architecture

```
documents ──ingest──> chunks ──embed (local)──> pgvector (Postgres)
                                                      │
question ──embed (local)──> vector search ───────────┘
                                  │
                          top-k chunks ──> Gemini (citation prompt) ──> answer + sources
```

## Quickstart (local, WSL/Linux/macOS)

Prerequisites: Docker, Python 3.11+, and a free Google AI Studio key (https://aistudio.google.com/apikey — no credit card).

```bash
# 1. Start Postgres + pgvector
docker compose up -d

# 2. Set up Python
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. Configure
cp .env.example .env
# then edit .env and paste your free GOOGLE_API_KEY

# 4. Ingest the sample documents (first run downloads the embedding model)
python scripts/ingest_docs.py

# 5. Run the app
uvicorn app.main:app --reload
```

Open http://localhost:8000 and ask something like "What is a Kubernetes pod?".

To use your own documents, drop `.txt`, `.md`, or `.pdf` files into the `data/` folder and re-run step 4.

## Project layout

```
app/
  config.py      settings from environment
  db.py          Postgres connection + schema (vector extension, table, HNSW index)
  embeddings.py  local sentence-transformers model
  ingest.py      read files, chunk, embed, store
  retriever.py   vector similarity search
  llm.py         Gemini answer generation with citation prompt
  main.py        FastAPI routes (/ , /ask, /health)
scripts/
  ingest_docs.py CLI to ingest a folder
static/
  index.html     minimal web UI
data/             sample documents
```

## Roadmap

This is Phase 1 (runs locally). Planned next:

- **Phase 2 — Cloud-native:** containerise the app, deploy to Azure Kubernetes Service, GitHub Actions CI/CD, secrets via Kubernetes, horizontal pod autoscaling.
- **Phase 3 — Observability:** Prometheus + Grafana dashboards, including an LLM token/cost tracking panel, plus Terraform for the infrastructure.

## Notes

`.env` holds the API key and is git-ignored. Never commit it. The sample documents in `data/` are original short explainers written for this demo. The Gemini free tier may use submitted prompts to improve Google's models, so don't send private or proprietary documents through it while on the free tier.
