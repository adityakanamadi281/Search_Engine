from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .index import load_documents
from .search import SearchEngine

APP_ROOT = Path(__file__).resolve().parent.parent
DOCS_PATH = APP_ROOT / "data" / "documents.json"

app = FastAPI(title="BM25 Search API", version="0.1.0")


class SearchRequest(BaseModel):
    query: str = Field(..., description="Text to search for")
    limit: int = Field(5, ge=1, le=25, description="Maximum results to return")


class SearchResult(BaseModel):
    id: str
    title: str
    score: float
    excerpt: str
    source: str | None = None


class SearchResponse(BaseModel):
    query: str
    count: int
    results: List[SearchResult]


def _create_engine() -> SearchEngine:
    documents = load_documents(DOCS_PATH)
    return SearchEngine(documents)


engine = _create_engine()


@app.get("/health")
def health() -> Dict[str, Any]:
    return {"status": "ok"}


@app.post("/search", response_model=SearchResponse)
def search(req: SearchRequest) -> SearchResponse:
    try:
        results = engine.search(req.query, limit=req.limit)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    return SearchResponse(query=req.query, count=len(results), results=results)

