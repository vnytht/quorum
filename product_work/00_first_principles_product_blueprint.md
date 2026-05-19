# Product Blueprint: Evidence-Grounded PM Copilot

## Interview Context

Target company: Tekion

Role signal: Builder Intern, meaning the project must show end-to-end product judgment: problem definition, research, design, backend, frontend, AI systems, measurement, and iteration.

Interview date: Thursday, May 21, 2026.

Positioning: This should not be presented as "a RAG app." It should be presented as a serious product management system that helps teams turn fragmented customer and product evidence into decisions, requirements, validation plans, and measurable outcomes.

## 1. First-Principles Problem

Product managers do not struggle because they cannot write PRDs. They struggle because the input to a good PRD is scattered, stale, contradictory, and hard to trust.

The real job is:

1. Find the relevant evidence across interviews, tickets, call notes, product docs, prior PRDs, analytics notes, Slack-style decisions, and support escalations.
2. Understand who is affected and how often.
3. Separate repeated pain from loud anecdotes.
4. Identify business impact.
5. Turn the finding into an engineering-ready artifact.
6. Preserve traceability so stakeholders trust the recommendation.

So the product should not be only an AI PRD writer. The wedge should be:

> An evidence workspace that turns scattered product knowledge into cited pain points, prioritized opportunities, user stories, PRD sections, and validation plans.

## 2. Why This Matters

Research and market signals show the problem is real:

- Knowledge workers spend significant time searching for information across systems. McKinsey has estimated meaningful productivity upside from reducing enterprise search friction.
- PM tools such as Productboard now emphasize AI feedback synthesis, feature specs, and product-context-grounded analysis.
- Many AI PRD generators exist, but most start from a prompt or app idea rather than a living evidence base.
- The strongest opportunity is not another blank-page PRD generator. It is a product intelligence layer that starts from messy real evidence and helps PMs make better decisions.

## 3. Core Insight

The best version of this product is not a chatbot. A chatbot hides too much work.

The stronger product is a "source-to-decision" workflow:

Question -> evidence map -> pain clusters -> business impact -> PRD/user stories -> validation plan -> export.

The UI should make the reasoning inspectable. The backend should make the evidence auditable.

## 4. User Segments

Primary:

- Product Manager: needs to synthesize evidence into a PRD or prioritization memo.
- UX Researcher: needs to convert interviews into themes and opportunity areas.
- Product Ops / Program Manager: needs to connect recurring issues across teams and artifacts.

Secondary users:

- Customer Success Lead: wants recurring customer issues converted into product opportunities.
- Sales Engineer / Solutions Consultant: wants field feedback represented accurately in roadmap discussions.
- Engineering Lead: wants requirements with enough source context to challenge scope and design tradeoffs.
- Design Lead: wants pain points, personas, and workflows before moving into solutioning.

## 5. Jobs To Be Done

When I am preparing a PRD from scattered product evidence, I want to see the strongest cited signals and contradictions, so I can make a confident recommendation without manually reading every document.

When I am asked "why are we building this," I want a traceable chain from customer evidence to story and acceptance criteria, so I can defend scope in design review and sprint planning.

When stakeholders disagree about priority, I want the system to show frequency, severity, affected roles, source diversity, and business impact, so the conversation moves from opinion to evidence.

## 6. Competitor Map

Direct and adjacent competitors:

- Productboard: strong product feedback repository, AI summaries, feature specs, product context. Weakness for our wedge: more of a PM system of record than an inspectable RAG lab for evidence-to-requirements.
- Dovetail: excellent research repository and qualitative tagging. Weakness: less engineering-ready PRD/story generation from mixed artifacts.
- Notion AI / Confluence AI / Google Workspace AI: convenient summarization inside document systems. Weakness: generic, not product-method specific, weak prioritization and eval story.
- PRD generators such as PRD Stacks, Keeborg, IdeaForge, GetStory, PRD Forge: fast document generation. Weakness: often start from user prompts, not from a governed evidence corpus.
- Enterprise search / Glean-style systems: strong retrieval across company knowledge. Weakness: answer questions, but do not complete PM workflows.

Opportunity:

Build a focused demo that combines the best parts:

- Evidence retrieval
- Source citations
- Theme clustering
- Product-method outputs
- ROI and priority scoring
- Evaluation harness

## 7. Differentiation

The interview-worthy differentiator:

> Every generated requirement has a visible evidence trail, confidence score, contradiction check, and validation plan.

This shows product maturity. It avoids the common "AI wrote a doc" trap.

## 8. Product Principles

1. Ground every claim in sources.
2. Show the reasoning chain, not just the answer.
3. Optimize for product decisions, not prose generation.
4. Make uncertainty visible.
5. Prefer structured outputs that can feed engineering workflows.
6. Measure retrieval and generation quality.
7. Design for product workflows and measurable impact, not generic chat.

## 9. MVP Scope

MVP name: Quorum

Core flow:

1. Upload or load a document corpus.
2. Ask a product question.
3. Retrieve and rerank evidence.
4. Cluster evidence into pain themes.
5. Generate cited pain points.
6. Generate user stories and acceptance criteria.
7. Generate a PRD brief.
8. Show source coverage and confidence.
9. Export to Markdown or JSON.

