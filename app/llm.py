"""Answer generation with Google Gemini (free tier), grounded in retrieved chunks, with citations."""
from google import genai
from google.genai import types

from app.config import GEMINI_MODEL, GOOGLE_API_KEY

SYSTEM_PROMPT = (
    "You are a precise assistant. Answer the user's question using ONLY the "
    "numbered context provided. When you use information from a chunk, cite it "
    "with its bracket number, for example [1] or [2]. If the context does not "
    "contain the answer, say you do not have enough information. Never invent facts."
)


def build_prompt(question, chunks):
    blocks = []
    for i, ch in enumerate(chunks, start=1):
        blocks.append(f"[{i}] (source: {ch['source']})\n{ch['content']}")
    context = "\n\n".join(blocks)
    return f"Context:\n{context}\n\nQuestion: {question}"


def generate_answer(question, chunks):
    if not chunks:
        return "No documents have been ingested yet, so I can't answer that. Run the ingest script first."

    client = genai.Client(api_key=GOOGLE_API_KEY)
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=build_prompt(question, chunks),
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
    )
    return response.text or "I couldn't generate an answer from the context."
