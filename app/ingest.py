"""Load documents from a folder, chunk them, embed, and store in Postgres."""
import glob
import os

from pypdf import PdfReader

from app.config import CHUNK_OVERLAP, CHUNK_SIZE, DATA_DIR
from app.db import get_conn, init_db
from app.embeddings import embed_batch


def read_file(path):
    """Extract plain text from a .txt, .md, or .pdf file."""
    if path.lower().endswith(".pdf"):
        reader = PdfReader(path)
        return "\n".join((page.extract_text() or "") for page in reader.pages)
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def chunk_text(text, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """Split text into overlapping character windows."""
    text = " ".join(text.split())  # collapse whitespace
    if len(text) <= size:
        return [text] if text else []
    chunks = []
    start = 0
    step = max(size - overlap, 1)
    while start < len(text):
        chunks.append(text[start : start + size].strip())
        start += step
    return [c for c in chunks if c]


def ingest_directory(data_dir=DATA_DIR, reset=True):
    """Ingest all supported files under data_dir into the documents table."""
    init_db()

    paths = []
    for ext in ("*.txt", "*.md", "*.pdf"):
        paths += glob.glob(os.path.join(data_dir, "**", ext), recursive=True)

    if not paths:
        print(f"No .txt/.md/.pdf files found in {data_dir}")
        return

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            if reset:
                cur.execute("TRUNCATE documents RESTART IDENTITY;")

            total = 0
            for path in sorted(paths):
                text = read_file(path)
                chunks = chunk_text(text)
                if not chunks:
                    continue
                embeddings = embed_batch(chunks)
                source = os.path.basename(path)
                for i, (chunk, emb) in enumerate(zip(chunks, embeddings)):
                    cur.execute(
                        "INSERT INTO documents (source, chunk_index, content, embedding) "
                        "VALUES (%s, %s, %s, %s)",
                        (source, i, chunk, emb),
                    )
                total += len(chunks)
                print(f"  ingested {len(chunks):>3} chunks from {source}")
        conn.commit()
        print(f"Done. {total} chunks stored.")
    finally:
        conn.close()
