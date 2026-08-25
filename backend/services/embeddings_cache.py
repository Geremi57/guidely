import hashlib
import json
from pathlib import Path
from typing import Any, Dict, Optional


CACHE_FILE = Path("data/embedding_cache.json")


def _file_hash(file_path: Path) -> str:
    return hashlib.sha256(file_path.read_bytes()).hexdigest()


def load_cache() -> Dict[str, Any]:
    if not CACHE_FILE.exists():
        return {}

    try:
        return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}


def save_cache(cache: Dict[str, Any]) -> None:
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)

    CACHE_FILE.write_text(
        json.dumps(cache),
        encoding="utf-8",
    )


def get_cached_document(
    file_path: Path,
) -> Optional[Dict[str, Any]]:
    cache = load_cache()

    entry = cache.get(file_path.name)

    if not entry:
        return None

    current_hash = _file_hash(file_path)

    if entry.get("hash") != current_hash:
        return None

    return entry


def cache_document(
    file_path: Path,
    chunks: list[str],
    embeddings: list[list[float]],
) -> None:
    cache = load_cache()

    cache[file_path.name] = {
        "hash": _file_hash(file_path),
        "chunks": chunks,
        "embeddings": embeddings,
    }

    save_cache(cache)