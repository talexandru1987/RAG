from __future__ import annotations

import re
import zipfile
from dataclasses import dataclass
from html import unescape
from pathlib import Path
from xml.etree import ElementTree

from .chunking import chunk_text
from .config import DEFAULT_CHUNK_OVERLAP, DEFAULT_CHUNK_SIZE


SUPPORTED_SUFFIXES = {".pdf", ".docx"}


@dataclass(frozen=True)
class IndexedChunk:
    text: str
    metadata: dict[str, str | int]


def load_document_chunks(documents_dir: Path) -> list[IndexedChunk]:
    documents_dir.mkdir(parents=True, exist_ok=True)
    chunks: list[IndexedChunk] = []
    for path in sorted(documents_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED_SUFFIXES:
            continue
        text = extract_text(path)
        relative_source = path.relative_to(documents_dir).as_posix()
        for chunk_index, chunk in enumerate(
            chunk_text(text, chunk_size=DEFAULT_CHUNK_SIZE, overlap=DEFAULT_CHUNK_OVERLAP)
        ):
            chunks.append(
                IndexedChunk(
                    text=chunk,
                    metadata={
                        "source": relative_source,
                        "source_path": str(path),
                        "extension": path.suffix.lower(),
                        "chunk_index": chunk_index,
                    },
                )
            )
    return chunks


def extract_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return extract_pdf_text(path)
    if suffix == ".docx":
        return extract_docx_text(path)
    return ""


def extract_pdf_text(path: Path) -> str:
    try:
        from pypdf import PdfReader

        reader = PdfReader(str(path))
        page_text = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(page_text)
    except Exception:
        return _extract_pdf_literals(path)


def extract_docx_text(path: Path) -> str:
    try:
        from docx import Document

        document = Document(str(path))
        return "\n".join(paragraph.text for paragraph in document.paragraphs)
    except Exception:
        return _extract_docx_xml_text(path)


def _extract_docx_xml_text(path: Path) -> str:
    try:
        with zipfile.ZipFile(path) as archive:
            xml_bytes = archive.read("word/document.xml")
    except Exception:
        return ""

    try:
        root = ElementTree.fromstring(xml_bytes)
        namespace = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        return "\n".join(node.text or "" for node in root.findall(".//w:t", namespace))
    except ElementTree.ParseError:
        xml = xml_bytes.decode("utf-8", errors="ignore")
        values = re.findall(r"<w:t[^>]*>(.*?)</w:t>", xml)
        return "\n".join(unescape(value) for value in values)


def _extract_pdf_literals(path: Path) -> str:
    data = path.read_bytes().decode("latin-1", errors="ignore")
    values = re.findall(r"\(([^()]*)\)\s*Tj", data)
    array_values = re.findall(r"\[(.*?)\]\s*TJ", data, flags=re.DOTALL)
    for array in array_values:
        values.extend(re.findall(r"\(([^()]*)\)", array))
    return "\n".join(_decode_pdf_literal(value) for value in values)


def _decode_pdf_literal(value: str) -> str:
    value = value.replace(r"\(", "(").replace(r"\)", ")").replace(r"\\", "\\")
    return value.replace(r"\n", "\n").replace(r"\r", "\r").replace(r"\t", "\t")
