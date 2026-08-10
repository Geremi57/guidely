from pathlib import Path

from services.parser import parse_document
from services.chunker import chunk_text
from services.embeddings import create_embedding
from services.faiss_store import FaissStore


def index_document(file_path: Path, store: FaissStore) -> int:
    """
    Parse, chunk, embed, and store a document.

    Returns the number of chunks indexed.
    """

    text = parse_document(file_path)

    chunks = chunk_text(text)

    for chunk in chunks:
        embedding = create_embedding(chunk)

        metadata = {
            "file": file_path.name,
            "text": chunk,
        }

        store.add(embedding, metadata)

    return len(chunks)