from __future__ import annotations

from rag_app.config import ProjectPaths
from rag_app.ingestion import ingest_documents


def main() -> None:
    paths = ProjectPaths.from_environment()
    paths.documents_dir.mkdir(parents=True, exist_ok=True)
    count = ingest_documents(paths)
    print(f"Indexed {count} chunks into {paths.chroma_dir}")


if __name__ == "__main__":
    main()
