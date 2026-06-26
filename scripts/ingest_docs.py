"""CLI to ingest documents. Usage: python scripts/ingest_docs.py [data_dir]"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.config import DATA_DIR  # noqa: E402
from app.ingest import ingest_directory  # noqa: E402

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else DATA_DIR
    print(f"Ingesting from: {target}")
    ingest_directory(target)
