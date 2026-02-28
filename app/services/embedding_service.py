from langchain_community.embeddings import HuggingFaceEmbeddings
from app.config import settings

class EmbeddingService:

    def __init__(self):
        self.model = HuggingFaceEmbeddings(
            model_name=settings.EMBEDDING_MODEL
        )

    def get_model(self):
        return self.model

embedding_service = EmbeddingService()