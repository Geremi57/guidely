from services.embeddings import create_embedding
from services.faiss_store import FaissStore

store = FaissStore()

documents = [
    "Employees receive 20 vacation days.",
    "The company allows remote work on Fridays.",
    "Health insurance starts after 30 days."
]


for doc in documents:
    embedding = create_embedding(doc)
    store.add(
        embedding,
        {
            "text": doc
        }
    )

print("Indexed", len(documents), "documents.\n")


query = "How many vacation days do employees get?"

query_embedding = create_embedding(query)

results = store.search(query_embedding)

print("Search Results:\n")

for result in results:
    print(result)