import asyncio
import json
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

app = FastAPI(title="Mini OpenAI Streaming Server")

class ChatRequest(BaseModel):
    prompt: str

async def fake_llm_generator(prompt: str):
    words = ["你好！", "我正在", "用 ", "FastAPI ", "和 ", "SSE ", "逐字流式回答：", prompt]
    for token in words:
        await asyncio.sleep(0.15)
        payload = json.dumps({"delta": token}, ensure_ascii=False)
        yield f"data: {payload}\n\n"
    yield "data: [DONE]\n\n"

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/v1/chat/stream")
async def chat_stream(req: ChatRequest):
    return StreamingResponse(fake_llm_generator(req.prompt), media_type="text/event-stream")