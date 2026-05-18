from app.rag.vector_store import VectorStore
import yaml
from app.rag.embedder import Embedder



def test_search(query):
    with open('params.yaml', 'r', encoding='utf-8') as f:
        params = yaml.safe_load(f)

    emb_class = Embedder(params["embedding"]["model_name"])

    embedding = emb_class.encode([query], batch_size=1)

    vector_store = VectorStore(
        url=params['qdrant']['url'],
        collection_name=params['qdrant']['collection_name'],
        vector_size=params['qdrant']['vector_size'],
    )


    result = vector_store.search(embedding[0])
    return result


query = "L1 L2 regularization регуляризация лассо ридж"
print(test_search(query))