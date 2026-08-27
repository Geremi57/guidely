from pathlib import Path

from fastapi import APIRouter

from services.index_store import store
from services.metrics import get_metrics


from services.metrics import metrics

router = APIRouter()


@router.get("/")
async def metrics():
    documents = len(list(DATA_DIR.glob("*.txt")))
    chunks = len(store.metadata)

    return get_metrics(
        documents=documents,
        chunks=chunks,
    )
