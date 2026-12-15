
from app.services.retrieval import retrieve_relevant_chunks


def main():

    question = "What technologies and programming skills does Yash know?"

    print("User question:", question)
    print("\nSearching portfolio knowledge base...\n")

    results = retrieve_relevant_chunks(
        question=question,
        top_k=3
    )

    if not results:
        print("No relevant information found.")
        return

    for index, result in enumerate(results, start=1):

        print(f"\n--- Result {index} ---")
        print("Similarity score:", round(result["score"], 4))
        print("Content:")
        print(result["text"])


if __name__ == "__main__":
    main()
