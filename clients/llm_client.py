import httpx
import os
import logging

logger = logging.getLogger(__name__)

class LLMClient:
    def __init__(self):
        self.endpoint = os.getenv("REMOTE_LLM_ENDPOINT")
        if not self.endpoint:
            raise ValueError("REMOTE_LLM_ENDPOINT must be set")

    async def generate(self, prompt: str) -> str:
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                logger.info(f"Sending request to LLM endpoint: {self.endpoint}")
                response = await client.post(self.endpoint, json={"input": prompt})
                response.raise_for_status()
                data = response.json()
                logger.info("Received response from LLM")
                return data.get("output", "")
        except httpx.ConnectError:
            logger.error("Failed to connect to LLM endpoint (GPU likely down)")
            raise RuntimeError("LLM service unavailable (connection failed)")
        except httpx.HTTPStatusError as e:
            logger.error(f"LLM returned error status: {e.response.status_code}")
            raise RuntimeError(f"LLM error: {e.response.text}")
        except Exception as e:
            logger.error(f"Unexpected LLM error: {str(e)}")
            raise
