from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class CollectionRef:
    name: str


class PersistentClient:
    def __init__(self, path: str) -> None:
        self.path = Path(path)
        self.path.mkdir(parents=True, exist_ok=True)

    def get_or_create_collection(self, name: str, embedding_function: Any | None = None):
        del embedding_function
        collection = Collection(self.path, name)
        collection._ensure_exists()
        return collection

    def get_collection(self, name: str):
        collection = Collection(self.path, name)
        if not collection.file_path.exists():
            raise ValueError(f"Collection does not exist: {name}")
        return collection

    def list_collections(self):
        return [CollectionRef(_decode_name(path.stem)) for path in sorted(self.path.glob("*.json"))]

    def delete_collection(self, name: str) -> None:
        collection = Collection(self.path, name)
        if collection.file_path.exists():
            collection.file_path.unlink()


class Collection:
    def __init__(self, base_path: Path, name: str) -> None:
        self.base_path = base_path
        self.name = name
        self.file_path = base_path / f"{_encode_name(name)}.json"

    def count(self) -> int:
        return len(self._load()["ids"])

    def add(
        self,
        ids: list[str],
        documents: list[str],
        metadatas: list[dict] | None = None,
        embeddings: list[list[float]] | None = None,
    ) -> None:
        data = self._load()
        metadatas = metadatas or [{} for _ in documents]
        embeddings = embeddings or [[] for _ in documents]
        existing = {record_id: index for index, record_id in enumerate(data["ids"])}

        for index, record_id in enumerate(ids):
            document = documents[index]
            metadata = metadatas[index] if index < len(metadatas) else {}
            embedding = embeddings[index] if index < len(embeddings) else []
            if record_id in existing:
                target = existing[record_id]
                data["documents"][target] = document
                data["metadatas"][target] = metadata
                data["embeddings"][target] = embedding
            else:
                data["ids"].append(record_id)
                data["documents"].append(document)
                data["metadatas"].append(metadata)
                data["embeddings"].append(embedding)
        self._save(data)

    def upsert(self, **kwargs) -> None:
        self.add(**kwargs)

    def get(self, include: list[str] | None = None, limit: int | None = None):
        data = self._load()
        end = limit if limit is not None else len(data["ids"])
        result = {"ids": data["ids"][:end]}
        include = include or ["documents", "metadatas"]
        for field in include:
            if field in data:
                result[field] = data[field][:end]
        return result

    def query(
        self,
        query_embeddings: list[list[float]],
        n_results: int = 4,
        include: list[str] | None = None,
    ):
        data = self._load()
        query_embedding = query_embeddings[0] if query_embeddings else []
        scored = []
        for index, embedding in enumerate(data["embeddings"]):
            similarity = _cosine_similarity(query_embedding, embedding)
            scored.append((index, similarity))
        scored.sort(key=lambda item: item[1], reverse=True)
        selected = scored[:n_results]
        include = include or ["documents", "metadatas", "distances"]

        result = {"ids": [[data["ids"][index] for index, _score in selected]]}
        if "documents" in include:
            result["documents"] = [[data["documents"][index] for index, _score in selected]]
        if "metadatas" in include:
            result["metadatas"] = [[data["metadatas"][index] for index, _score in selected]]
        if "embeddings" in include:
            result["embeddings"] = [[data["embeddings"][index] for index, _score in selected]]
        if "distances" in include:
            result["distances"] = [[1.0 - score for _index, score in selected]]
        return result

    def _ensure_exists(self) -> None:
        if not self.file_path.exists():
            self._save({"ids": [], "documents": [], "metadatas": [], "embeddings": []})

    def _load(self) -> dict[str, list]:
        self._ensure_exists()
        with self.file_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def _save(self, data: dict[str, list]) -> None:
        self.base_path.mkdir(parents=True, exist_ok=True)
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)


def _cosine_similarity(left: list[float], right: list[float]) -> float:
    if not left or not right:
        return 0.0
    size = min(len(left), len(right))
    numerator = sum(left[index] * right[index] for index in range(size))
    left_norm = math.sqrt(sum(value * value for value in left))
    right_norm = math.sqrt(sum(value * value for value in right))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return numerator / (left_norm * right_norm)


def _encode_name(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", name)


def _decode_name(name: str) -> str:
    return name
