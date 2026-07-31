from fastapi import FastAPI

from routes.documents import router as documents_router
from routes.search import router as search_router
from routes.metrics import router as metrics_router

app = FastAPI(
    title="Guidely API",
    version="1.0.0",
    description="Internal Knowledge Assistant API"
)

app.include_router(documents_router)
app.include_router(search_router)
app.include_router(metrics_router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Guidely API!"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }