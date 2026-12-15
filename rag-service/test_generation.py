from app.services.retrieval import retrieve_relevant_chunks
from app.services.llm import generate_answer


def main():

    question = "What technologies and programming skills does Yash know?"

    print("Question:", question)

    print("\nRetrieving relevant information...")

    results = retrieve_relevant_chunks(
        question=question,
        top_k=3
    )

    if not results:
        print("No relevant portfolio information found.")
        return

    context = "\n\n".join(
        result["text"] for result in results
    )

    print("\nGenerating answer using Gemini...")

    answer = generate_answer(
        question=question,
        context=context
    )

    print("\n--- Gemini Answer ---")
    print(answer)


if __name__ == "__main__":
    main()
