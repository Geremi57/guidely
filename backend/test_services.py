from services.embeddings import create_embedding

vector = create_embedding(
    "Employees receive 20 vacation days."
)

print(type(vector))
print(len(vector))
print(vector[:5])