import time

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from services.retriever import retrieve
from services.llm import generate_answer
from services.index_store import store
from services.metrics import (
    record_query_latency,
    record_error,
)

router = APIRouter()


class SearchRequest(BaseModel):
    query: str


@router.post("/search")
def search(request: SearchRequest):
    start = time.perf_counter()

    if not request.query.strip():
        record_error("empty_query")

        raise HTTPException(
            status_code=400,
            detail="Query cannot be empty.",
        )

    try:
        results = retrieve(
            request.query,
            store,
            k=3,
        )

        if not results:
            record_error("no_results")

            latency_ms = (time.perf_counter() - start) * 1000
            record_query_latency(latency_ms)

            return {
                "query": request.query,
                "answer": (
                    "I couldn't find information relevant to "
                    "your question in the knowledge base."
                ),
                "sources": [],
            }

        response = generate_answer(
            request.query,
            results,
        )

        latency_ms = (time.perf_counter() - start) * 1000
        record_query_latency(latency_ms)

        return {
            "query": request.query,
            "answer": response["answer"],
            "sources": response["sources"],
        }

    except HTTPException:
        raise

    except Exception as exc:
        record_error("search_failure")

        raise HTTPException(
            status_code=500,
            detail=f"Search failed: {exc}",
        ) from exc