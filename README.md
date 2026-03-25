# Inference API (LLM-Agnostic Chat Wrapper)

Lightweight, production-ready API that converts a stateless remote LLM into an OpenAI-compatible chat system.

## Run

```bash
export REMOTE_LLM_ENDPOINT=http://your-host:your-port/generate
docker compose up --build
```

## Endpoint
POST /v1/chat/completions

## Notes
- LLM-agnostic
- Dockerized
- External LLM service compatible
- Includes logging and failure handling

## How Chat Works

The underlying LLM is stateless and only accepts a single input string per request.

This API enables chat by converting the full conversation into a single prompt on each call.

Example:

```
user: What is AI?
assistant: AI is...
user: Explain simply
assistant:
```

The model generates the next response based on this prompt.

> Chat is achieved by replaying conversation history, not by storing memory in the model.
