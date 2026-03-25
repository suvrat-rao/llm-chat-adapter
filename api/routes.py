from fastapi import APIRouter, HTTPException
from domain.models import ChatCompletionRequest, ChatCompletionResponse
from services.chat_service import ChatService

router = APIRouter()
chat_service = ChatService()

@router.post("/v1/chat/completions", response_model=ChatCompletionResponse)
async def chat_completion(request: ChatCompletionRequest):
    try:
        return await chat_service.generate(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference error: {str(e)}")
