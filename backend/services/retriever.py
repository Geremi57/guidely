from typing import List, Dict, Any

from services.embeddings import create_embedding
from services.faiss_store import FaissStore


def retrieve(
    query: str,
    store: FaissStore,
    k: int = 3,
) -> List[Dict[str, Any]]:
    """
    Retrieve the most relevant document chunks for a query.

    Returns a clean list containing the source file,
    retrieved text, and similarity distance.
    """

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    query_embedding = create_embedding(query)

    results = store.search(query_embedding, k=k)

    cleaned_results = []

    for result in results:
        cleaned_results.append({
            "file": result["metadata"]["file"],
            "text": result["metadata"]["text"],
            "distance": result["distance"],
        })

    return cleaned_results