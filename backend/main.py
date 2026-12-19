from fastapi import FastAPI
from pydantic import BaseModel
from backend.llm import ask_gemini
from backend.tool_calling import ask_with_tools
from backend.mcp_tool_calling import ask_mcp_ai
import time

from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from fastapi import Response

from backend.monitoring import REQUEST_COUNT, REQUEST_LATENCY

app = FastAPI()

@app.middleware("http")
async def monitor_requests(request, call_next):

    start_time = time.time()

    response = await call_next(request)

    process_time = time.time() - start_time

    REQUEST_COUNT.labels(
        endpoint=request.url.path
    ).inc()

    REQUEST_LATENCY.labels(
        endpoint=request.url.path
    ).observe(process_time)

    return response


@app.get("/")
def home():
    return {"message": "AI Tool Calling Assistant is Running!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


class ChatRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(request: ChatRequest):

    answer = ask_gemini(request.question)

    return {
        "question": request.question,
        "answer": answer
    }


@app.post("/tool-ask")
def tool_question(request: ChatRequest):

    answer = ask_with_tools(request.question)

    return {
        "question": request.question,
        "answer": answer
    }

@app.post("/mcp-ask")
def mcp_question(request: ChatRequest):

    answer = ask_mcp_ai(request.question)

    return {
        "question": request.question,
        "answer": answer
    }

@app.get("/metrics")
def metrics():

    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )