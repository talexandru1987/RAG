import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[2]
INGEST_COMMAND = [sys.executable, "ingest.py"]


@pytest.fixture()
def isolated_public_workspace(tmp_path):
    documents_dir = PROJECT_ROOT / "documents"
    chroma_dir = PROJECT_ROOT / "chroma_db"
    managed_paths = (documents_dir, chroma_dir)
    backups = []

    for path in managed_paths:
        if path.exists():
            backup_path = tmp_path / f"backup_{path.name}"
            shutil.move(str(path), str(backup_path))
            backups.append((path, backup_path))

    documents_dir.mkdir(parents=True, exist_ok=True)

    try:
        yield documents_dir, chroma_dir
    finally:
        for path in managed_paths:
            if path.is_dir():
                shutil.rmtree(path)
            elif path.exists():
                path.unlink()
        for original_path, backup_path in backups:
            if backup_path.exists():
                shutil.move(str(backup_path), str(original_path))


def _write_docx(path: Path, text: str) -> None:
    document_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    <w:p><w:r><w:t>{text}</w:t></w:r></w:p>
  </w:body>
</w:document>
"""
    content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>
"""
    relationships = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>
"""
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("[Content_Types].xml", content_types)
        archive.writestr("_rels/.rels", relationships)
        archive.writestr("word/document.xml", document_xml)


def _pdf_literal(text: str) -> str:
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def _write_pdf(path: Path, text: str) -> None:
    stream = f"BT /F1 18 Tf 72 720 Td ({_pdf_literal(text)}) Tj ET"
    objects = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        f"<< /Length {len(stream.encode('ascii'))} >>\nstream\n{stream}\nendstream",
    ]
    pdf = "%PDF-1.4\n"
    offsets = []
    for index, obj in enumerate(objects, start=1):
        offsets.append(len(pdf.encode("ascii")))
        pdf += f"{index} 0 obj\n{obj}\nendobj\n"
    xref_offset = len(pdf.encode("ascii"))
    pdf += "xref\n0 6\n0000000000 65535 f \n"
    for offset in offsets:
        pdf += f"{offset:010d} 00000 n \n"
    pdf += "trailer\n<< /Root 1 0 R /Size 6 >>\nstartxref\n"
    pdf += f"{xref_offset}\n%%EOF\n"
    path.write_bytes(pdf.encode("ascii"))


def _run_ingestion() -> subprocess.CompletedProcess:
    env = os.environ.copy()
    env["PYTHONUNBUFFERED"] = "1"
    return subprocess.run(
        INGEST_COMMAND,
        cwd=PROJECT_ROOT,
        env=env,
        text=True,
        capture_output=True,
        timeout=180,
    )


def _load_chroma_records(chroma_dir: Path):
    try:
        import chromadb
    except ImportError:
        pytest.fail("The prompt requires Chroma, but the chromadb package is not importable.", pytrace=False)

    client = chromadb.PersistentClient(path=str(chroma_dir))
    records = []
    for collection_ref in client.list_collections():
        collection_name = getattr(collection_ref, "name", collection_ref)
        collection = client.get_collection(name=collection_name)
        count = collection.count()
        if count == 0:
            continue
        batch = collection.get(
            include=["documents", "metadatas", "embeddings"],
            limit=min(count, 200),
        )
        documents = batch.get("documents") or []
        metadatas = batch.get("metadatas") or []
        embeddings = batch.get("embeddings")
        for index, document in enumerate(documents):
            metadata = metadatas[index] if index < len(metadatas) else None
            embedding = embeddings[index] if embeddings is not None and index < len(embeddings) else None
            records.append(
                {
                    "document": document or "",
                    "metadata": metadata,
                    "embedding": embedding,
                }
            )
    return records


def _has_embedding_vector(value) -> bool:
    if value is None:
        return False
    try:
        return len(value) > 0
    except TypeError:
        return False


def test_ingestion_indexes_pdf_docx_chunks_metadata_and_embeddings(isolated_public_workspace):
    documents_dir, chroma_dir = isolated_public_workspace
    _write_pdf(
        documents_dir / "source_policy.pdf",
        "PDF source covers the quarterly retention standard.",
    )
    _write_docx(
        documents_dir / "onboarding_notes.docx",
        "DOCX source covers the customer onboarding checklist.",
    )

    result = _run_ingestion()

    assert result.returncode == 0, (
        "The public command `python ingest.py` must complete successfully for approved "
        f"PDF and .docx files.\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
    )
    assert chroma_dir.exists(), "Ingestion must create the public `chroma_db/` persistence artifact."

    records = _load_chroma_records(chroma_dir)
    assert records, "The Chroma database must contain indexed records after ingestion."

    stored_text = "\n".join(record["document"] for record in records).lower()
    assert "quarterly retention standard" in stored_text, "PDF text must be extracted and stored as searchable chunks."
    assert "customer onboarding checklist" in stored_text, ".docx text must be extracted and stored as searchable chunks."

    for phrase in ("quarterly retention standard", "customer onboarding checklist"):
        matching_records = [record for record in records if phrase in record["document"].lower()]
        assert matching_records, f"The indexed Chroma data must include a chunk containing `{phrase}`."
        assert any(record["metadata"] for record in matching_records), (
            "Indexed chunks must include stored metadata in the public Chroma database."
        )

    assert any(_has_embedding_vector(record["embedding"]) for record in records), (
        "Indexed chunks must include stored embeddings in the public Chroma database."
    )


def test_ingestion_uses_documents_folder_as_the_input_boundary(isolated_public_workspace, tmp_path):
    documents_dir, chroma_dir = isolated_public_workspace
    _write_docx(
        documents_dir / "approved_runbook.docx",
        "Approved document contains the restart window procedure.",
    )
    _write_docx(
        tmp_path / "outside_documents_folder.docx",
        "Outside document contains the unapproved payroll escalation secret.",
    )

    result = _run_ingestion()

    assert result.returncode == 0, (
        "The public command `python ingest.py` must complete successfully when approved "
        f"documents are present in `documents/`.\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
    )

    records = _load_chroma_records(chroma_dir)
    stored_text = "\n".join(record["document"] for record in records).lower()
    assert "restart window procedure" in stored_text, "Ingestion must process approved files from `documents/`."
    assert "unapproved payroll escalation secret" not in stored_text, (
        "Ingestion must not index files that are outside the public `documents/` input folder."
    )
