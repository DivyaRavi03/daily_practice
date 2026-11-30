import os
import sqlite3
import time

import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/chat")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
MAX_ATTEMPTS = 3

app = FastAPI()


def init_db():
    conn = sqlite3.connect("gateway.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            model TEXT,
            latency_ms INT,
            status INT
        )
    """)
    conn.commit()
    conn.close()


init_db()


def log_request(model, latency_ms, status):
    conn = sqlite3.connect("gateway.db")
    conn.execute(
        "INSERT INTO requests (model, latency_ms, status) VALUES (?, ?, ?)",
        (model, latency_ms, status),
    )
    conn.commit()
    conn.close()


class ChatRequest(BaseModel):
    message: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
@app.post("/chat")
def chat(request: ChatRequest):
    for attempt in range(1, MAX_ATTEMPTS + 1):
        start_time = time.perf_counter()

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
            latency_ms = round((time.perf_counter() - start_time) * 1000)
            log_request(OLLAMA_MODEL, latency_ms, 503)
            if attempt < MAX_ATTEMPTS:
                time.sleep(2 ** (attempt - 1))   # 1s, then 2s
            continue

        latency_ms = round((time.perf_counter() - start_time) * 1000)
        data = reply.json()

        if reply.status_code == 200:
            log_request(OLLAMA_MODEL, latency_ms, 200)
            return {
                "reply": data["message"]["content"],
                "model": OLLAMA_MODEL,
                "latency_ms": latency_ms,
            }

        if reply.status_code == 429 or reply.status_code >= 500:
            log_request(OLLAMA_MODEL, latency_ms, reply.status_code)
            if attempt < MAX_ATTEMPTS:
                time.sleep(2 ** (attempt - 1))
            continue

        log_request(OLLAMA_MODEL, latency_ms, reply.status_code)
        raise HTTPException(status_code=502, detail=data.get("error"))

    raise HTTPException(status_code=503, detail=f"Ollama failed after {MAX_ATTEMPTS} attempts")

@app.get("/stats")
def stats():
    conn = sqlite3.connect("gateway.db")

    total = conn.execute("SELECT COUNT(*) FROM requests").fetchone()[0]
    errors = conn.execute(
        "SELECT COUNT(*) FROM requests WHERE status != 200"
    ).fetchone()[0]
    avg_latency = conn.execute(
        "SELECT AVG(latency_ms) FROM requests WHERE status = 200"
    ).fetchone()[0]

    conn.close()

    if total == 0:
        error_rate = 0
    else:
        error_rate = round(errors / total * 100, 1)

    return {
        "total_requests": total,
        "avg_latency_ms": round(avg_latency) if avg_latency else 0,
        "error_rate": error_rate,
    }