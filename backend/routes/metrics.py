from fastapi import APIRouter

router = APIRouter(prefix="/metrics", tags=["Metrics"])


@router.get("/")
async def metrics():
    return {
        "documents": 0,
        "chunks": 0,
        "queries": 0
    }