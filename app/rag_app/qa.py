from __future__ import annotations

from dataclasses import dataclass
import re

from .config import DEFAULT_RETRIEVAL_COUNT, ProjectPaths
from .llama_client import LlamaCppClient
from .store import KnowledgeStore, RetrievedChunk


@dataclass(frozen=True)
class Answer:
    text: str
    sources: list[str]


class RAGAssistant:
    def __init__(self, paths: ProjectPaths | None = None) -> None:
        self.paths = paths or ProjectPaths.from_environment()
        self.store = KnowledgeStore(self.paths.chroma_dir)
        self.llama = LlamaCppClient()

    def answer(self, question: str, history=None) -> Answer:
        question = question.strip()
        if not question:
            return Answer(text="Ask a question about the indexed documents.", sources=[])

        try:
            chunks = self.store.query(question, n_results=DEFAULT_RETRIEVAL_COUNT)
        except Exception:
            return Answer(
                text="No indexed knowledge base was found. Run `python ingest.py` after adding approved documents.",
                sources=[],
            )

        if not chunks:
            return Answer(text="No relevant indexed source content was found for this question.", sources=[])

        context = _format_context(chunks)
        generated = self.llama.generate(question=question, context=context, history=history)
        if generated:
            return Answer(text=_clean_generated_answer(question, generated), sources=_source_references(chunks))

        fallback_text, fallback_chunks = _fallback_grounded_answer(question, chunks)
        return Answer(text=fallback_text, sources=_source_references(fallback_chunks))


def _format_context(chunks: list[RetrievedChunk]) -> str:
    sections = []
    for index, chunk in enumerate(chunks, start=1):
        source = chunk.metadata.get("source", "unknown source")
        sections.append(f"[{index}] {source}\n{chunk.text}")
    return "\n\n".join(sections)


STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "by",
    "can",
    "do",
    "does",
    "for",
    "from",
    "how",
    "i",
    "in",
    "is",
    "it",
    "me",
    "of",
    "on",
    "or",
    "please",
    "show",
    "tell",
    "that",
    "the",
    "to",
    "what",
    "when",
    "where",
    "which",
    "who",
    "why",
    "with",
    "you",
    "your",
}

GREETINGS = {
    "good afternoon",
    "good evening",
    "good morning",
    "hello",
    "hey",
    "hi",
    "hiya",
}


def _fallback_grounded_answer(question: str, chunks: list[RetrievedChunk]) -> tuple[str, list[RetrievedChunk]]:
    normalized_question = re.sub(r"[^a-z0-9 ]+", "", question.lower()).strip()
    if normalized_question in GREETINGS:
        return (
            "Hi. I am ready to answer questions from the indexed documents. Ask me about a radio model, manufacturer, year, condition, restoration note, or wavelength band.",
            [],
        )

    query_terms = _meaningful_terms(question)
    if not query_terms:
        return (
            "I am ready. Ask me about a radio, year, condition, restoration note, or any other detail from the indexed documents.",
            [],
        )

    evidence_units = _evidence_units(chunks)
    scored_units = sorted(
        ((text, chunk, _term_overlap_score(query_terms, text)) for text, chunk in evidence_units),
        key=lambda item: item[2],
        reverse=True,
    )
    relevant_units = [(text, chunk) for text, chunk, score in scored_units if score > 0]
    if not relevant_units:
        return (
            "I could not find matching evidence for that in the indexed documents. Try asking about a specific radio model, year, manufacturer, condition, or restoration note.",
            [],
        )

    direct = _direct_catalog_answer(question, relevant_units)
    if direct:
        text, used_chunks = direct
        return text, used_chunks

    evidence = _best_evidence_sentences(query_terms, relevant_units)
    if not evidence:
        text, chunk = relevant_units[0]
        evidence = [(chunk.metadata.get("source", "source document"), _trim_text(text, 420), chunk)]

    if len(evidence) == 1:
        source, sentence, chunk = evidence[0]
        return f"Based on {source}, {sentence}", [chunk]

    lines = ["Here is what I found in the indexed documents:"]
    for source, sentence, _chunk in evidence[:4]:
        lines.append(f"- {sentence} ({source})")
    return "\n".join(lines), [chunk for _source, _sentence, chunk in evidence[:4]]


