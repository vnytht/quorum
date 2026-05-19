from __future__ import annotations

import math
import re
from collections import Counter, defaultdict

from .models import Chunk, Evidence


TOKEN_PATTERN = re.compile(r"[a-zA-Z0-9']+")

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "before", "by", "for", "from",
    "how", "i", "in", "is", "it", "of", "on", "or", "that", "the", "their",
    "to", "we", "what", "when", "where", "why", "with", "off",
}


def tokenize(text: str) -> list[str]:
    return [t.lower() for t in TOKEN_PATTERN.findall(text) if t.lower() not in STOPWORDS]


class LexicalRetriever:
    def __init__(self, chunks: list[Chunk]):
        self.chunks = chunks
        self.doc_tokens = [tokenize(chunk.text + " " + " ".join(chunk.metadata.values())) for chunk in chunks]
        self.term_freqs = [Counter(tokens) for tokens in self.doc_tokens]
        self.doc_freq: Counter[str] = Counter()
        for tokens in self.doc_tokens:
            self.doc_freq.update(set(tokens))
        self.avg_len = sum(len(tokens) for tokens in self.doc_tokens) / max(len(self.doc_tokens), 1)

    def search(
        self,
        query: str,
        top_k: int = 8,
        workflow: str | None = None,
        doc_type: str | None = None,
        doc_types: list[str] | None = None,
    ) -> list[Evidence]:
        query_terms = tokenize(query)
        scores: dict[int, float] = defaultdict(float)
        total_docs = len(self.chunks)
        allowed_doc_types = set(doc_types or [])
        if doc_type:
            allowed_doc_types.add(doc_type)

        for idx, tf in enumerate(self.term_freqs):
            chunk = self.chunks[idx]
            if workflow and chunk.metadata.get("workflow") != workflow:
                continue
            if allowed_doc_types and chunk.metadata.get("doc_type") not in allowed_doc_types:
                continue

            doc_len = max(len(self.doc_tokens[idx]), 1)
            score = 0.0
            for term in query_terms:
                freq = tf.get(term, 0)
                if not freq:
                    continue
                idf = math.log(1 + (total_docs - self.doc_freq[term] + 0.5) / (self.doc_freq[term] + 0.5))
                numerator = freq * 2.2
                denominator = freq + 1.2 * (0.25 + 0.75 * doc_len / max(self.avg_len, 1))
                score += idf * numerator / denominator

            if score > 0:
                scores[idx] = score

        ranked = self._diversify_by_source(sorted(scores.items(), key=lambda item: item[1], reverse=True), top_k)
        max_score = ranked[0][1] if ranked else 1.0
        return [
            self._to_evidence(idx, score / max_score, rank + 1, query_terms)
            for rank, (idx, score) in enumerate(ranked)
        ]

    def _diversify_by_source(self, ranked: list[tuple[int, float]], top_k: int) -> list[tuple[int, float]]:
        selected: list[tuple[int, float]] = []
        seen_sources: set[str] = set()
        deferred: list[tuple[int, float]] = []

        for idx, score in ranked:
            source_file = self.chunks[idx].source_file
            if source_file in seen_sources:
                deferred.append((idx, score))
                continue
            selected.append((idx, score))
            seen_sources.add(source_file)
            if len(selected) == top_k:
                return selected

        for item in deferred:
            selected.append(item)
            if len(selected) == top_k:
                break

        return selected

    def _to_evidence(self, idx: int, score: float, rank: int, query_terms: list[str]) -> Evidence:
        chunk = self.chunks[idx]
        metadata = chunk.metadata
        text_tokens = set(tokenize(chunk.text + " " + " ".join(metadata.values())))
        matched_terms = sorted({term for term in query_terms if term in text_tokens})[:8]
        why = "Matched query concepts: " + ", ".join(matched_terms) if matched_terms else "Retrieved by lexical relevance to the product question."
        return Evidence(
            citation_id=f"[{rank}]",
            chunk_id=chunk.chunk_id,
            source_file=chunk.source_file,
            title=metadata.get("title", ""),
            doc_type=metadata.get("doc_type", ""),
            persona=metadata.get("persona", ""),
            date=metadata.get("date", ""),
            workflow=metadata.get("workflow", ""),
            snippet=chunk.text,
            score=round(float(score), 3),
            matched_terms=matched_terms,
            why_fetched=why,
            source_reliability=metadata.get("source_reliability", "medium"),
        )
