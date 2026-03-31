# config.py
import os
from dotenv import load_dotenv
load_dotenv()

LLM_MODEL = "gpt-4o-mini"
EMBED_MODEL = "text-embedding-3-small"
CROSS_ENCODER = "cross-encoder/ms-marco-MiniLM-L-6-v2"

RETRIEVAL_TOP_K = 10  
RERANK_TOP_K    = 3   
SPARSE_TOP_K    = 50  

DRIFT_THRESHOLD = 0.50

MAX_RETRIES = 1

LOG_LEVEL = "DEBUG"

QDRANT_HOST     = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT     = int(os.getenv("QDRANT_PORT", "6333"))
COLLECTION_NAME = "rag_docs"
DENSE_DIM       = 1536


POSTGRES_URI = os.getenv(
    "POSTGRES_URI",
    "postgresql://raguser:ragpass@localhost:5432/ragdb"
)


DOMAIN_DESCRIPTION = """
This knowledge base contains technical documentation for a software product.
The content includes API references, integration guides, configuration details, and best practices for using the platform.
It is intended for developers and technical users who need detailed information about the product's features and functionality.
"""


# ── Summary (printed on startup) ──────────────────────────────────────────────
def print_config_summary():
    print(f"  LLM_MODEL:       {LLM_MODEL}")
    print(f"  RETRIEVAL_TOP_K:  {RETRIEVAL_TOP_K}")
    print(f"  RERANK_TOP_K:     {RERANK_TOP_K}")
    print(f"  MAX_RETRIES:      {MAX_RETRIES}")
    print(f"  DRIFT_THRESHOLD:  {DRIFT_THRESHOLD}")
    print(f"  LOG_LEVEL:        {LOG_LEVEL}")