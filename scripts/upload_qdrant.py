import json
from pathlib import Path

import numpy as np
import yaml

from app.rag.vector_store import VectorStore


def upload_data(params_file: str = "params.yaml") -> None:
    with open(params_file, "r", encoding="utf-8") as f:
        params = yaml.safe_load(f)

    embeddings_path = Path(params["paths"]["embeddings"])
    metadata_path = Path(params["paths"]["metadata"])

    embeddings = np.load(embeddings_path)

    with open(metadata_path, "r", encoding="utf-8") as f:
        metadata = [json.loads(line) for line in f]

    vector_store = VectorStore(
        url=params["qdrant"]["url"],
        collection_name=params["qdrant"]["collection_name"],
        vector_size=params["qdrant"]["vector_size"],
    )

    vector_store.recreate_collection()
    vector_store.upload(embeddings, metadata)

    print(f"uploaded vectors: {len(embeddings)}")

    done_path = Path("data/processed/qdrant_upload_done.txt")
    done_path.write_text("ok", encoding="utf-8")


if __name__ == "__main__":
    upload_data()