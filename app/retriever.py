"""Vector similarity search over stored document chunks."""
from app.config import TOP_K
from app.db import get_conn
from app.embeddings import embed


def retrieve(question, top_k=TOP_K):
    """Return the top_k most similar chunks to the question."""
    qvec = embed(question)
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            # <=> is cosine distance in pgvector; similarity = 1 - distance.
            cur.execute(
                """
                SELECT source, chunk_index, content,
                       1 - (embedding <=> %s) AS similarity
                FROM documents
                ORDER BY embedding <=> %s
                LIMIT %s
                """,
                (qvec, qvec, top_k),
            )
            rows = cur.fetchall()
    finally:
        conn.close()

    return [
        {
            "source": r[0],
            "chunk_index": r[1],
            "content": r[2],
            "similarity": float(r[3]),
        }
        for r in rows
    ]
