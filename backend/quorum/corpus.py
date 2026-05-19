from __future__ import annotations

import re
from pathlib import Path

from .models import Chunk, Document


HEADER_PATTERN = re.compile(r"^(.+?)\n---\n(.*)$", re.DOTALL)


def load_documents(corpus_dir: Path) -> list[Document]:
    documents: list[Document] = []
    for path in sorted(corpus_dir.rglob("*.txt")):
        parsed = parse_document(path)
        if parsed:
            documents.append(parsed)
    return documents


def parse_document(path: Path) -> Document | None:
    text = path.read_text(encoding="utf-8").strip()
    match = HEADER_PATTERN.match(text)
    if not match:
        return None

    header, body = match.group(1), match.group(2).strip()
    metadata: dict[str, str] = {}
    for line in header.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        metadata[key.strip().lower()] = value.strip()

    return Document(
        doc_id=metadata.get("doc_id", path.stem),
        doc_type=metadata.get("doc_type", "unknown"),
        title=metadata.get("title", path.stem),
        date=metadata.get("date", ""),
        persona=metadata.get("persona", ""),
        company_segment=metadata.get("company_segment", ""),
        plan_type=metadata.get("plan_type", ""),
        workflow=metadata.get("workflow", ""),
        source_reliability=metadata.get("source_reliability", "medium"),
        source_file=path.name,
        body=body,
    )


def chunk_documents(documents: list[Document], max_words: int = 140, overlap: int = 30) -> list[Chunk]:
    chunks: list[Chunk] = []
    for doc in documents:
        words = doc.body.split()
        if not words:
            continue
        step = max(max_words - overlap, 1)
        for index, start in enumerate(range(0, len(words), step)):
            piece = " ".join(words[start : start + max_words]).strip()
            if not piece:
                continue
            chunks.append(
                Chunk(
                    chunk_id=f"{doc.doc_id}#{index + 1}",
                    doc_id=doc.doc_id,
                    source_file=doc.source_file,
                    text=piece,
                    metadata={
                        "doc_id": doc.doc_id,
                        "doc_type": doc.doc_type,
                        "title": doc.title,
                        "date": doc.date,
                        "persona": doc.persona,
                        "company_segment": doc.company_segment,
                        "plan_type": doc.plan_type,
                        "workflow": doc.workflow,
                        "source_reliability": doc.source_reliability,
                        "source_file": doc.source_file,
                    },
                )
            )
    return chunks
