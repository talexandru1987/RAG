from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import chromadb

from .config import COLLECTION_NAME, DEFAULT_RETRIEVAL_COUNT
from .embeddings import LocalHashEmbeddingFunction


@dataclass(frozen=True)
class RetrievedChunk:
    text: str
    metadata: dict
    distance: float | None = None


class KnowledgeStore:
    def __init__(self, chroma_dir: Path) -> None:
        self.chroma_dir = chroma_dir
        self.embedding_function = LocalHashEmbeddingFunction()
        self.client = chromadb.PersistentClient(path=str(chroma_dir))

    def rebuild(self, chunks: list[tuple[str, dict]]) -> int:
        self.chroma_dir.mkdir(parents=True, exist_ok=True)
        try:
            self.client.delete_collection(COLLECTION_NAME)
        except Exception:
            pass
        collection = self.client.get_or_create_collection(name=COLLECTION_NAME)
        if not chunks:
            return 0

        documents = [text for text, _metadata in chunks]
        metadatas = [metadata for _text, metadata in chunks]
        ids = [f"{metadata.get('source', 'document')}:{metadata.get('chunk_index', index)}" for index, (_text, metadata) in enumerate(chunks)]
        embeddings = self.embedding_function.embed_documents(documents)
        collection.add(ids=ids, documents=documents, metadatas=metadatas, embeddings=embeddings)
        return len(chunks)

    def query(self, question: str, n_results: int = DEFAULT_RETRIEVAL_COUNT) -> list[RetrievedChunk]:
        collection = self.client.get_collection(name=COLLECTION_NAME)
        query_embedding = self.embedding_function.embed_query(question)
        result = collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            include=["documents", "metadatas", "distances"],
        )
        documents = _first_result_list(result.get("documents"))
        metadatas = _first_result_list(result.get("metadatas"))
        distances = _first_result_list(result.get("distances"))
        retrieved: list[RetrievedChunk] = []
        for index, text in enumerate(documents):
            metadata = metadatas[index] if index < len(metadatas) and metadatas[index] else {}
            distance = distances[index] if index < len(distances) else None
            retrieved.append(RetrievedChunk(text=text, metadata=metadata, distance=distance))
        return retrieved


def _first_result_list(value):
    if not value:
        return []
    first = value[0]
    if isinstance(first, list):
        return first
    return value
