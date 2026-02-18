from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance
from qdrant_client.http.exceptions import UnexpectedResponse
from app.core.settings import settings


def ensure_collection(client: QdrantClient) -> None:
    name = settings.qdrant_collection

    try:
        client.get_collection(name)
        return
    except UnexpectedResponse:
        pass

    client.create_collection(
        collection_name=name,
        vectors_config=VectorParams(
            size=settings.embedding_dim,
            distance=Distance.COSINE,
        ),
    )