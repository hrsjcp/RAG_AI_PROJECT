from fastapi import APIRouter
# from app.models.schemas import QuestionRequest, QuestionResponse
# from app.services.rag_service import rag_service

router = APIRouter()

@router.get("/test-upload")
async def test_upload():
    return {"Testing working UPLOAD"}