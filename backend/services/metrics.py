import statistics
import time
from collections import Counter
from typing import Any


class Metrics:
    def __init__(self):
        self.query_latencies: list[float] = []
        self.queries_served = 0

        self.cache_hits = 0
        self.cache_misses = 0

        self.errors = Counter()

        self.documents = 0
        self.chunks = 0

    def record_query(self, latency_ms: float) -> None:
        self.query_latencies.append(latency_ms)
        self.queries_served += 1

    def record_cache_hit(self) -> None:
        self.cache_hits += 1

    def record_cache_miss(self) -> None:
        self.cache_misses += 1

    def record_error(self, error_type: str) -> None:
        self.errors[error_type] += 1

    def set_index_stats(self, documents: int, chunks: int) -> None:
        self.documents = documents
        self.chunks = chunks

    def snapshot(self) -> dict[str, Any]:
        latencies = self.query_latencies

        if latencies:
            median = statistics.median(latencies)

            if len(latencies) == 1:
                p95 = latencies[0]
            else:
                sorted_latencies = sorted(latencies)
                index = int(len(sorted_latencies) * 0.95) - 1
                index = max(0, min(index, len(sorted_latencies) - 1))
                p95 = sorted_latencies[index]
        else:
            median = 0
            p95 = 0

        total_cache_operations = self.cache_hits + self.cache_misses

        cache_hit_rate = (
            self.cache_hits / total_cache_operations
            if total_cache_operations
            else 0
        )

        return {
            "documents": self.documents,
            "chunks": self.chunks,
            "queries_served": self.queries_served,
            "latency": {
                "median_ms": round(median, 2),
                "p95_ms": round(p95, 2),
            },
            "embedding_cache": {
                "hits": self.cache_hits,
                "misses": self.cache_misses,
                "hit_rate": round(cache_hit_rate, 4),
            },
            "errors": dict(self.errors),
        }


metrics = Metrics()