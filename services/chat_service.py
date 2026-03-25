from domain.models import ChatCompletionRequest, ChatCompletionResponse, Choice, Message, Usage
from clients.llm_client import LLMClient
import uuid

class ChatService:
    def __init__(self, formatter=None):
        self.client = LLMClient()
        self.formatter = formatter or self._format_messages

    def _format_messages(self, messages):
        lines = []
        for m in messages:
            lines.append(f"{m.role}: {m.content}")
        lines.append("assistant:")
        return "\n".join(lines)

    async def generate(self, request: ChatCompletionRequest):
        if not request.messages:
            raise ValueError("Messages cannot be empty")

        prompt = self.formatter(request.messages)
        output = await self.client.generate(prompt)

        message = Message(role="assistant", content=output)

        return ChatCompletionResponse(
            id=f"chatcmpl-{uuid.uuid4().hex[:8]}",
            choices=[Choice(index=0, message=message)],
            usage=Usage()
        )
