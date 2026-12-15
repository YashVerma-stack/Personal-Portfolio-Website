
import math

from app.services.embedding import generate_embedding
from app.services.vector_store import load_embeddings


def cosine_similarity(
    vector_a: list[float],
    vector_b: list[float]
) -> float:

    if len(vector_a) != len(vector_b):
        raise ValueError("Embedding dimensions do not match.")

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def retrieve_relevant_chunks(
    question: str,
    top_k: int = 3
) -> list[dict]:

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    records = load_embeddings()

    if not records:
        return []

    # Generate embedding for the visitor's question.
    query_vector = generate_embedding(question)

    results = []

    for record in records:

        score = cosine_similarity(
            query_vector,
            record["embedding"]
        )

        results.append({
            "id": record["id"],
            "text": record["text"],
            "score": score
        })

    # Sort by highest similarity first.
    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]
