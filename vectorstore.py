# src/vectorstore.py
import chromadb
import os

class VectorStore:
    def __init__(self):
        db_path = os.path.abspath("./data/indexes")
        print("CHROMA DB:", db_path)

        self.client = chromadb.PersistentClient(path=db_path)

        self.collection = self.client.get_or_create_collection(
            name="kb_gemini",
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(self, texts, metadatas, ids, embeddings):
        self.collection.add(
            documents=texts,
            metadatas=metadatas,
            ids=ids,
            embeddings=embeddings   # ⭐ IMPORTANT
        )

    def query(self, query_embedding, n=4):
        return self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n
        )
