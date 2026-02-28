from transformers import pipeline
from app.config import settings
from app.services.vector_store_service import vector_store_service

class RAGService:
    def __init__(self):
        self.generator = pipeline(
            "text-generation",
            model=settings.LLM_MODEL,
            max_new_tokens=300
        )

    def generate_answer(self, question: str):
        docs = vector_store_service.similarity_search(question)

        if not docs:
            return "No documents indexed."

        context = "\n\n".join([doc.page_content for doc in docs])

        prompt = f"""
        You are a helpful assistant.
        Answer strictly using the provided context.
        If answer is not in context, say "Not found in document."

        Context:
        {context}

        Question:
        {question}

        Answer:
        """

        result = self.generator(prompt)
        return result[0]["generated_text"]

rag_service = RAGService()