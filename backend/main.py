from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from backend.quorum.corpus import chunk_documents, load_documents
from backend.quorum.evaluation import run_retrieval_eval
from backend.quorum.models import AddDocumentRequest, QueryDiagnostics, QueryRequest, QueryResponse
from backend.quorum.retrieval import LexicalRetriever
from backend.quorum.synthesis import synthesize


ROOT = Path(__file__).resolve().parents[1]
CORPUS_DIR = ROOT / "data" / "quorum_demo_corpus"
FRONTEND_DIR = ROOT / "frontend"


app = FastAPI(title="Quorum API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@lru_cache
def get_index() -> LexicalRetriever:
    documents = load_documents(CORPUS_DIR)
    chunks = chunk_documents(documents)
    return LexicalRetriever(chunks)


@app.get("/api/health")
def health() -> dict:
    index = get_index()
    return {"status": "ok", "chunks": len(index.chunks)}


@app.get("/api/documents")
def documents() -> dict:
    docs = load_documents(CORPUS_DIR)
    return {
        "count": len(docs),
        "documents": [
            {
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
                "body": doc.body,
            }
            for doc in docs
        ],
    }


@app.post("/api/documents/add")
def add_document(request: AddDocumentRequest) -> dict:
    uploads_dir = CORPUS_DIR / "user_uploads"
    uploads_dir.mkdir(parents=True, exist_ok=True)
    existing_count = len(list(uploads_dir.glob("USR-*.txt"))) + 1
    doc_id = f"USR-{existing_count:03d}"
    filename = f"{doc_id}.txt"
    path = uploads_dir / filename
    content = "\n".join(
        [
            f"DOC_ID: {doc_id}",
            f"DOC_TYPE: {request.doc_type}",
            f"TITLE: {request.title}",
            f"DATE: {request.date}",
            f"PERSONA: {request.persona}",
            f"COMPANY_SEGMENT: {request.company_segment}",
            f"PLAN_TYPE: {request.plan_type}",
            f"WORKFLOW: {request.workflow}",
            f"SOURCE_RELIABILITY: {request.source_reliability}",
            "---",
            request.body.strip(),
        ]
    )
    path.write_text(content, encoding="utf-8")
    get_index.cache_clear()
    return {"doc_id": doc_id, "source_file": filename, "status": "added"}


@app.post("/api/query", response_model=QueryResponse)
def query(request: QueryRequest) -> QueryResponse:
    index = get_index()
    doc_type_filter = set(request.doc_types or [])
    if request.doc_type:
        doc_type_filter.add(request.doc_type)
    searchable_chunks = [
        chunk for chunk in index.chunks
        if not doc_type_filter or chunk.metadata.get("doc_type") in doc_type_filter
    ]
    searchable_documents = {chunk.doc_id for chunk in searchable_chunks}
    evidence = index.search(
        request.query,
        top_k=request.top_k,
        workflow=request.workflow,
        doc_type=request.doc_type,
        doc_types=request.doc_types,
    )
    themes, stories, prd, validation, quality = synthesize(request.query, evidence)
    return QueryResponse(
        query=request.query,
        evidence=evidence,
        themes=themes,
        user_stories=stories,
        prd_brief=prd,
        validation_plan=validation,
        quality=quality,
        diagnostics=QueryDiagnostics(
            searched_documents=len(searchable_documents),
            searched_chunks=len(searchable_chunks),
            active_doc_types=sorted(doc_type_filter) if doc_type_filter else sorted({chunk.metadata.get("doc_type", "") for chunk in index.chunks}),
            retrieval_method="Lexical BM25-style retrieval over local text chunks",
        ),
    )


@app.get("/api/evaluate")
def evaluate(top_k: int = 8) -> dict:
    return run_retrieval_eval(
        corpus_dir=CORPUS_DIR,
        eval_path=ROOT / "eval" / "quorum_eval_set.json",
        top_k=top_k,
    )


if FRONTEND_DIR.exists():
    app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
