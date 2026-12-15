
from app.services.document_loader import load_portfolio_document
from app.services.chunking import split_text
from app.services.embedding import generate_embedding
from app.services.vector_store import save_embeddings, load_embeddings


def main():

    document = load_portfolio_document()

    chunks = split_text(
        text=document,
        chunk_size=700
    )

    records = []

    for index, chunk in enumerate(chunks):

        print(f"Generating embedding for chunk {index + 1}...")

        vector = generate_embedding(chunk)

        records.append({
            "id": index,
            "text": chunk,
            "embedding": vector
        })

    save_embeddings(records)

    print("\nEmbeddings saved successfully!")

    stored_records = load_embeddings()

    print("Total stored records:", len(stored_records))


if __name__ == "__main__":
    main()
