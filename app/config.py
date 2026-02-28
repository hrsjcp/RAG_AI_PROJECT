from pydantic import BaseSettings

class Settings(BaseSettings):
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    LLM_MODEL: str = "microsoft/phi-2"
    VECTOR_DB_PATH: str = "vector_store/faiss_index"
    UPLOAD_FOLDER: str = "uploads"

settings = Settings()