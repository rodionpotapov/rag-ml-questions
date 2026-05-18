import os
from pathlib import Path

import yaml


def load_params() -> dict:
    params_path = os.getenv("PARAMS_PATH", "params.yaml")

    with open(params_path, "r", encoding="utf-8") as f:
        params = yaml.safe_load(f)

    if os.getenv("QDRANT_URL"):
        params["qdrant"]["url"] = os.getenv("QDRANT_URL")

    if os.getenv("CLICKHOUSE_HOST"):
        params["clickhouse"]["host"] = os.getenv("CLICKHOUSE_HOST")

    if os.getenv("CLICKHOUSE_PORT"):
        params["clickhouse"]["port"] = int(os.getenv("CLICKHOUSE_PORT"))

    if os.getenv("OLLAMA_HOST"):
        params["ollama"]["host"] = os.getenv("OLLAMA_HOST")

    return params