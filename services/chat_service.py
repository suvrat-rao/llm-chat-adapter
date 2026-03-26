from domain.models import ChatCompletionRequest, ChatCompletionResponse, Choice, Message, Usage
from clients.llm_client import LLMClient
import uuid


class ChatService:
    def __init__(self):
        self.client = LLMClient()

    async def generate(self, request: ChatCompletionRequest, token: str = None):
        output = await self.client.generate(
            [m.dict() for m in request.messages],
            token=token
        )

        message = Message(role="assistant", content=output)

        return ChatCompletionResponse(
            id=f"chatcmpl-{uuid.uuid4().hex[:8]}",
            choices=[Choice(index=0, message=message)],
            usage=Usage()
        )