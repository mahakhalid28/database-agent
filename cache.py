import time

_cache = {}


def normalize_question(question: str) -> str:
    """
    Cleans up a question before using it as a cache key.
    This catches simple differences like extra spaces or
    different capitalization, without needing embeddings.
    """
    return question.strip().lower()


def get_cached_response(question: str):
    """
    Check if we have a saved answer for this question.
    Returns the cached result if found, otherwise None.
    """
    key = normalize_question(question)
    entry = _cache.get(key)

    if entry is not None:
        print(f"  [Cache] HIT — reusing saved answer (saved at {entry['cached_at']})")
        return entry["result"]

    print(f"  [Cache] MISS — no saved answer found")
    return None


def save_to_cache(question: str, result: dict):
    """Save a question's result so future identical questions can reuse it."""
    key = normalize_question(question)
    _cache[key] = {"result": result, "cached_at": time.strftime("%H:%M:%S")}


def cache_stats():
    """Quick helper to see how many questions are currently cached."""
    return {"cached_questions": len(_cache)}
