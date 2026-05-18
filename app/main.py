from fastapi import FastAPI
from app.schemas import AskRequest, AskResponse
from app.rag.embedder import Embedder
from app.rag.retriever import Retriever
from app.rag.generator import Generator
from app.rag.pipeline import RagPipeline
from app.rag.vector_store import VectorStore
from app.logging.clickhouse_logger import ClickHouseLogger
import time
import datetime
import yaml
import os


app = FastAPI()

@app.get('/health')
async def health():
    return {'status': 'ok'}


def load_params():
    params_path = os.getenv("PARAMS_PATH", "params.yaml")
    with open(params_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def build_pipeline():
    params = load_params()

    retriever = Retriever(
        embedder=Embedder(
            model_name = params["embedding"]["model_name"]
        ),
        vector_store = VectorStore(
            url = params["qdrant"]["url"],
            collection_name = params["qdrant"]["collection_name"],
            vector_size = params["qdrant"]["vector_size"],
        ),
        top_k = params["retrieval"]["top_k"],
    )

    generator = Generator(
        model_name = params["llm"]["model_name"],
        temperature = params["llm"]["temperature"],
        host=params["ollama"]["host"]
    )
    return RagPipeline(retriever, generator)

pipeline = build_pipeline()
def get_logger():
    params = load_params()
    logger = ClickHouseLogger(
            host=params["clickhouse"]["host"],
            port=params["clickhouse"]["port"],
            database=params["clickhouse"]["database"],
            username=params["clickhouse"]["username"],
            password=params["clickhouse"]["password"],
        )
    return logger

logger = get_logger()

@app.post("/ask", response_model=AskResponse)
async def ask(request: AskRequest):
    start = time.time()

    try:
        result = pipeline.ask(request.question)
        latency_ms = int((time.time() - start) * 1000)

        logger.log(
            question=request.question,
            answer=result["answer"],
            sources=result["sources"],
            latency_ms=latency_ms,
            status="успех",
            error="",
        )

        return result

    except Exception as e:
        latency_ms = int((time.time() - start) * 1000)

        logger.log(
            question=request.question,
            answer="",
            sources=[],
            latency_ms=latency_ms,
            status="error",
            error=str(e),
        )

        raise