from google import genai

from app.config import GEMINI_API_KEY, EMBEDDING_MODEL

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_embedding(text: str) -> list[float]:
    """
    Generate an embedding vector for the provided text.
    """

    if not text.strip():
        raise ValueError("Text cannot be empty.")

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text
    )

    if not response.embeddings:
        raise ValueError("Gemini returned no embeddings.")

    return response.embeddings[0].values