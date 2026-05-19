# Quorum PRD

## 1. Product Summary

Quorum is a product intelligence workbench for B2B SaaS product managers.

It helps PMs turn fragmented product evidence into grounded product decisions: pain themes, prioritized opportunities, user stories, PRD briefs, acceptance criteria, and validation plans.

The core belief:

> PMs do not need faster empty documents. They need trustworthy synthesis from messy evidence.

## 2. Problem Statement

Product managers make decisions from evidence scattered across many places:

- User interviews.
- Support tickets.
- Sales calls.
- Customer success notes.
- Analytics summaries.
- Prior PRDs.
- Sprint retros.
- Meeting notes.
- Roadmap decision logs.

This creates four recurring problems:

1. **Discovery tax:** PMs spend too much time finding relevant evidence.
2. **Synthesis tax:** recurring pain is hard to distinguish from loud anecdotes.
3. **Trust gap:** generated summaries are hard to defend without citations.
4. **Handoff gap:** insights often do not become engineering-ready requirements.

Existing tools solve parts of the workflow, but few connect evidence retrieval, product synthesis, requirement generation, and quality evaluation in one inspectable flow.

## 3. Target User

Primary user:

- B2B SaaS Product Manager.

Secondary users:

- UX Researcher.
- Product Ops Manager.
- Engineering Lead.
- Design Lead.
- Customer Success Lead.

## 4. Primary Job To Be Done

When I am preparing a product decision or PRD from scattered customer and internal evidence, I want Quorum to find the relevant signals, synthesize recurring themes, and generate cited product artifacts, so that I can make and defend a better product decision faster.

## 5. User Persona

Name: Maya

Role: Product Manager at a 300-person B2B SaaS company.

Context:

Maya owns activation and collaboration workflows. Her team has interviews in Docs, support issues in Zendesk, customer success notes in Salesforce, analytics dashboards, and prior PRDs in Confluence. Leadership asks why activation is dropping after workspace setup. Maya needs a confident answer and a PRD direction in two days.

Pain:

- She does not know which evidence is most relevant.
- Sales and support anecdotes conflict.
- Analytics shows drop-off, but not why.
- Engineers ask for specific requirements and acceptance criteria.
- Leadership wants prioritization and business impact.

## 6. Product Goals

P0 goals:

- Reduce time from product question to evidence-backed PRD brief.
- Make source evidence visible and inspectable.
- Generate structured product artifacts from retrieved evidence.
- Provide quality signals so users know when the AI output is weak.

P1 goals:

- Support upload of new documents.
- Add contradiction and gap detection.
- Add feedback loop for improving outputs.
- Support export to Markdown and issue trackers.

## 7. Non-Goals

For MVP, Quorum will not:

- Replace Productboard, Jira, Linear, or Dovetail.
- Integrate with live enterprise SaaS tools.
- Support permissions or enterprise SSO.
- Automatically prioritize the whole roadmap.
- Generate final PRDs without human review.
- Claim statistical truth from a tiny corpus.

## 8. MVP Use Case

Scenario:

A PM asks:

> Why are teams dropping off before inviting collaborators?

Quorum searches a seeded B2B SaaS corpus and returns:

- Evidence snippets with citations.
- Pain themes.
- Affected personas.
- Severity and confidence.
- User stories.
- Acceptance criteria.
- PRD brief.
- Validation plan.
- Quality metrics.

## 9. MVP Requirements

### R1: Corpus Loading

The system must load a seeded corpus of product evidence documents.

Document types:

- Interview.
- Support ticket.
- Sales note.
- Customer success note.
- Analytics summary.
- Prior PRD.
- Decision log.
- Retro.

Each document must include metadata:

- `doc_id`
- `doc_type`
- `title`
- `date`
- `persona`
- `company_segment`
- `workflow`
- `source_reliability`

### R2: Query

The user must be able to ask a natural-language product question.

Example:

> Why are teams dropping off before inviting collaborators?

### R3: Retrieval

The system must retrieve relevant chunks from the corpus.

MVP retrieval:

- Dense retrieval.
- Metadata-aware filtering.
- Top-k results.

Planned upgrade:

- BM25.
- Reciprocal Rank Fusion.
- Reranking.

### R4: Evidence Board

The UI must show retrieved evidence before generated recommendations.

Each evidence card must show:

- Source title.
- Document type.
- Persona.
- Date.
- Snippet.
- Relevance score or rank.
- Citation ID.

### R5: Theme Synthesis

The system must group evidence into product pain themes.

Each theme must include:

