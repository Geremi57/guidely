import faiss
import numpy as np


class FaissStore:
    def __init__(self, dimension: int = 384):
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.metadata = []

    def add(self, embedding, metadata):
        vector = np.array([embedding], dtype="float32")
        self.index.add(vector)
        self.metadata.append(metadata)

    def clear(self):
        self.index = faiss.IndexFlatL2(self.dimension)
        self.metadata = []

    def search(self, embedding, k=3):
        vector = np.array([embedding], dtype="float32")

        distances, indices = self.index.search(vector, k)

        results = []

        for distance, idx in zip(distances[0], indices[0]):
            if idx == -1:
                continue

            results.append({
                "distance": float(distance),
                "metadata": self.metadata[idx]
            })

        return results