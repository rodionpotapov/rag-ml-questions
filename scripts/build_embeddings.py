import json
from pathlib import Path

import numpy as np
import yaml

from app.rag.embedder import Embedder


def create_embeddings() -> None:
    with open("params.yaml", "r", encoding="utf-8") as f:
        params = yaml.safe_load(f)

    chunks_path = Path(params["paths"]["chunks"])
    embeddings_path = Path(params["paths"]["embeddings"])
    metadata_path = Path(params["paths"]["metadata"])

    model_name = params["embedding"]["model_name"]
    batch_size = params["embedding"]["batch_size"]

    embeddings_path.parent.mkdir(parents=True, exist_ok=True)
    metadata_path.parent.mkdir(parents=True, exist_ok=True)

    with open(chunks_path, "r", encoding="utf-8") as f:
        chunks = [json.loads(line) for line in f]

    texts = [chunk["text"] for chunk in chunks]

    embedder = Embedder(model_name)
    embeddings = embedder.encode(texts, batch_size=batch_size)

    np.save(embeddings_path, embeddings)

    with open(metadata_path, "w", encoding="utf-8") as f:
        for chunk in chunks:
            f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    print(f"chunks: {len(chunks)}")
    print(f"embeddings shape: {embeddings.shape}")
    print(f"saved embeddings: {embeddings_path}")
    print(f"saved metadata: {metadata_path}")


if __name__ == "__main__":
    create_embeddings()