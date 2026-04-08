from app.core.config import QDRANT_PATH, COLLECTION_NAME, TOP_K
# from app.core.config import QDRANT_HOST, QDRANT_PORT, COLLECTION_NAME, TOP_K
from qdrant_client import QdrantClient

# client = QdrantClient(QDRANT_HOST, port=QDRANT_PORT)
client = QdrantClient(path=str(QDRANT_PATH))

def search_vectors(vector):
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=vector,
        limit=TOP_K
    )

    return [
        {
            "score": p.score,
            "payload": p.payload
        }
        for p in results.points
    ]