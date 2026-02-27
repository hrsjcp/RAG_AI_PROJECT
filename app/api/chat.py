from fastapi import APIRouter
# from app.models.schemas import QuestionRequest, QuestionResponse
# from app.services.rag_service import rag_service

router = APIRouter()

@router.get("/test-chat")
async def test_chat():
    return {"Testing working CHAT"}