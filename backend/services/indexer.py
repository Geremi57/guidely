from pathlib import Path

from services.parser import parse_document
from services.chunker import chunk_text
from services.embeddings import create_embedding
from services.faiss_store import FaissStore
from services.embeddings_cache import (
    cache_document,
    get_cached_document,
)

from services.metrics import (
    record_cache_hit,
    record_cache_miss,
)

def index_document(file_path: Path, store: FaissStore) -> int:
    """
    Parse, chunk, embed, and store a document.

    Uses cached embeddings when the document has not changed.

    Returns the number of chunks indexed.
    """

    cached = get_cached_document(file_path)

    if cached:
        record_cache_hit()
        chunks = cached["chunks"]
        embeddings = cached["embeddings"]

        for chunk, embedding in zip(chunks, embeddings):
            metadata = {
                "file": file_path.name,
                "text": chunk,
            }

            store.add(embedding, metadata)

        print(f"Embedding cache hit: {file_path.name}")

        return len(chunks)
    record_cache_miss()
    text = parse_document(file_path)

    chunks = chunk_text(text)

    embeddings = []

    for chunk in chunks:
        embedding = create_embedding(chunk)
        embeddings.append(embedding)

        metadata = {
            "file": file_path.name,
            "text": chunk,
        }

        store.add(embedding, metadata)

    cache_document(
        file_path,
        chunks,
        embeddings,
    )

    print(f"Embedding cache miss: {file_path.name}")

    return len(chunks)