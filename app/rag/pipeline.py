
class RagPipeline:
    def __init__(self, retriever, generator):
        self.retriever = retriever
        self.generator = generator

    def ask(self, query: str) -> dict:
        chunks = self.retriever.retrieve(query)
        answer = self.generator.generate(query, chunks)

        sources = [
            {
                "file_name": chunk["file_name"],
                "page_number": chunk["page_number"],
                "score": chunk["score"],
            }
            for chunk in chunks
        ]

        return {
            "answer": answer,
            "sources": sources,
        }