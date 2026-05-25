from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ProjectPaths:
    base_dir: Path
    documents_dir: Path
    chroma_dir: Path

    @classmethod
    def from_environment(cls) -> "ProjectPaths":
        configured_base = os.environ.get("RAG_BASE_DIR")
        base_dir = Path(configured_base).expanduser().resolve() if configured_base else Path.cwd().resolve()
        return cls(
            base_dir=base_dir,
            documents_dir=base_dir / "documents",
            chroma_dir=base_dir / "chroma_db",
        )


COLLECTION_NAME = os.environ.get("RAG_CHROMA_COLLECTION", "rag_documents")
DEFAULT_CHUNK_SIZE = int(os.environ.get("RAG_CHUNK_SIZE", "900"))
DEFAULT_CHUNK_OVERLAP = int(os.environ.get("RAG_CHUNK_OVERLAP", "120"))
DEFAULT_RETRIEVAL_COUNT = int(os.environ.get("RAG_RETRIEVAL_COUNT", "4"))
GRADIO_HOST = os.environ.get("GRADIO_HOST", "127.0.0.1")
GRADIO_PORT = int(os.environ.get("GRADIO_PORT", "7860"))
GRADIO_INBROWSER = os.environ.get("GRADIO_INBROWSER", "1").lower() not in {"0", "false", "no"}
