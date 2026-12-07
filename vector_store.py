
import os
import sqlite3
import json
import numpy as np

from dotenv import load_dotenv
from langchain_ollama import OllamaEmbeddings

load_dotenv()

DB_PATH = "data/student_vectors.db"

class SQLiteVectorStore:

    def __init__(self):
        os.makedirs("data", exist_ok=True)

        self.embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
        )

        self.create_table()

    def create_table(self):
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS documents (
                    id TEXT PRIMARY KEY,
                    content TEXT,
                    metadata TEXT,
                    embedding TEXT
                )
            """)

    def add_documents(self, documents, ids):
        texts = [doc.page_content for doc in documents]
        vectors = self.embeddings.embed_documents(texts)

        with sqlite3.connect(DB_PATH) as conn:
            for doc, doc_id, vector in zip(documents, ids, vectors):
                conn.execute("""
                    INSERT OR REPLACE INTO documents
                    (id, content, metadata, embedding)
                    VALUES (?, ?, ?, ?)
                """, (
                    doc_id,
                    doc.page_content,
                    json.dumps(doc.metadata),
                    json.dumps(vector)
                ))

    def similarity_search(self, question, k=3):
        query_vector = np.array(
            self.embeddings.embed_query(question)
        )

        with sqlite3.connect(DB_PATH) as conn:
            rows = conn.execute("""
                SELECT content, metadata, embedding
                FROM documents
            """).fetchall()

        results = []

        for content, metadata, embedding in rows:
            stored_vector = np.array(json.loads(embedding))

            similarity = np.dot(query_vector, stored_vector) / (
                np.linalg.norm(query_vector) *
                np.linalg.norm(stored_vector)
            )

            results.append((similarity, content, metadata))

        results.sort(key=lambda item: item[0], reverse=True)

        from langchain_core.documents import Document

        return [
            Document(
                page_content=content,
                metadata=json.loads(metadata)
            )
            for _, content, metadata in results[:k]
        ]

def get_vector_store():
    return SQLiteVectorStore()

def store_documents(chunks):
    vector_store = get_vector_store()

    import hashlib

    ids = []

    for chunk in chunks:
        unique_text = (
            f"{chunk.metadata.get('source', '')}|"
            f"{chunk.metadata.get('page', 0)}|"
            f"{chunk.page_content}"
        )

        ids.append(
            hashlib.sha256(
                unique_text.encode("utf-8")
            ).hexdigest()
        )

    vector_store.add_documents(chunks, ids)

    return vector_store