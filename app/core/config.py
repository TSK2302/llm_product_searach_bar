# QDRANT_HOST = "qdrant"
# QDRANT_PORT = 6333


# COLLECTION_NAME = "products"
# TOP_K = 5
# DATA_PATH = "data/raw"

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

QDRANT_PATH = BASE_DIR / "qdrant_data"
COLLECTION_NAME = "products"
TOP_K = 5

DATA_PATH = BASE_DIR / "data" / "raw"