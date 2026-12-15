
from app.services.document_loader import load_portfolio_document
from app.services.chunking import split_text


def main():
    document = load_portfolio_document()

    chunks = split_text(
        text=document,
        chunk_size=700
    )

    print("Document loaded successfully!")
    print("Total characters:", len(document))
    print("Total chunks:", len(chunks))

    for index, chunk in enumerate(chunks, start=1):
        print(f"\n--- Chunk {index} ---")
        print(chunk)


if __name__ == "__main__":
    main()
