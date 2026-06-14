from contextlib import asynccontextmanager

from fastapi import FastAPI
from pydantic import BaseModel, Field

from graph.workflow import analyze_customer_ticket
from rag.ingest import ingest_tickets


@asynccontextmanager
async def lifespan(app: FastAPI):
    ingest_tickets()
    yield


app = FastAPI(
    title="Customer Issue Intelligence Platform",
    description="AI support ticket analysis with RAG, LangGraph, and ChromaDB.",
    version="1.0.0",
    lifespan=lifespan,
)


class TicketRequest(BaseModel):
    ticket: str = Field(..., min_length=3, examples=["Battery drains quickly after firmware update"])


class TicketAnalysisResponse(BaseModel):
    category: str
    product: str
    root_cause: str
    recommendation: str
    executive_summary: str
    similar_tickets: list[dict]


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok"}


@app.post("/analyze-ticket", response_model=TicketAnalysisResponse)
def analyze_ticket(request: TicketRequest) -> dict:
    return analyze_customer_ticket(request.ticket)
