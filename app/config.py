import os
from dotenv import load_dotenv

load_dotenv()

# Get a FREE key at https://aistudio.google.com/apikey (no credit card needed)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql://rag:ragpassword@localhost:5432/ragdb"
)
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
# all-MiniLM-L6-v2 produces 384-dim vectors. If you change the model,
# update EMBED_DIM and the vector(...) size in app/db.py to match.
EMBED_DIM = int(os.getenv("EMBED_DIM", "384"))
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "800"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "120"))
TOP_K = int(os.getenv("TOP_K", "4"))

_here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.getenv("DATA_DIR", os.path.join(_here, "data"))
