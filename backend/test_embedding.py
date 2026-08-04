from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

embedding = model.encode(
    "Employees receive 20 vacation days."
)

print(type(embedding))
print(embedding.shape)
print(embedding[:5])