from pathlib import Path

from services.faiss_store import FaissStore
from services.indexer import index_document
from services.embeddings import create_embedding


store = FaissStore()

file_path = Path("data/sample-docs/leave-policy.txt")

chunk_count = index_document(file_path, store)

print(f"Indexed {chunk_count} chunks.")

query = "How many vacation days do employees receive?"

query_embedding = create_embedding(query)

results = store.search(query_embedding, k=3)

print("\nSearch results:")

for result in results:
    print(result)