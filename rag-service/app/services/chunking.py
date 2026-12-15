
def split_text(
    text: str,
    chunk_size: int = 700
) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    paragraphs = [
        paragraph.strip()
        for paragraph in text.split("\n\n")
        if paragraph.strip()
    ]

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:

        # Split unusually long paragraphs at word boundaries.
        if len(paragraph) > chunk_size:
            if current_chunk:
                chunks.append(current_chunk)
                current_chunk = ""

            words = paragraph.split()
            part = ""

            for word in words:
                candidate = f"{part} {word}".strip()

                if len(candidate) > chunk_size and part:
                    chunks.append(part)
                    part = word
                else:
                    part = candidate

            if part:
                current_chunk = part

            continue

        candidate = (
            f"{current_chunk}\n\n{paragraph}"
            if current_chunk
            else paragraph
        )

        if len(candidate) > chunk_size:
            chunks.append(current_chunk)
            current_chunk = paragraph
        else:
            current_chunk = candidate

    if current_chunk:
        chunks.append(current_chunk)

    return chunks
