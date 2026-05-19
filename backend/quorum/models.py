from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class Document(BaseModel):
    doc_id: str
    doc_type: str
    title: str
    date: str
    persona: str
    company_segment: str
    plan_type: str
    workflow: str
    source_reliability: str
    source_file: str
    body: str


class Chunk(BaseModel):
    chunk_id: str
    doc_id: str
    source_file: str
    text: str
    metadata: dict[str, str]


class Evidence(BaseModel):
    citation_id: str
    chunk_id: str
    source_file: str
    title: str
    doc_type: str
    persona: str
    date: str
    workflow: str
    snippet: str
    score: float
    matched_terms: list[str] = []
    why_fetched: str = ""
    source_reliability: str = "medium"


class Theme(BaseModel):
    name: str
    description: str
    severity: Literal["high", "medium", "low"]
    affected_personas: list[str]
    evidence_count: int
    source_diversity: int
    confidence: float = Field(ge=0, le=1)
    citations: list[str]


class UserStory(BaseModel):
    story: str
    acceptance_criteria: list[str]
    rationale: str
    linked_theme: str
    citations: list[str]


class PRDBrief(BaseModel):
    problem: str
    goals: list[str]
    non_goals: list[str]
    personas: list[str]
    requirements: list[str]
    success_metrics: list[str]
    risks: list[str]
    open_questions: list[str]


class ValidationPlan(BaseModel):
    research_questions: list[str]
    metrics_to_monitor: list[str]
    experiment_ideas: list[str]
    risks_to_validate: list[str]
    follow_up_evidence_needed: list[str]


class QualitySignals(BaseModel):
    citation_coverage: float
    source_diversity: int
    retrieval_confidence: float
    unsupported_claim_warnings: list[str]
    known_gaps: list[str]


class QueryDiagnostics(BaseModel):
    searched_documents: int
    searched_chunks: int
    active_doc_types: list[str]
    retrieval_method: str


class QueryRequest(BaseModel):
    query: str
    top_k: int = Field(default=8, ge=1, le=20)
    workflow: str | None = None
    doc_type: str | None = None
    doc_types: list[str] | None = None


class QueryResponse(BaseModel):
    query: str
    evidence: list[Evidence]
    themes: list[Theme]
    user_stories: list[UserStory]
    prd_brief: PRDBrief
    validation_plan: ValidationPlan
    quality: QualitySignals
    diagnostics: QueryDiagnostics


class AddDocumentRequest(BaseModel):
    title: str
    doc_type: str
    persona: str
    workflow: str
    body: str
    date: str = "2026-02-15"
    company_segment: str = "Unknown"
    plan_type: str = "Unknown"
    source_reliability: str = "medium"
