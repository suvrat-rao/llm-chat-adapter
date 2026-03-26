# Inference API (LLM-Agnostic Chat Wrapper)

Lightweight, production-ready API that adapts any LLM endpoint into an OpenAI-compatible `/v1/chat/completions` interface.

---

## Usage

### Start the API

```bash
export REMOTE_LLM_ENDPOINT=http://your-host:your-port/generate
docker compose up --build
```

Optional:

```bash
export LLM_HTTP_METHOD=POST
export LLM_RESPONSE_KEY=result
export LLM_API_TOKEN=your_token
```

---

### Start Chat (Terminal)

```bash
python cli/run_chat.py
```

- Prompts for API URL and optional auth token  
- Maintains conversation automatically  
- Provides ChatGPT-like terminal interaction  

> The API is stateless. Chat history is handled client-side.

---

## How Chat Works

The client maintains the full conversation history and sends it with each request:

```json
[
  {"role": "user", "content": "..."},
  {"role": "assistant", "content": "..."}
]
```

The API compiles this structured history into a single prompt before sending it to the underlying LLM. This allows stateless, single-turn models to behave like multi-turn chat systems.

If an auth token is provided, it is forwarded to the upstream LLM as a Bearer token.

> Chat state is managed client-side, and the API performs a deterministic message-to-prompt transformation to preserve conversational context while remaining stateless and scalable.

---

## Notes

- LLM-agnostic (no provider assumptions)  
- OpenAI-compatible interface (drop-in for existing clients)  
- Dockerized for consistent deployment  
- Works with local, hosted, or custom LLM services  
- Supports authenticated and unauthenticated endpoints  
- Includes logging and failure handling  
- Minimal, stateless design for scalability and control  