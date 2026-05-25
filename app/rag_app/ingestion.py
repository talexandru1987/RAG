from __future__ import annotations

from .config import ProjectPaths
from .initializer import initialize_knowledge_base


def ingest_documents(paths: ProjectPaths | None = None) -> int:
    project_paths = paths or ProjectPaths.from_environment()
    result = initialize_knowledge_base(paths=project_paths)
    return result.chunk_count
