def chunk_page(page: dict, chunk_size_chars: int, overlap_chars: int) -> list[dict]:
    text = page["text"]
    chunks = []

    step = chunk_size_chars - overlap_chars

    for chunk_index, i in enumerate(range(0, len(text), step)):
        chunk_text = text[i : i + chunk_size_chars]

        chunks.append(
            {
                "chunk_id": f"{page['file_name']}:{page['page_number']}:{chunk_index}",
                "file_name": page["file_name"],
                "page_number": page["page_number"],
                "chunk_index": chunk_index,
                "text": chunk_text,
            }
        )

    return chunks