from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from .config import settings
from .auth import router as auth_router, get_current_user
from .file_upload import router as file_router
from .rag import search as rag_search
from .db import engine, Base
import httpx
import json
import asyncio

app = FastAPI(title="AI App")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:3000",
    "http://localhost:3001"
],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(file_router)

@app.on_event("startup")
async def startup():
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    except Exception:
        pass

@app.get("/")
async def root():
    return {"message": "FastAPI running!"}

@app.post("/chat")
async def chat(body: dict, current_user=Depends(get_current_user)):
    text = body.get("message", "")

    # --- Safe RAG ---
    try:
        docs = rag_search(text, n_results=3)
        if not isinstance(docs, list):
            docs = []
    except:
        docs = []

    context = "\n\n".join([str(d) for d in docs]) if docs else ""
    prompt = f"Context:\n{context}\n\nUser: {text}\nAssistant:"

    # --- OLLAMA MODE ---
    if settings.USE_OLLAMA:
        url = f"{settings.OLLAMA_URL}/api/generate"

        async with httpx.AsyncClient(timeout=None) as client:
            try:
                resp = await client.post(
                    url,
                    json={"model": "llama3", "prompt": prompt, "stream": True}
                )
            except Exception as e:
                return {"error": f"Ollama error: {e}"}

            async def event_stream():
                async for line in resp.aiter_lines():
                    if not line.strip():
                        continue
                    try:
                        # Handle partial JSON safely
                        data = json.loads(line)
                        yield data.get("response", "")
                    except:
                        # If partial, just yield raw text
                        yield line

            return StreamingResponse(event_stream(), media_type="text/plain")

    # --- OPENAI MODE ---
    else:
        if not settings.OPENAI_API_KEY:
            return {"error": "No LLM configured"}

        headers = {"Authorization": f"Bearer {settings.OPENAI_API_KEY}"}
        async with httpx.AsyncClient(timeout=60) as client:
            resp = await client.post(
                "https://api.openai.com/v1/chat/completions",
                headers=headers,
                json={
                    "model": "gpt-4o-mini",
                    "messages": [{"role": "user", "content": prompt}]
                }
            )
        data = resp.json()
        reply = data.get("choices", [{}])[0].get("message", {}).get("content", "")
        return {"reply": reply}


@app.get("/ping")
def ping():
    return {"ping": "pong"}

@app.get("/debug")
async def debug():
    return {"status": "ok"}
