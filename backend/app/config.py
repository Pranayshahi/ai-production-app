from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    POSTGRES_USER: str = "aiuser"
    POSTGRES_PASSWORD: str = "ai_pass"
    POSTGRES_DB: str = "ai_db"
    DATABASE_URL: str = "postgresql+asyncpg://aiuser:ai_pass@postgres:5432/ai_db"

    SECRET_KEY: str = "replace_with_a_strong_secret"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    USE_OLLAMA: bool = True
    OLLAMA_URL: str = "http://localhost:11434"

    OPENAI_API_KEY: Optional[str] = None
    EMBEDDINGS_PROVIDER: str = "openai"

    PINECONE_API_KEY: Optional[str] = None
    PINECONE_ENV: Optional[str] = None
    PINECONE_INDEX: str = "ai-docs-1024"
    PINECONE_DIM: int = 1024

    UPLOAD_DIR: str = "./uploads"
    FRONTEND_URL: str = "http://localhost:3000"

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "ignore"
    }

settings = Settings()
