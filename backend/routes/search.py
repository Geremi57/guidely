from fastapi import APIRouter

router = APIRouter(prefix="/search", tags=["Search"])


@router.post("/")
async def search():
    return {
        "message": "Search endpoint coming soon."
    }