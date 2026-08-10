from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile

router = APIRouter()

DATA_DIR = Path("data/sample-docs")
DATA_DIR.mkdir(parents=True, exist_ok=True)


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