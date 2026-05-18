from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

class VectorStore:
    def __init__(self, url: str, collection_name: str, vector_size: int):
        self.url = url
        self.collection_name = collection_name
        self.vector_size = vector_size
        self.client = QdrantClient(url=self.url)

    def recreate_collection(self) -> None:
        self.client.recreate_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(
                size=self.vector_size,
                distance=Distance.COSINE,
            ),
        )

    def upload(self, embeddings, metadata, batch_size: int = 64) -> None:
        
        for start in range(0, len(embeddings), batch_size):
            end = start + batch_size
            points = []
            for i in range(start, min(end, len(embeddings))):
                points.append(
                    PointStruct(
                        id=i,
                        vector=embeddings[i].tolist(),
                        payload=metadata[i],
                    )
                )
            self.client.upsert(
                collection_name=self.collection_name,
                points=points,
            )

    def search(self, query_vector, top_k: int = 10) -> list[dict]:
        result = self.client.query_points(
            collection_name=self.collection_name,
            query=query_vector.tolist(),
            limit=top_k,
        )

        return [
            {
                **point.payload,
                "score": point.score,
            }
            for point in result.points
        ]