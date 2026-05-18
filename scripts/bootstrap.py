import json
import subprocess
import sys
import time
import urllib.request

from app.config import load_params


def wait_url(url: str, name: str, timeout: int = 180) -> None:
    deadline = time.time() + timeout

    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=5) as response:
                if response.status < 500:
                    print(f"{name} is ready")
                    return
        except Exception:
            time.sleep(2)

    raise RuntimeError(f"{name} is not ready: {url}")


def pull_ollama_model(host: str, model_name: str) -> None:
    url = host.rstrip("/") + "/api/pull"

    payload = json.dumps(
        {
            "name": model_name,
            "stream": False,
        }
    ).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    print(f"pull ollama model: {model_name}")

    with urllib.request.urlopen(request, timeout=3600) as response:
        response.read()

    print(f"model is ready: {model_name}")


def main() -> None:
    params = load_params()

    qdrant_url = params["qdrant"]["url"]
    clickhouse = params["clickhouse"]
    ollama_host = params["ollama"]["host"]
    model_name = params["llm"]["model_name"]

    clickhouse_url = (
        f"http://{clickhouse['host']}:{clickhouse['port']}"
        f"/?user={clickhouse['username']}"
        f"&password={clickhouse['password']}"
        f"&query=SELECT%201"
    )

    wait_url(qdrant_url, "Qdrant")
    wait_url(clickhouse_url, "ClickHouse")
    wait_url(ollama_host, "Ollama")

    pull_ollama_model(ollama_host, model_name)

    print("run dvc repro")
    subprocess.run([sys.executable, "-m", "scripts.parse_pdf"], check=True)
    subprocess.run([sys.executable, "-m", "scripts.make_chunks"], check=True)
    subprocess.run([sys.executable, "-m", "scripts.build_embeddings"], check=True)
    subprocess.run([sys.executable, "-m", "scripts.upload_qdrant"], check=True)

    print("bootstrap finished")


if __name__ == "__main__":
    main()