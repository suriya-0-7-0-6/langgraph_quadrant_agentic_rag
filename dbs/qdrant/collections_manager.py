from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from dbs.qdrant.client_connector import get_qdrant_client
from ai.ai_config import COLLECTION_NAME, DENSE_DIMENSION


def create_collection(client: QdrantClient, collection_name: str = COLLECTION_NAME, vector_size: int = DENSE_DIMENSION):
    try:
        existing = [c.name for c in client.get_collections().collections]
        if collection_name in existing:
            print(f"Collection: {collection_name} already exists")
            return
        client.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE)
        )
        print(f"Collection: {collection_name} created successfully")
    except Exception as e:
        print(f"Error creating collection: {e}")


def list_collections(client: QdrantClient):
    try:
        return [c.name for c in client.get_collections().collections]
    except Exception as e:
        print(f"Error listing collections: {e}")
        return []


def delete_collection(client: QdrantClient, collection_name: str = COLLECTION_NAME):
    try:
        if collection_name in list_collections(client):
            client.delete_collection(collection_name=collection_name)
            print(f"Collection: {collection_name} deleted successfully")
        else:
            print(f"Collection: {collection_name} does not exist")
    except Exception as e:
        print(f"Error deleting collection: {e}")


def collection_info(client: QdrantClient, collection_name: str = COLLECTION_NAME):
    try:
        info = client.get_collection(collection_name)
        return {
            "name": collection_name,
            "points_count": info.points_count,
            "vector_size": info.config.params.vectors.size,
            "params": info.config.params
        }
    except Exception as e:
        print(f"Error getting collection info: {e}")
        return None


if __name__ == "__main__":
    client = get_qdrant_client()
    if client:
        print("Qdrant client created successfully")
