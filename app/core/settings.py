from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    qdrant_url: str

    qdrant_collection: str = "manual_chunks"
    # for text-embedding-3-small
    embedding_dim: int = 1536

    data_dir: str = "/data"

    class Config:
        env_prefix = ""
        case_sensitive = False


settings = Settings()