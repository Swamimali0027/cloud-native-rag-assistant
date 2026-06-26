"""FastAPI app: serves the UI and the /ask endpoint."""
import os

from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel

from app.db import init_db
from app.llm import generate_answer
from app.retriever import retrieve

app = FastAPI(title="Cloud-Native RAG Assistant")

_STATIC = os.path.join(os.path.dirname(__file__), "..", "static")


class AskRequest(BaseModel):
    question: str


@app.on_event("startup")
def _startup():
    init_db()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def index():
    return FileResponse(os.path.join(_STATIC, "index.html"))


@app.post("/ask")
def ask(req: AskRequest):
    chunks = retrieve(req.question)
    answer = generate_answer(req.question, chunks)
    sources = [
        {
            "n": i + 1,
            "source": c["source"],
            "similarity": round(c["similarity"], 3),
        }
        for i, c in enumerate(chunks)
    ]
    return JSONResponse({"answer": answer, "sources": sources})
