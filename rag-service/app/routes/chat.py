
from fastapi import APIRouter, HTTPException

from app.models.chat import ChatRequest, ChatResponse
from app.services.retrieval import retrieve_relevant_chunks
from app.services.llm import generate_answer
from app.services.cache import get_cached_answer, save_cached_answer

router = APIRouter(
    prefix="/api/v1/chat",
    tags=["Chat"]
)


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:
        question = request.question.strip()

        # Step 1: Check response cache
        cached_answer = get_cached_answer(question)

        if cached_answer:
            print("Cache HIT: Returning saved answer")

            return ChatResponse(answer=cached_answer)

        print("Cache MISS: Generating a new answer")

        # Step 2: Retrieve relevant portfolio information
        relevant_chunks = retrieve_relevant_chunks(
            question=question,
            top_k=3
        )

        if not relevant_chunks:
            return ChatResponse(
                answer="I couldn't find that information in Yash's portfolio."
            )

        # Step 3: Build context
        context = "\n\n".join(
            chunk["text"] for chunk in relevant_chunks
        )

        # Step 4: Generate answer
        answer = generate_answer(
            question=question,
            context=context
        )

        # Step 5: Save generated answer in cache
        save_cached_answer(
            question=question,
            answer=answer
        )

        return ChatResponse(answer=answer)

    except RuntimeError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        ) from error

    except Exception as error:
        print(f"Chat error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Something went wrong while processing your question."
        ) from error
