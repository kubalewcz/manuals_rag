from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from qdrant_client import QdrantClient
from app.db.session import get_db
from app.core.settings import settings

router = APIRouter()

@router.get("/health")
def health(db: Session = Depends(get_db)):
    # DB check
    db.execute(text("SELECT 1"))

    # Qdrant check
    qc = QdrantClient(url=settings.qdrant_url)
    q_health = qc.get_collections()

    return {"ok": True, "qdrant_collections": len(q_health.collections)}

@router.get("/qdrant/info")
def qdrant_info():
    qc = QdrantClient(url=settings.qdrant_url)
    info = qc.get_collection(settings.qdrant_collection)

    vectors = info.config.params.vectors

    # For a single-vector collection, Qdrant returns VectorParams directly.
    size = getattr(vectors, "size", None)
    distance = getattr(vectors, "distance", None)

    return {
        "collection": settings.qdrant_collection,
        "vector_size": size,
        "distance": str(distance) if distance is not None else None,
        "points_count": info.points_count,
        "indexed_vectors_count": info.indexed_vectors_count,
        "status": str(info.status),
    }