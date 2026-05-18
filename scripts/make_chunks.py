import json
from pathlib import Path

import yaml

from app.rag.chunker import chunk_page


def main() -> None:
    with open("params.yaml", "r", encoding="utf-8") as f:
        params = yaml.safe_load(f)

    input_path = Path(params["paths"]["parsed_pages"])
    output_path = Path(params["paths"]["chunks"])

    chunk_size_chars = params["chunking"]["chunk_size_chars"]
    overlap_chars = params["chunking"]["overlap_chars"]

    output_path.parent.mkdir(parents=True, exist_ok=True)

    all_chunks = []

    with open(input_path, "r", encoding="utf-8") as f:
        for line in f:
            page = json.loads(line)
            chunks = chunk_page(page, chunk_size_chars, overlap_chars)
            all_chunks.extend(chunks)

    with open(output_path, "w", encoding="utf-8") as f:
        for chunk in all_chunks:
            f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    print(f"loaded pages from: {input_path}")
    print(f"saved chunks: {len(all_chunks)}")
    print(f"output: {output_path}")


if __name__ == "__main__":
    main()