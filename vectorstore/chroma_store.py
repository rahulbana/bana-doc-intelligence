import os
import chromadb
from chromadb.config import Settings as ChromaSettings
from core.types import DocChunk


class ChromaStore:
    def __init__(self, collection: str = "docintel"):
        self.client = chromadb.PersistentClient(path=os.path.join(os.getcwd(), os.getenv("CHROMA_DIR")))
        self.collection = self.client.get_or_create_collection(collection)

    def add_chunks(self, chunks: list[DocChunk]):
        if not chunks:
            return
        self.collection.add(
            embeddings=[c.embed for c in chunks if c.embed is not None],
            ids=[c.chunk_id for c in chunks],
            documents=[c.text for c in chunks],
            metadatas=[c.metadata | {"doc_id": c.doc_id} for c in chunks]
        )

        num_items = self.collection.count()
        print("====" * 20)
        print(f"Number of items in collection: {num_items}")
        print("====" * 20)

    def query(self, query_embeddings: list[float], top_k: int = 5, where: dict | None = None):
        return self.collection.query(query_embeddings=query_embeddings, n_results=top_k, where=where)
    
    def delete_collection(self):
        self.client.delete_collection(self.collection.name)

    def get_All(self):
        num_items = self.collection.count()
        print("====" * 20)
        print(f"Number of items in collection: {num_items}")
        print("====" * 20)
        all_data = self.collection.get(
            ids=None
        )
        print(all_data.keys())
        for doc_id, doc, metadata in zip(all_data["ids"], all_data["documents"], all_data["metadatas"]):
            print(f"ID: {doc_id}, Doc: {doc}, Metadata: {metadata}")