def _meaningful_terms(text: str) -> set[str]:
    return {token for token in re.findall(r"[A-Za-z0-9]+", text.lower()) if token not in STOPWORDS and len(token) > 1}


def _term_overlap_score(query_terms: set[str], text: str) -> int:
    text_terms = set(re.findall(r"[A-Za-z0-9]+", text.lower()))
    return len(query_terms.intersection(text_terms))


def _best_evidence_sentences(
    query_terms: set[str],
    units: list[tuple[str, RetrievedChunk]],
) -> list[tuple[str, str, RetrievedChunk]]:
    evidence: list[tuple[int, str, str, RetrievedChunk]] = []
    for text, chunk in units:
        source = str(chunk.metadata.get("source", "source document"))
        sentences = re.split(r"(?<=[.!?])\s+", text)
        for sentence in sentences:
            score = _term_overlap_score(query_terms, sentence)
            if score > 0:
                evidence.append((score, source, _trim_text(sentence, 420), chunk))
    evidence.sort(key=lambda item: item[0], reverse=True)
    return [(source, sentence, chunk) for _score, source, sentence, chunk in evidence]


def _trim_text(text: str, limit: int) -> str:
    compact = " ".join(text.split())
    if len(compact) <= limit:
        return compact
    return compact[: limit - 1].rstrip() + "..."


def _evidence_units(chunks: list[RetrievedChunk]) -> list[tuple[str, RetrievedChunk]]:
    units: list[tuple[str, RetrievedChunk]] = []
    for chunk in chunks:
        parts = re.split(r"(?=\b\d+\.\s+[A-Z][A-Za-z0-9-])", chunk.text)
        for part in parts:
            cleaned = " ".join(part.split())
            if cleaned:
                units.append((cleaned, chunk))
    return units


def _direct_catalog_answer(
    question: str,
    units: list[tuple[str, RetrievedChunk]],
) -> tuple[str, list[RetrievedChunk]] | None:
    question_lower = question.lower()
    requested_year = _requested_year(question)
    if requested_year:
        matches = [(text, chunk) for text, chunk in units if f"year: {requested_year}" in text.lower() or f"({requested_year})" in text]
        if matches:
            lines = [f"I found these radios from {requested_year}:"]
            for text, chunk in matches[:6]:
                fields = _catalog_fields(text)
                name = fields.get("name", "Unknown model")
                manufacturer = fields.get("manufacturer")
                condition = fields.get("condition")
                detail = f"- {name}"
                if manufacturer:
                    detail += f" by {manufacturer}"
                if condition:
                    detail += f"; condition: {condition}"
                lines.append(detail)
            return "\n".join(lines), [chunk for _text, chunk in matches[:6]]

    best_text, best_chunk = units[0]
    fields = _catalog_fields(best_text)
    if not fields:
        return None

    name = fields.get("name") or fields.get("model") or "That item"
    source = best_chunk.metadata.get("source", "the indexed document")

    field_intents = {
        "condition": ("condition", "is", "condition"),
        "manufacturer": ("manufacturer", "is", "manufacturer"),
        "year": ("year", "is", "year"),
        "type": ("type", "is", "type"),
        "model": ("model", "is", "model"),
        "restoration": ("restoration notes", "are", "restoration_notes"),
        "notes": ("restoration notes", "are", "restoration_notes"),
        "wavelength": ("wavelength bands", "are", "wavelength_bands"),
        "bands": ("wavelength bands", "are", "wavelength_bands"),
        "photos": ("photos", "are", "photos"),
    }
    for trigger, (label, verb, key) in field_intents.items():
        if trigger in question_lower and fields.get(key):
            return f"{name}'s {label} {verb} {fields[key]}.", [best_chunk]

    summary_parts = []
    for key, label in [
        ("type", "a"),
        ("year", "from"),
        ("manufacturer", "made by"),
        ("condition", "condition"),
        ("restoration_notes", "restoration notes"),
    ]:
        value = fields.get(key)
        if not value:
            continue
        if key == "type":
            summary_parts.append(f"{label} {value}")
        elif key == "year":
            summary_parts.append(f"{label} {value}")
        elif key == "condition":
            summary_parts.append(f"{label}: {value}")
        elif key == "manufacturer":
            summary_parts.append(f"{label} {value}")
        else:
            summary_parts.append(f"{label}: {value}")
    if summary_parts:
        return f"{name} is {', '.join(summary_parts)}. This comes from {source}.", [best_chunk]
    return None


