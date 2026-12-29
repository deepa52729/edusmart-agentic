"""
Search service for the RAG & Multilingual role.
Run from src:   uvicorn api:app --port 8000
Docs/test page: http://localhost:8000/docs
"""
from typing import Literal, Optional
from fastapi import FastAPI
from pydantic import BaseModel, Field
import search_db

app = FastAPI(title="EduSmart RAG search", version="0.1")


class SearchRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=500, description="Student question, Tamil or English")
    k: int = Field(3, ge=1, le=10, description="How many chunks to return")
    lang: Optional[Literal["ta", "en"]] = Field(None, description="Only search this language")
    unit: Optional[int] = Field(None, ge=1, description="Only search this unit")
    include_linked: bool = Field(True, description="Also return the same section in the other language")


class Chunk(BaseModel):
    lang: Literal["ta", "en"]
    chunk_id: int
    unit: Optional[int]
    unit_name: Optional[str]
    section: Optional[str]
    printed_page: Optional[int]
    text: str


class Hit(Chunk):
    score: float
    linked: list[Chunk] = []


class SearchResponse(BaseModel):
    query: str
    results: list[Hit]


@app.get("/health")
def health():
    n = search_db.conn.execute("SELECT count(*) FROM chunks").fetchone()[0]
    return {"status": "ok", "chunks": n}


@app.post("/search", response_model=SearchResponse)
def search(req: SearchRequest):
    hits = []
    for score, c in search_db.search(req.query, k=req.k, lang=req.lang, unit=req.unit):
        other = search_db.linked(c)[:2] if req.include_linked else []
        hits.append({**c, "score": score, "linked": other})
    return {"query": req.query, "results": hits}
