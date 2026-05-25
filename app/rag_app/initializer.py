from __future__ import annotations

import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .config import ProjectPaths
from .document_loaders import SUPPORTED_SUFFIXES, load_document_chunks
from .store import KnowledgeStore


@dataclass(frozen=True)
class InitResult:
    document_count: int
    chunk_count: int
    documents_dir: Path
    chroma_dir: Path


def initialize_knowledge_base(
    selected_files: Any = None,
    source_folder: str | None = None,
    paths: ProjectPaths | None = None,
) -> InitResult:
    project_paths = paths or ProjectPaths.from_environment()
    project_paths.documents_dir.mkdir(parents=True, exist_ok=True)

    uploaded_paths = _uploaded_file_paths(selected_files)
    folder_path = Path(source_folder).expanduser() if source_folder and source_folder.strip() else None

    if uploaded_paths:
        _replace_documents_from_files(uploaded_paths, project_paths.documents_dir)
    elif folder_path:
        _replace_documents_from_folder(folder_path, project_paths.documents_dir)

    chunks = load_document_chunks(project_paths.documents_dir)
    chunk_count = KnowledgeStore(project_paths.chroma_dir).rebuild(
        [(chunk.text, chunk.metadata) for chunk in chunks]
    )
    return InitResult(
        document_count=len({chunk.metadata["source"] for chunk in chunks}),
        chunk_count=chunk_count,
        documents_dir=project_paths.documents_dir,
        chroma_dir=project_paths.chroma_dir,
    )


def _replace_documents_from_folder(source_folder: Path, documents_dir: Path) -> None:
    if not source_folder.exists() or not source_folder.is_dir():
        raise ValueError(f"Document source folder was not found: {source_folder}")

    _clear_supported_documents(documents_dir)
    for source_file in sorted(source_folder.rglob("*")):
        if source_file.is_file() and source_file.suffix.lower() in SUPPORTED_SUFFIXES:
            relative = source_file.relative_to(source_folder)
            target = documents_dir / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_file, target)


def _replace_documents_from_files(source_files: list[Path], documents_dir: Path) -> None:
    _clear_supported_documents(documents_dir)
    for source_file in source_files:
        if source_file.is_file() and source_file.suffix.lower() in SUPPORTED_SUFFIXES:
            target = _unique_target(documents_dir / source_file.name)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_file, target)


def _clear_supported_documents(documents_dir: Path) -> None:
    documents_dir.mkdir(parents=True, exist_ok=True)
    for path in sorted(documents_dir.rglob("*"), reverse=True):
        if path.is_file() and path.suffix.lower() in SUPPORTED_SUFFIXES:
            path.unlink()
    for path in sorted(documents_dir.rglob("*"), reverse=True):
        if path.is_dir():
            try:
                path.rmdir()
            except OSError:
                pass


def _uploaded_file_paths(selected_files: Any) -> list[Path]:
    if not selected_files:
        return []
    if isinstance(selected_files, (str, Path)):
        return [Path(selected_files)]
    paths: list[Path] = []
    for item in selected_files:
        if isinstance(item, (str, Path)):
            paths.append(Path(item))
        elif isinstance(item, dict):
            name = item.get("name") or item.get("path")
            if name:
                paths.append(Path(name))
        elif hasattr(item, "name"):
            paths.append(Path(item.name))
        elif hasattr(item, "path"):
            paths.append(Path(item.path))
    return paths


def _unique_target(target: Path) -> Path:
    if not target.exists():
        return target
    stem = target.stem
    suffix = target.suffix
    parent = target.parent
    index = 2
    while True:
        candidate = parent / f"{stem}-{index}{suffix}"
        if not candidate.exists():
            return candidate
        index += 1