- Theme title.
- Description.
- Severity.
- Affected personas.
- Evidence count.
- Source diversity.
- Confidence.
- Citations.

### R6: User Stories

The system must generate user stories from themes.

Each story must include:

- Connextra story.
- Acceptance criteria.
- Rationale.
- Linked theme.
- Citations.

### R7: PRD Brief

The system must generate a PRD brief with:

- Problem statement.
- Goals.
- Non-goals.
- Personas.
- Requirements.
- Success metrics.
- Risks.
- Open questions.

### R8: Validation Plan

The system must generate a validation plan with:

- Research questions.
- Metrics to monitor.
- Experiment or rollout idea.
- Risks to validate.
- Follow-up evidence needed.

### R9: Quality Panel

The system must show quality signals:

- Citation coverage.
- Source diversity.
- Retrieval confidence.
- Unsupported claim warnings.
- Known gaps.

### R10: Export

The system must export the generated brief as Markdown.

## 10. UX Principles

1. Evidence first, output second.
2. Make citations impossible to miss.
3. Show uncertainty plainly.
4. Keep the PM in control.
5. Use workflow views, not a generic chat page.
6. Make generated artifacts editable.
7. Design for scanning and decision-making.

## 11. Core Screens

### Workspace

Purpose: ask the product question and manage the run.

Components:

- Corpus selector.
- Query bar.
- Suggested questions.
- Filters.

### Evidence Board

Purpose: inspect the sources behind the answer.

Components:

- Evidence cards.
- Source type filters.
- Persona filters.
- Citation IDs.

### Insight Board

Purpose: understand synthesized themes.

Components:

- Theme list.
- Severity.
- Confidence.
- Affected personas.
- Source diversity.

### PRD Builder

Purpose: turn themes into artifacts.

Components:

- Problem statement.
- Requirements.
- User stories.
- Acceptance criteria.
- Success metrics.
- Open questions.

### Quality Panel

Purpose: reveal whether the answer can be trusted.

Components:

- Citation coverage.
- Retrieval stats.
- Unsupported claims.
- Missing evidence.
- Evaluation results.

## 12. Technical Architecture

Frontend:

- React or Next.js.
- Dashboard layout.
- Evidence board and PRD builder.

Backend:

- FastAPI.
- Pydantic schemas.
- Local file corpus.
- Chroma vector store.
- OpenAI-compatible LLM provider.

Data:

- Markdown or text files for seeded corpus.
- JSON metadata.
- JSON eval set.

RAG pipeline:

1. Parse documents.
2. Chunk documents.
3. Embed chunks.
4. Store chunks and metadata.
5. Retrieve top-k chunks.
6. Format context.
7. Generate structured JSON.
8. Validate schema.
9. Score quality.
10. Return UI-ready response.

## 13. Evaluation

Evaluation cases:

- 20 labeled PM questions.
- Each question has expected source docs.
- Each question has expected themes or keywords.
- Each question has expected personas.

Metrics:

- Recall@k.
- MRR.
- Citation coverage.
- Source diversity.
- Faithfulness score.
- Story format score.
- Acceptance criteria completeness.

Success threshold for demo:

- Recall@8 above 0.80.
- Citation coverage above 0.90.
- Faithfulness average above 4/5.
- No severe unsupported claims in manual review.

## 14. Risks

Risk: The product looks like a generic chatbot.

Mitigation: Build evidence board and PRD builder as primary UI, not chat.

Risk: Generated output overstates weak evidence.

Mitigation: confidence scoring, source diversity, gap detection.

Risk: Synthetic corpus feels fake.

Mitigation: write realistic documents with contradictions, metrics, direct quotes, and varied source types.

Risk: Too much scope.

Mitigation: MVP supports one corpus and one strong workflow.

## 15. MVP Acceptance Criteria

The MVP is complete when:

- A user can run a seeded product question.
- The app retrieves cited evidence.
- The app shows evidence cards.
- The app synthesizes themes.
- The app generates user stories and a PRD brief.
- The app shows basic quality metrics.
- The app exports Markdown.
- The repo includes a clear architecture and evaluation explanation.

## 16. Roadmap

V0:

- Seeded corpus.
- Baseline RAG.
- Evidence board.
- PRD generation.
- Basic evaluation.

V1:

- Hybrid retrieval.
- Reranking.
- Upload documents.
- Editable generated artifacts.
- Run history.

V2:

- Tool integrations.
- Permissions.
- Team feedback loop.
- Jira/Linear export.
- Contradiction detection.

V3:

- Multi-product knowledge graph.
- Impact modeling.
- Roadmap recommendation.
- Continuous product intelligence.

