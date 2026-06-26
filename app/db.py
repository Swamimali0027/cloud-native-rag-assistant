"""Postgres + pgvector connection and schema setup."""
import psycopg2
from pgvector.psycopg2 import register_vector

from app.config import DATABASE_URL, EMBED_DIM


def get_raw_conn():
    """Plain connection, used before the vector extension exists."""
    return psycopg2.connect(DATABASE_URL)


def get_conn():
    """Connection with the pgvector type adapter registered.

    Only call this after init_db() has created the vector extension,
    otherwise register_vector() can't find the 'vector' type.
    """
    conn = psycopg2.connect(DATABASE_URL)
    register_vector(conn)
    return conn


def init_db():
    """Create the vector extension, documents table, and HNSW index."""
    conn = get_raw_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")
            cur.execute(
                f"""
                CREATE TABLE IF NOT EXISTS documents (
                    id          SERIAL PRIMARY KEY,
                    source      TEXT NOT NULL,
                    chunk_index INTEGER NOT NULL,
                    content     TEXT NOT NULL,
                    embedding   vector({EMBED_DIM})
                );
                """
            )
            # HNSW index for fast approximate nearest-neighbour search.
            # Cosine distance, since we store normalised embeddings.
            cur.execute(
                """
                CREATE INDEX IF NOT EXISTS documents_embedding_idx
                ON documents USING hnsw (embedding vector_cosine_ops);
                """
            )
        conn.commit()
    finally:
        conn.close()
