
from google import genai
from google.genai import errors

from app.config import GEMINI_API_KEY, GENERATION_MODEL

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_answer(question: str, context: str) -> str:

    prompt = f"""
You are Yash's personal portfolio assistant.

Answer the visitor's question using ONLY the portfolio
information provided in the context below.

Instructions:
- Write answers in natural, conversational paragraphs.
- Do not use Markdown formatting.
- Do not use headings or subheadings.
- Do not use bullet points or numbered lists.
- Never use **, *, #, or other Markdown symbols.
- Avoid unnecessary introductions.
- Combine related skills and information into meaningful sentences.
- Be friendly, professional, and concise.
- Do not invent skills, experience, or project details.
- If information is unavailable, clearly say so.
- Include relevant project or portfolio links only if they exist in the context.

Portfolio Context:
{context}

Visitor Question:
{question}

Answer:
"""

    try:
        response = client.models.generate_content(
            model=GENERATION_MODEL,
            contents=prompt
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        return response.text.strip()

    except errors.APIError as error:
        if error.code == 503:
            raise RuntimeError(
                "Gemini is temporarily unavailable. Please try again shortly."
            ) from error

        raise RuntimeError(
            f"Gemini API error: {error}"
        ) from error
