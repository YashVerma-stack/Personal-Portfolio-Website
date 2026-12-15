from app.services.document_loader import load_portfolio_document
from app.services.chunking import split_text
from app.services.embedding import generate_embedding


def main():

    document = load_portfolio_document()

    chunks = split_text(
        text=document,
        chunk_size=700
    )

    print("Total chunks:", len(chunks))

    # Generate embedding for the first chunk
    vector = generate_embedding(chunks[0])

    print("\nEmbedding generated successfully!")
    print("Vector dimensions:", len(vector))
    print("First 5 values:", vector[:5])


if __name__ == "__main__":
    main()