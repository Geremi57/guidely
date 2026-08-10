from pathlib import Path

from services.faiss_store import FaissStore
from services.indexer import index_document
from services.retriever import retrieve


store = FaissStore()

sample_docs = Path("data/sample-docs")

for file_path in sample_docs.glob("*.txt"):
    count = index_document(file_path, store)
    print(f"Indexed {file_path.name}: {count} chunks")


queries = [
    "How many vacation days do employees receive?",
    "How do I work remotely?",
    "How do I get started as a new employee?",
    "What health insurance benefits are available?",
    "How should I report a security incident?",
]


for query in queries:
    print(f"\nQuestion: {query}")

    results = retrieve(query, store, k=3)

    for i, result in enumerate(results, start=1):
        print(f"\n{i}.")
        print(f"File: {result['file']}")
        print(f"Distance: {result['distance']}")
        print(f"Text: {result['text']}")