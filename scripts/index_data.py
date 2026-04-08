from pathlib import Path
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, VectorParams, Distance
from tqdm import tqdm  # Step 1: Import tqdm
from app.services.embedding import embed_image
from app.core.config import *

VALID_EXT = {".jpg", ".jpeg", ".png"}

def get_all_images(root):
    return [p for p in Path(root).rglob("*") if p.suffix.lower() in VALID_EXT]

def extract_metadata(path):
    parts = path.parts
    try:
        category = parts[2]
        group = parts[3]
    except (IndexError, Exception):
        category = "unknown"
        group = "unknown"

    return {
        "image_path": str(path),
        "category": category,
        "group": group
    }

def main():
    # client = QdrantClient(QDRANT_HOST, port=QDRANT_PORT)
    client = QdrantClient(path=str(QDRANT_PATH))

    image_paths = get_all_images(DATA_PATH)
    total_images = len(image_paths)
    print(f"Found {total_images} images")

    if total_images == 0:
        print("No images found. Exiting.")
        return

    points = []
    vector_size = None

    # Step 2: Wrap the iterator with tqdm
    for i, path in enumerate(tqdm(image_paths, desc="Embedding Images", unit="img")):
        try:
            vec = embed_image(path)
            
            if vector_size is None:
                vector_size = len(vec)
            
            payload = extract_metadata(path)

            points.append(PointStruct(
                id=i,
                vector=vec,
                payload=payload
            ))

        except Exception as e:
            # tqdm.write preserves the progress bar UI while printing errors
            tqdm.write(f"FAILED: {path} -> {e}")

    if points:
        print(f"Uploading {len(points)} points to Qdrant...")
        
        client.recreate_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE)
        )

        client.upsert(
            collection_name=COLLECTION_NAME,
            points=points
        )
        print("Upload complete!")

if __name__ == "__main__":
    main()