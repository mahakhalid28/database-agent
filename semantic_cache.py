from sentence_transformers import SentenceTransformer
import numpy as np
import time

print("Loading embedding model (only happens once)...")
_embedder = SentenceTransformer("all-MiniLM-L6-v2")
print("Embedding model ready.")


_semantic_cache = []


SIMILARITY_THRESHOLD = 0.87


def _cosine_similarity(a, b):
    """
    Measures how close two embeddings are in meaning.
    Returns a number from -1 to 1 (1 = identical meaning).
    """
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def get_semantic_cached_response(question: str):
    """
    Check if any past question is semantically close enough
    to this one. Returns the saved result if found, else None.
    """
    if not _semantic_cache:
        print("  [Semantic Cache] MISS — cache is empty")
        return None

    new_embedding = _embedder.encode(question)

    best_match = None
    best_score = -1

    for entry in _semantic_cache:
        score = _cosine_similarity(new_embedding, entry["embedding"])
        if score > best_score:
            best_score = score
            best_match = entry

    if best_score >= SIMILARITY_THRESHOLD:
        print(
            f"  [Semantic Cache] HIT — {best_score:.3f} similarity to: \"{best_match['question']}\""
        )
        return best_match["result"]

    print(
        f"  [Semantic Cache] MISS — closest match was only {best_score:.3f} similarity"
    )
    return None


def save_to_semantic_cache(question: str, result: dict):
    """Save a question's embedding and result for future semantic matching."""
    embedding = _embedder.encode(question)
    _semantic_cache.append(
        {
            "question": question,
            "embedding": embedding,
            "result": result,
            "cached_at": time.strftime("%H:%M:%S"),
        }
    )
