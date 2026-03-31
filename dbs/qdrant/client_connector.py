from qdrant_client import QdrantClient
from qdrant_client.http.exceptions import UnexpectedResponse
from ai.ai_config import QDRANT_HOST, QDRANT_PORT

def get_qdrant_client(
    host: str = QDRANT_HOST,
    port: int = QDRANT_PORT
) -> QdrantClient | None:
    try:
        client = QdrantClient(
            host = host,
            port = port
        )
        client.get_collections()
        return client
    except UnexpectedResponse as e:
        print(f"Error: {e}")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    client = get_qdrant_client()
    if client:
        print("Qdrant client created successfully")