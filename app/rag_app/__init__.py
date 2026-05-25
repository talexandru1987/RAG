"""Portable local RAG application package."""

from .config import ProjectPaths
from .ingestion import ingest_documents
from .qa import RAGAssistant

__all__ = ["ProjectPaths", "RAGAssistant", "ingest_documents"]
