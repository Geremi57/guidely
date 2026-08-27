from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile

from services.metrics import metrics
# from services.faiss_store import FaissStore
from services.indexer import index_document
from services.index_store import store

router = APIRouter()

DATA_DIR = Path("data/sample-docs")
DATA_DIR.mkdir(parents=True, exist_ok=True)

# store = FaissStore()


@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required.",
        )

    if not file.filename.endswith(".txt"):
        raise HTTPException(
            status_code=400,
            detail="Only .txt files are currently supported.",
        )

    file_path = DATA_DIR / file.filename

    try:
        contents = await file.read()
        file_path.write_bytes(contents)

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="Failed to save document.",
        ) from exc

    return {
        "message": "Document uploaded successfully.",
        "file": file.filename,
    }


@router.post("/documents/reindex")
def reindex_documents():
    # global store

    # store = FaissStore()

    store.clear()

    indexed_files = 0
    total_chunks = 0

    try:
        for file_path in DATA_DIR.glob("*.txt"):
            chunks = index_document(file_path, store)

            indexed_files += 1
            total_chunks += chunks

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to reindex documents: {exc}",
        ) from exc

    metrics.set_index_stats(
        documents=indexed_files,
        chunks=total_chunks,
    )   

    return {
        "message": "Documents reindexed successfully.",
        "files": indexed_files,
        "chunks": total_chunks,
    }