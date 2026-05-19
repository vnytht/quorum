# What We Do Next

## Current State

The old project is a solid class prototype:

- B2B SaaS domain inspired by Databricks.
- Synthetic but realistic product evidence.
- Multiple artifact types: interviews, tickets, PRDs, retros, meeting notes.
- RAG pipeline: parse -> chunk -> embed -> retrieve -> generate.
- Evaluation: Recall@k, MRR, faithfulness, relevance, INVEST/story quality.

This is useful. We should keep the B2B SaaS inspiration because it is broad enough for PM work and concrete enough to feel real.

The main issue is product maturity. The old system proves "RAG can generate user stories." The new system must prove "a PM can make a better product decision faster, with evidence."

## Inspiration From Existing Tools

Productboard:

- Good at centralizing product feedback and connecting it to roadmap/spec workflows.
- Inspiration: feedback should flow into features, specs, and prioritization.
- Gap for us: make the evidence chain more inspectable and evaluation-driven.

Dovetail:

- Good at qualitative research, highlights, themes, and shareable insights.
- Inspiration: source snippets and thematic clustering matter.
- Gap for us: generate engineering-ready outputs and product decisions, not only research summaries.

Glean:

- Good at enterprise search across scattered workplace apps with trusted company context.
- Inspiration: permissions, source grounding, and search quality are core enterprise trust features.
- Gap for us: Glean answers broad company questions; Quorum completes PM-specific workflows.

Airtable Product Ops:

- Good articulation of the product ops lifecycle: collect feedback, centralize it, analyze it, prioritize roadmap, track delivery, measure impact.
- Inspiration: Quorum should map to a real PM operating loop, not a single chat box.

AI PRD generators:

- Good at fast output.
- Gap for us: many begin from a user prompt, not a governed evidence base.

## The Product We Build

Quorum is a product intelligence workbench for PMs.

It helps PMs move from scattered evidence to:

- Pain themes.
- Prioritized opportunities.
- User stories.
- Acceptance criteria.
- PRD briefs.
- Validation plans.
- Evidence-backed roadmap arguments.

## Product Process We Follow

### Step 1: Problem Discovery

Define the PM's core workflow:

1. Collect product evidence.
2. Find relevant signals.
3. Synthesize themes.
4. Prioritize opportunities.
5. Write requirements.
6. Align stakeholders.
7. Validate after launch.

Output: problem brief, personas, JTBD, assumptions.

### Step 2: Competitive Research

Study Productboard, Dovetail, Glean, Airtable, Notion/Confluence AI, and PRD generators.

Output: competitor matrix and differentiation.

### Step 3: Corpus Strategy

Keep the old Databricks-inspired B2B SaaS corpus as a reference.

Create a new general corpus around a fictional B2B SaaS collaboration/productivity product. It should include:

- Interviews.
- Support tickets.
- Sales calls.
- Customer success notes.
- Analytics summaries.
- Prior PRDs.
- Decision logs.
- Retros.

Output: 30 to 50 docs with consistent metadata and 20 labeled eval questions.

### Step 4: RAG Backend

Build the backend like a real system:

1. Ingestion and parsing.
2. Metadata extraction.
3. Chunking.
4. Dense embeddings.
5. BM25 lexical index.
6. Hybrid retrieval with Reciprocal Rank Fusion.
7. Reranking.
8. Structured generation.
9. Citation verification.
10. Evaluation.

Output: FastAPI service with clean endpoints.

### Step 5: Product UX

Build a workflow UI, not a chat clone:

- Query and filters.
- Evidence board.
- Theme clusters.
- Source viewer.
- PRD builder.
- Evaluation panel.
- Export.

Output: React app that feels like a PM cockpit.

### Step 6: Evaluation And Iteration

Evaluate quality:

- Retrieval Recall@k.
- MRR.
- Citation coverage.
- Unsupported claim rate.
- Faithfulness judge.
- Story quality.
- Time-to-PRD.

Output: evaluation dashboard and failure analysis.

### Step 7: Interview Packaging

Prepare:

- 3-minute product demo.
- 1-page product narrative.
- Architecture diagram.
- Evaluation results.
- "What I would build next" roadmap.

## RAG System Build Order

Build in this order:

1. Seed corpus.
2. Parser and metadata model.
3. Chunking.
4. Retrieval baseline.
5. Query endpoint.
6. Synthesis schemas.
7. UI evidence board.
8. PRD output.
9. Hybrid retrieval.
10. Evaluation harness.
11. Citation validation.
12. Polish and demo script.

This order is intentional: without a good corpus and evidence UX, the AI layer will look like a prompt wrapper.

## MVP Query Examples

- Why are teams dropping off before inviting collaborators?
- What are the biggest onboarding blockers for admins?
- Which customer segments are most affected by permission confusion?
- What should we prioritize to improve activation?
- What user stories can we write for the top onboarding pain points?
- What evidence supports building a permissions preview?
- What are the risks or contradictions in the evidence?

## What We Should Not Do Yet

- Do not overbuild integrations before the core workflow works.
- Do not make it a generic chatbot.
- Do not focus only on PRD generation.
- Do not make it specific to one company.
- Do not skip evaluation.
- Do not hide citations in tiny footnotes.

## Near-Term Decision

The next practical step is to scaffold the new app and seed corpus:

- `backend/` FastAPI service.
- `frontend/` React app.
- `data/quorum_demo_corpus/` general B2B SaaS evidence.
- `eval/` labeled questions.
- `docs/` product narrative, architecture, and demo notes.

