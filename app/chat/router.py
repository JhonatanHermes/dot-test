from fastapi import APIRouter, Depends
from . import schemas, service

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/", response_model=schemas.ChatResponse)
async def chat_with_ai(request: schemas.ChatRequest):
    chat_service = service.ChatService()
    response_text = await chat_service.get_response(request.message)
    return schemas.ChatResponse(response=response_text)
