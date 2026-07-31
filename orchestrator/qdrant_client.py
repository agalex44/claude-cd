from qdrant_client import QdrantClient
import os

QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
client = QdrantClient(url=QDRANT_URL)

COLLECTION_NAME = "summaries"

def ensure_collection():
    try:
        client.get_collection(COLLECTION_NAME)
    except Exception:
        client.recreate_collection(
            collection_name=COLLECTION_NAME,
            vectors_config={"size": 768, "distance": "Cosine"},
        )

def upsert_points(points):
    ensure_collection()
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=[{"id": p["id"], "vector": p["vector"], "payload": p["payload"]} for p in points]
    )

def search_similar(vector, top=8, filter=None):
    ensure_collection()
    res = client.search(
        collection_name=COLLECTION_NAME,
        query_vector=vector,
        limit=top,
    )
    return res
