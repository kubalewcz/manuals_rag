from fastapi import FastAPI
from qdrant_client import QdrantClient

from app.api.routes import router
from app.db.session import engine, Base
from app.core.settings import settings
from app.vectors.qdrant_init import ensure_collection

app = FastAPI(title="Manual RAG Agent")

@app.on_event("startup")
def startup():

    #Postgres tables
    # For now, later =  Alembic migrations ???
    Base.metadata.create_all(bind=engine)

    # Qdrant collection
    qc = QdrantClient(url=settings.qdrant_url)
    ensure_collection(qc)


app.include_router(router)