MVP screens:

- Evidence Workspace: query, filters, retrieved sources, source snippets.
- Insight Board: pain themes, severity, source diversity, affected personas.
- PRD Builder: problem statement, goals, non-goals, user stories, acceptance criteria, metrics.
- Evaluation Dashboard: recall, citation coverage, faithfulness judge, story quality.

## 10. Technical Architecture

Recommended stack for speed and interview quality:

- Frontend: Next.js or React with a clean dashboard-style UI.
- Backend: FastAPI.
- Retrieval: hybrid search using BM25 plus dense embeddings.
- Vector store: Chroma locally for demo speed, with an abstraction so it can later move to pgvector or Pinecone.
- Reranking: cross-encoder reranker or LLM reranking for top 30 to top 8.
- Generation: structured JSON outputs with schema validation.
- Evaluation: retrieval recall, citation coverage, faithfulness, story quality, latency, and cost.
- Storage: local SQLite/Postgres for documents, runs, generated artifacts, and feedback.

Pipeline:

Document ingestion -> parsing -> metadata extraction -> chunking -> embeddings -> lexical index -> retrieval -> RRF fusion -> reranking -> synthesis -> validation -> artifact generation.

## 11. What To Reuse From The Class Project

Keep:

- The RAG flow: ingest, chunk, embed, retrieve, generate.
- Evaluation mindset: Recall@k, MRR, faithfulness, INVEST/story quality.
- Structured JSON generation.
- Citation discipline.

Replace or improve:

- Move from CLI-only to a polished workflow UI.
- Move from dense-only retrieval to hybrid retrieval and reranking.
- Move from one answer to a multi-stage product workflow.
- Move from synthetic Databricks-only corpus to a realistic, general SaaS/product corpus: interviews, support tickets, sales calls, roadmap notes, analytics summaries, prior PRDs, and churn notes.
- Add contradiction detection and confidence.
- Add PRD and validation-plan outputs, not only user stories.

## 12. General Demo Angle

Demo scenario:

> A product manager at a B2B SaaS company is investigating why teams are abandoning a collaboration feature after onboarding.

Demo corpus:

- User interview notes from admins, team leads, and individual contributors.
- Support tickets about onboarding confusion, permissions, notifications, and workflow setup.
- Sales call notes where prospects mention evaluation blockers.
- Customer success notes from accounts at risk of churn.
- Prior PRDs and decision logs.
- Analytics summaries showing activation drop-off and feature retention.

Output:

- Top pain themes.
- Evidence table with citations.
- User stories for admins, team leads, end users, and customer success.
- PRD brief.
- Impact hypothesis: improve activation rate, reduce support tickets, increase feature adoption, reduce churn risk, and shorten time-to-value.

This is general enough to feel like a real PM product, but concrete enough to demo with believable evidence and measurable outcomes.

## 13. Validation Plan

Fast validation before the interview:

1. Heuristic review: compare output against source docs manually.
2. Retrieval eval: create 20 labeled questions with expected source docs.
3. Generation eval: LLM judge for faithfulness, relevance, and story quality.
4. UX validation: run 3 realistic PM tasks and time the workflow.
5. Failure analysis: collect examples where retrieval misses, citations are weak, or the generated story overreaches.

Success metrics:

- 85%+ expected-source recall at top 8.
- 90%+ generated claims have citations.
- 4/5+ faithfulness judge average.
- User can create a PRD brief in under 5 minutes from a seeded corpus.
- Manual review finds no severe hallucinated requirements.

## 14. Four-Day Execution Plan

Day 1: Discovery and product framing

- Finish market scan.
- Define persona, JTBD, MVP scope.
- Create a realistic PM demo corpus.
- Produce wireframes and architecture.

Day 2: Backend

- Build FastAPI ingestion and query endpoints.
- Add document metadata extraction.
- Add hybrid retrieval and reranking.
- Add structured synthesis schemas.

Day 3: Frontend

- Build dashboard UI.
- Add evidence viewer, insight board, PRD builder, export.
- Add sample queries and demo data.

Day 4: Evaluation and interview polish

- Build eval dashboard.
- Run test questions.
- Prepare failure analysis.
- Prepare 3-minute demo story and 1-page product narrative.

## 15. Interview Narrative

Suggested framing:

"I started with a class RAG prototype, but I did not want to present it as just a chatbot. I reframed the problem from first principles: PMs do not need faster prose, they need trustworthy synthesis from fragmented evidence. So I rebuilt the concept as a source-to-decision workflow. The product retrieves evidence, clusters pain points, shows citations and confidence, generates PRD-ready outputs, and evaluates itself for recall and faithfulness. The goal is a real PM workbench, not a prompt wrapper."

## 16. Open Questions

- Should the first real customer be PMs, UX researchers, or product ops?
- Should the product start as a standalone tool or as a layer inside Jira/Linear/Confluence/Productboard?
- What is the minimum trust signal users need before accepting generated stories?
- How should the system treat contradictory evidence?
- Which output is most valuable first: opportunity memo, user stories, PRD, or roadmap recommendation?
