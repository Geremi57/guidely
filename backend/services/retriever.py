from typing import List, Dict, Any

from services.embeddings import create_embedding
from services.faiss_store import FaissStore


def retrieve(
    query: str,
    store: FaissStore,
    k: int = 3,
) -> List[Dict[str, Any]]:
    """
    Convert a user query into an embedding and retrieve
    the k most relevant chunks from FAISS.
    """

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    query_embedding = create_embedding(query)

    return store.search(query_embedding, k=k)