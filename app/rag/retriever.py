
class Retriever():
    def __init__(self, embedder, vector_store, top_k):
        self.embedder = embedder
        self.vector_store = vector_store
        self.top_k = top_k

    def retrieve(self, query: str) -> list[dict]:
        embeddings = self.embedder.encode([query], batch_size=1)
        return self.vector_store.search(embeddings[0], top_k=self.top_k)
    
