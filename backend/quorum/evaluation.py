from __future__ import annotations

import json
from pathlib import Path
from statistics import mean

from .corpus import chunk_documents, load_documents
from .retrieval import LexicalRetriever


def load_eval_set(eval_path: Path) -> list[dict]:
    return json.loads(eval_path.read_text(encoding="utf-8"))


def recall_at_k(retrieved_sources: list[str], expected_sources: list[str]) -> float:
    if not expected_sources:
        return 1.0
    retrieved = set(retrieved_sources)
    matched = sum(1 for source in expected_sources if source in retrieved)
    return matched / len(expected_sources)


def reciprocal_rank(retrieved_sources: list[str], expected_sources: list[str]) -> float:
    expected = set(expected_sources)
    for index, source in enumerate(retrieved_sources, start=1):
        if source in expected:
            return 1 / index
    return 0.0


def run_retrieval_eval(corpus_dir: Path, eval_path: Path, top_k: int = 8) -> dict:
    documents = load_documents(corpus_dir)
    chunks = chunk_documents(documents)
    retriever = LexicalRetriever(chunks)
    cases = load_eval_set(eval_path)

    results = []
    for case in cases:
        evidence = retriever.search(case["query"], top_k=top_k)
        retrieved_sources = [item.source_file for item in evidence]
        expected_sources = case.get("expected_sources", [])
        results.append(
            {
                "id": case["id"],
                "query": case["query"],
                "expected_sources": expected_sources,
                "retrieved_sources": retrieved_sources,
                "recall_at_k": round(recall_at_k(retrieved_sources, expected_sources), 3),
                "reciprocal_rank": round(reciprocal_rank(retrieved_sources, expected_sources), 3),
                "hit": any(source in set(retrieved_sources) for source in expected_sources),
            }
        )

    return {
        "top_k": top_k,
        "case_count": len(results),
        "recall_at_k": round(mean(item["recall_at_k"] for item in results), 3) if results else 0,
        "mrr": round(mean(item["reciprocal_rank"] for item in results), 3) if results else 0,
        "hit_rate": round(mean(1 if item["hit"] else 0 for item in results), 3) if results else 0,
        "results": results,
    }
