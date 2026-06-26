"""Local embedding model (sentence-transformers). No API cost."""
from sentence_transformers import SentenceTransformer

from app.config import EMBEDDING_MODEL

_model = None


def get_model():
    """Load the embedding model once and reuse it (lazy singleton)."""
    global _model
    if _model is None:
        _model = SentenceTransformer(EMBEDDING_MODEL)
    return _model


def embed(text):
    """Embed a single string -> normalised vector."""
    return get_model().encode(text, normalize_embeddings=True)


def embed_batch(texts):
    """Embed a list of strings -> array of normalised vectors."""
    return get_model().encode(list(texts), normalize_embeddings=True)
