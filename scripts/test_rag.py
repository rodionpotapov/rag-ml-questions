from app.rag.pipeline import RagPipeline
from app.rag.generator import Generator
from app.rag.retriever import Retriever
from app.rag.embedder import Embedder
from app.rag.vector_store import VectorStore
import yaml
import os

def load_params():
    params_path = os.getenv("PARAMS_PATH", "params.yaml")
    with open(params_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def main():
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
    pipeline = RagPipeline(retriever, generator)

    print(pipeline.ask("чем отличается L1 регуляризация от L2 регуляризации по найденному контексту?"))

if __name__ == "__main__":
    main()

