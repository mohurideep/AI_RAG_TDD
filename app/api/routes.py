# FastAPI router for Ask endpoint
# POST /ask
# input: AskRequest
# output: AskResponse
# calls QAService.answer_question

from fastapi import APIRouter
from app.schemas.ask_schema import AskRequest, AskResponse
from app.services.qa_service import QAService

router = APIRouter()
qa_service = QAService()

@router.post("/ask", response_model=AskResponse)
async def ask_question(request: AskRequest):
    response = await qa_service.answer_question(request.question)
    return AskResponse(answer=response)
