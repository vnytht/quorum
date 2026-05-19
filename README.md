# Quorum

Quorum is a product research search assistant for product managers.

It searches a local synthetic product corpus, synthesizes a cited answer, and lets PMs inspect the exact source text behind each claim.

This is a demo project: the retrieval, source filters, citations, source inspector, and evaluation endpoints are real local code; the seeded RelayOps documents are synthetic.

## Current Build

- `product_work/`: product discovery, PRD, build plan, research notes.
- `data/quorum_demo_corpus/`: seeded 150-document RelayOps B2B SaaS evidence corpus.
- `eval/quorum_eval_set.json`: labeled retrieval evaluation questions.
- `backend/`: FastAPI backend and local RAG pipeline.
- `frontend/`: static prototype UI.
- `api/index.py`: Vercel Python entrypoint.
- `vercel.json`: Vercel routing for frontend assets and API endpoints.

## Demo Questions

- Why are teams dropping off before inviting collaborators?
- Why are data imports failing?
- Why are dashboards hard to share?
- Why do admins need audit logs?
- Why are users confused by AI summaries?

## Run Locally

```bash
python3 -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000`.

## Deploy To Vercel

This repo is Vercel-ready. Import the GitHub repo into Vercel and deploy with the default settings.

The app uses:

- Static frontend files from `frontend/`
- Python FastAPI serverless entrypoint at `api/index.py`
- Local synthetic corpus committed under `data/quorum_demo_corpus/`

## Why This Exists

PMs do not just need faster PRD writing. They need trustworthy synthesis from fragmented product evidence.