def _requested_year(question: str) -> str | None:
    match = re.search(r"\b(19\d{2}|20\d{2})\b", question)
    return match.group(1) if match else None


def _catalog_fields(text: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    name_match = re.match(r"(?:\d+\.\s*)?(.+?)(?=\s+Type:|\s+Year:|$)", text)
    if name_match:
        fields["name"] = name_match.group(1).strip()

    patterns = {
        "type": r"Type:\s*(.*?)(?=\s+Year:|\s+Manufacturer:|\s+Model:|\s+Condition:|\s+Restoration Notes:|\s+Wavelength Bands:|\s+Photos:|$)",
        "year": r"Year:\s*(.*?)(?=\s+Manufacturer:|\s+Model:|\s+Condition:|\s+Restoration Notes:|\s+Wavelength Bands:|\s+Photos:|$)",
        "manufacturer": r"Manufacturer:\s*(.*?)(?=\s+Model:|\s+Condition:|\s+Restoration Notes:|\s+Wavelength Bands:|\s+Photos:|$)",
        "model": r"Model:\s*(.*?)(?=\s+Condition:|\s+Restoration Notes:|\s+Wavelength Bands:|\s+Photos:|$)",
        "condition": r"Condition:\s*(.*?)(?=\s+Restoration Notes:|\s+Wavelength Bands:|\s+Photos:|$)",
        "restoration_notes": r"Restoration Notes:\s*(.*?)(?=\s+Wavelength Bands:|\s+Photos:|$)",
        "wavelength_bands": r"Wavelength Bands:\s*(.*?)(?=\s+Photos:|$)",
        "photos": r"Photos:\s*(.*?)$",
    }
    for key, pattern in patterns.items():
        match = re.search(pattern, text)
        if match:
            fields[key] = match.group(1).strip().rstrip(".")
    return {key: value for key, value in fields.items() if value}


def _source_references(chunks: list[RetrievedChunk]) -> list[str]:
    references: list[str] = []
    seen: set[str] = set()
    for chunk in chunks:
        source = str(chunk.metadata.get("source", "unknown source"))
        chunk_index = chunk.metadata.get("chunk_index")
        label = f"{source}#chunk-{chunk_index}" if chunk_index is not None else source
        if label not in seen:
            seen.add(label)
            references.append(label)
    return references


def _clean_generated_answer(question: str, answer: str) -> str:
    if _user_asked_for_sources(question):
        return answer.strip()

    cleaned_lines = []
    for line in answer.splitlines():
        stripped = line.strip()
        if re.match(r"^(source|sources|citations?)\s*:", stripped, flags=re.IGNORECASE):
            continue
        if "#chunk-" in stripped:
            continue
        cleaned_lines.append(line)
    cleaned = "\n".join(cleaned_lines).strip()
    cleaned = re.sub(r"\s*Source:\s*\[[^\]]+\]\s*[^\n.]+\.?$", "", cleaned, flags=re.IGNORECASE).strip()
    return cleaned or answer.strip()


def _user_asked_for_sources(question: str) -> bool:
    return bool(re.search(r"\b(source|sources|citation|citations|where did|where from)\b", question.lower()))
