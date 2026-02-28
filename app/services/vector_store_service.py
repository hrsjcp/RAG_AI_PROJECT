import os
from langchain_community.vectorstores import FAISS
from app.config import settings
from app.services.embedding_service import embedding_service

class VectorStoreService:

    def __init__(self):
        self.db = None
        self.embedding_model = embedding_service.get_model()
        self._load_if_exists()

    def _load_if_exists(self):
        if os.path.exists(settings.VECTOR_DB_PATH):
            self.db = FAISS.load_local(
                settings.VECTOR_DB_PATH,
                self.embedding_model,
                allow_dangerous_deserialization=True
            )

    def create_or_update(self, documents):
        if self.db:
            self.db.add_documents(documents)
        else:
            self.db = FAISS.from_documents(documents, self.embedding_model)

        self.db.save_local(settings.VECTOR_DB_PATH)

    def similarity_search(self, query, k=3):
        if not self.db:
            return []
        return self.db.similarity_search(query, k=k)

vector_store_service = VectorStoreService()