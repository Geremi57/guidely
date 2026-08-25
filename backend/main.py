from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


from routes.search import router as search_router
from routes.documents import router as documents_router
from routes.metrics import router as metrics_router



app = FastAPI(title="Guidely API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(metrics_router, prefix="/api")
app.include_router(search_router, prefix="/api")
app.include_router(documents_router, prefix="/api")


@app.get("/")
def root():
    return {"message": "Guidely API is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}