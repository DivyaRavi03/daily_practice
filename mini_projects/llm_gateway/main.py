import os

import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/chat")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")

app = FastAPI()


class ChatRequest(BaseModel):
    message: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        reply = requests.post(
            OLLAMA_URL,
            json={
                "model": OLLAMA_MODEL,
                "messages": [{"role": "user", "content": request.message}],
                "stream": False,
            },
            timeout=60,
        )
    except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
        raise HTTPException(status_code=503, detail="Ollama is not reachable")

    data = reply.json()

    if reply.status_code != 200:
        raise HTTPException(status_code=502, detail=data.get("error"))

    return {"reply": data["message"]["content"], "model": OLLAMA_MODEL}