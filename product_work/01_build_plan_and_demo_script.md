# Build Plan And Demo Script

## Product Name

Quorum

Tagline: Evidence-backed product decisions from scattered customer knowledge.

## What We Are Building First

A full-stack demo that lets a PM ask a product question over a seeded corpus, inspect the evidence, generate product insights, and produce a PRD brief with cited user stories.

The point is not to replace PM judgment. The point is to compress the research synthesis loop while making the evidence trail more visible.

## MVP User Flow

1. User opens the workspace.
2. User selects a corpus, for example "Collaboration Product Feedback."
3. User asks: "Why are teams dropping off before they invite collaborators?"
4. System retrieves relevant evidence.
5. System shows an evidence map grouped by source type and role.
6. System clusters evidence into pain themes.
7. User opens a theme and sees source snippets.
8. System generates user stories, acceptance criteria, and a PRD brief.
9. User exports Markdown.
10. Evaluation panel shows citation coverage, confidence, and known gaps.

## Demo Data Design

Create 30 to 40 short but realistic documents:

- 8 user interview notes.
- 6 support tickets.
- 5 sales call notes.
- 5 customer success notes.
- 4 sprint retros or product review notes.
- 4 prior PRDs or decision logs.
- 3 analytics summaries.

Metadata per document:

- `doc_id`
- `doc_type`
- `title`
- `role`
- `company_segment`
- `plan_type`
- `date`
- `workflow`
- `source_reliability`

Key workflows:

- New user onboarding.
- Team invitation.
- Permission setup.
- Notification configuration.
- Project handoff.
- Reporting and stakeholder updates.

## Backend Scope

Use FastAPI with these modules:

- `documents`: upload, parse, list, inspect.
- `indexing`: chunk, embed, lexical index, vector index.
- `retrieval`: hybrid search, filters, reranking.
- `synthesis`: pain themes, stories, PRD brief, validation plan.
- `evaluation`: labeled query tests, citation coverage, faithfulness.

## API Sketch

`POST /api/corpora`

Create a corpus.

`POST /api/documents`

Add documents to a corpus.

`POST /api/index`

Chunk and index corpus documents.

`POST /api/query`

Request:

```json
{
  "corpus_id": "collaboration_product_feedback",
  "query": "Why are teams dropping off before they invite collaborators?",
  "filters": {
    "workflow": ["team_invitation", "permission_setup"]
  },
  "top_k": 8
}
```

Response:

```json
{
  "answer_id": "run_001",
  "themes": [],
  "evidence": [],
  "stories": [],
  "prd_brief": {},
  "quality": {}
}
```

`GET /api/runs/{run_id}`

Load a prior synthesis run.

`POST /api/evaluate`

Run labeled eval cases.

## Synthesis Output Schema

```json
{
  "themes": [
    {
      "name": "Admins do not understand invitation permissions",
      "severity": "high",
      "affected_roles": ["Workspace Admin", "Team Lead"],
      "evidence_count": 6,
      "source_diversity": 3,
      "business_impact": "Lower activation because teams delay inviting collaborators until after setup is complete",
      "citations": ["INT-003#2", "TKT-011#1"]
    }
  ],
  "user_stories": [
    {
      "story": "As a Workspace Admin, I want a preview of collaborator permissions before sending invites, so that I can confidently add my team without exposing the wrong project data.",
      "acceptance_criteria": [
        "Shows the exact projects and actions each invited role can access.",
        "Warns when an invite would expose restricted project data.",
        "Lets the admin send a test invite preview before inviting the full team."
      ],
      "citations": ["INT-003#2", "TKT-011#1"]
    }
  ],
  "prd_brief": {
    "problem": "",
    "goals": [],
    "non_goals": [],
    "personas": [],
    "requirements": [],
    "metrics": [],
    "risks": []
  }
}
```

## Retrieval Design

Baseline:

- Dense retrieval using embeddings.
- Metadata filters.
- Top-k snippets with citations.

Upgrade:

- BM25 lexical retrieval.
- Reciprocal Rank Fusion between dense and lexical results.
- Rerank top 30 into top 8.
- Query decomposition for multi-part questions.

Why this matters:

- Dense retrieval handles paraphrase.
- BM25 catches exact product terms, acronyms, ticket IDs, and workflow names.
- Reranking improves citation quality.

## Trust And Quality Features

Must-have:

- Source citations for every theme and user story.
- Direct quote snippets.
- Confidence score based on source diversity, retrieval score, and citation coverage.
- "Unsupported claim" detector for generated outputs.
- Gaps section: missing evidence, low-confidence assumptions, recommended follow-up questions.

Nice-to-have:

- Contradiction detection.
- Stakeholder map.
- Opportunity impact estimate.
- Jira/Linear export.

## Frontend Shape

Use a compact product cockpit layout:

- Left sidebar: corpus, filters, saved runs.
- Top query bar: ask product question.
- Main center: themes and generated PRD.
- Right rail: evidence snippets and citations.
- Bottom or separate tab: evaluation.

Avoid a generic chat-first interface. Chat can exist, but the hero is inspectable synthesis.

## Backlog

P0:

- Seed realistic PM demo corpus.
- FastAPI query endpoint.
- Local Chroma vector store.
- Basic BM25 search.
- Hybrid retrieval with RRF.
- Structured synthesis prompt.
- React dashboard with evidence, themes, PRD brief.
- Markdown export.

P1:

- Eval harness with labeled questions.
- Citation coverage metric.
- Reranking.
- Run history.
- Upload documents.

P2:

- Contradiction detection.
- Feedback loop on generated stories.
- Jira/Linear export.
- Multi-corpus comparison.

## Interview Demo Script

1. Start with the problem.

"The class project was a RAG system for user stories. I reframed it because the real PM bottleneck is not writing the story, it is finding and trusting the evidence behind the decision."

2. Show the corpus.

"I created a realistic product corpus with interviews, support tickets, sales notes, customer success notes, analytics summaries, and prior PRDs, because that is the evidence mess PMs actually operate inside."

3. Ask the question.

"Why are teams dropping off before they invite collaborators?"

4. Show evidence first.

"Before showing generated output, I show retrieved evidence, source diversity, and direct quotes. This is the trust layer."

5. Show themes.

"The system clusters recurring pain into themes, ranks severity, and maps affected roles."

6. Show PRD output.

"Only after the evidence map does it generate user stories, acceptance criteria, and a PRD brief."

7. Show evaluation.

"I evaluate the system like a product engineer: retrieval recall, citation coverage, faithfulness, story quality, latency, and cost."

8. Close with what you would do next.

"The next step would be integrating with real systems of record: tickets, call transcripts, CRM notes, analytics, research repositories, roadmap tools, and prior PRDs. The value is AI grounded in product evidence, with measurable impact on activation, retention, support load, and roadmap quality."

## Technical Talking Points

- RAG is not magic. The product quality depends on document modeling, metadata, retrieval, reranking, prompts, and evaluation.
- Dense-only retrieval is insufficient for enterprise/product corpora because acronyms and exact workflow terms matter.
- Citations are not a UI decoration. They are the trust mechanism.
- Structured generation with schemas is safer than free-form prose.
- Evaluation should be part of the product, not only a notebook.
- Product AI wins when the system understands the user's workflow, preserves evidence, and connects requirements to measurable business and customer outcomes.
