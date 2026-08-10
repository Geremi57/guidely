from pathlib import Path

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from services.faiss_store import FaissStore
from services.indexer import index_document
from services.retriever import retrieve
from services.llm import generate_answer
from services.index_store import store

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
    if not request.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Query cannot be empty.",
        )

    # ensure_index()

    results = retrieve(request.query, store, k=3)

    response = generate_answer(
        request.query,
        results,
    )

    return {
        "query": request.query,
        "answer": response["answer"],
        "sources": response["sources"],
    }