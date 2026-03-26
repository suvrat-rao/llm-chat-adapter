from fastapi import APIRouter, HTTPException, Request
from domain.models import ChatCompletionRequest, ChatCompletionResponse
from services.chat_service import ChatService

router = APIRouter()
chat_service = ChatService()

@router.post("/v1/chat/completions", response_model=ChatCompletionResponse)
async def chat_completion(request: Request, body: ChatCompletionRequest):
    try:
        auth_header = request.headers.get("Authorization")

        token = None
        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.replace("Bearer ", "")

        return await chat_service.generate(body, token=token)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference error: {str(e)}")