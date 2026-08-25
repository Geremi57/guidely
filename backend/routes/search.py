from pathlib import Path

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from services.faiss_store import FaissStore
from services.indexer import index_document
from services.retriever import retrieve
from services.llm import generate_answer
from services.index_store import store
from services.metrics import metrics
import time

router = APIRouter()

# store = FaissStore()
# indexed = False


class SearchRequest(BaseModel):
    query: str


# def ensure_index():
#     global indexed

#     if indexed:
#         return

#     docs = Path("data/sample-docs")

#     for file in docs.glob("*.txt"):
#         index_document(file, store)

#     indexed = True


@router.post("/search")
def search(request: SearchRequest):
    start = time.perf_counter()

    if not request.query.strip():
        metrics.record_error("empty_query")

        raise HTTPException(
            status_code=400,
            detail="Query cannot be empty.",
        )

    try:
        results = retrieve(request.query, store, k=3)

        if not results:
            metrics.record_error("no_results")

            latency_ms = (time.perf_counter() - start) * 1000
            metrics.record_query(latency_ms)

            return {
                "query": request.query,
                "answer": "I couldn't find information relevant to your question in the knowledge base.",
                "sources": [],
            }

        response = generate_answer(
            request.query,
            results,
        )

        latency_ms = (time.perf_counter() - start) * 1000
        metrics.record_query(latency_ms)

        return {
            "query": request.query,
            "answer": response["answer"],
            "sources": response["sources"],
        }

    except Exception:
        metrics.record_error("search_failure")
        raise