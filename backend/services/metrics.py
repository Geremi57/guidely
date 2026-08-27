from statistics import median, quantiles
from typing import Dict


_query_latencies: list[float] = []
_queries_served = 0

_errors: Dict[str, int] = {}

_cache_hits = 0
_cache_misses = 0


def record_query_latency(latency_ms: float) -> None:
    global _queries_served

    _queries_served += 1
    _query_latencies.append(latency_ms)


def record_error(error_type: str) -> None:
    _errors[error_type] = _errors.get(error_type, 0) + 1


def record_cache_hit() -> None:
    global _cache_hits
    _cache_hits += 1


def record_cache_miss() -> None:
    global _cache_misses
    _cache_misses += 1


def get_metrics(documents: int, chunks: int) -> dict:
    if not _query_latencies:
        median_latency = 0
        p95_latency = 0
    else:
        median_latency = median(_query_latencies)

        if len(_query_latencies) >= 2:
            p95_latency = quantiles(
                _query_latencies,
                n=100,
                method="inclusive",
            )[94]
        else:
            p95_latency = _query_latencies[0]

    total_cache_requests = _cache_hits + _cache_misses

    hit_rate = (
        _cache_hits / total_cache_requests
        if total_cache_requests
        else 0
    )

    return {
        "documents": documents,
        "chunks": chunks,
        "queries_served": _queries_served,
        "latency": {
            "median_ms": round(median_latency, 2),
            "p95_ms": round(p95_latency, 2),
        },
        "embedding_cache": {
            "hits": _cache_hits,
            "misses": _cache_misses,
            "hit_rate": round(hit_rate, 3),
        },
        "errors": dict(_errors),
    }