import httpx
import os
import json


class LLMClient:
    def __init__(self):
        self.endpoint = os.getenv("REMOTE_LLM_ENDPOINT")
        if not self.endpoint:
            raise ValueError("REMOTE_LLM_ENDPOINT must be set")

        self.method = os.getenv("LLM_HTTP_METHOD", "GET").upper()
        self.response_key = os.getenv("LLM_RESPONSE_KEY", "result")

    def _compile_messages(self, messages: list) -> list:
        contents = [m.get("content", "") for m in messages if m.get("content")]
        prompt = "\n".join(contents)

        return [{
            "role": "user",
            "content": prompt
        }]

    async def generate(self, messages: list, token: str = None) -> str:
        payload = {
            "messages": self._compile_messages(messages)
        }

        data = json.dumps(payload, separators=(",", ":")).encode("utf-8")

        headers = {
            "Content-Type": "application/json",
            "Content-Length": str(len(data)),
            "Connection": "close"
        }

        token = token or os.getenv("LLM_API_TOKEN")
        if token:
            headers["Authorization"] = f"Bearer {token}"

        async with httpx.AsyncClient(timeout=30.0, http2=False) as client:
            response = await client.request(
                method=self.method,
                url=self.endpoint,
                headers=headers,
                content=data
            )

        if response.status_code >= 400:
            raise Exception(
                f"LLM error {response.status_code}: {response.text}"
            )

        data = response.json()
        return data.get(self.response_key, "")