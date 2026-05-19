# Quorum UX Redesign From Scratch

## Brutal Product Diagnosis

The current UI proves the backend works, but it does not yet feel like a serious product manager's workspace. It reads like a dashboard pasted on top of a RAG demo.

The right product shape is not:

> Query box -> generated sections -> metrics.

The right product shape is:

> Source library -> research run -> evidence review -> cited synthesis -> decision artifact -> validation.

## Competitive Patterns

### Microsoft 365 Copilot / Copilot Studio

Relevant pattern:

- Knowledge sources are explicit.
- Users can upload/reference files.
- Answers include inline citations.
- Clicking a source opens it in a side pane.
- Copilot Studio lets builders mark sources as official.

Product lesson:

Quorum needs a real source-management layer and source side panel. Trust starts before the query.

### Notion AI Enterprise Search

Relevant pattern:

- Search spans connected tools and respects permissions.
- It presents answers with citations.
- It positions itself as more than file search: it answers questions and generates research-style outputs.

Product lesson:

Quorum should not only list documents. It should explain the corpus shape and show what source types were used in the answer.

### Atlassian Rovo

Relevant pattern:

- Search, chat, and agents are connected.
- Knowledge cards help users understand topics, definitions, and work items.
- Deep Research creates fully cited reports from multiple connected sources.

Product lesson:

Quorum should have a "research run" object, not an ephemeral chat response.

### Productboard / Dovetail

Relevant pattern:

- Productboard connects feedback to roadmap/spec workflows.
- Dovetail organizes research evidence into highlights and themes.

Product lesson:

Quorum's differentiator is connecting both: evidence and PM artifacts in one flow.

## Hypothetical PM Research Synthesis

If we interviewed 15 to 20 B2B SaaS PMs, the likely workflow would look like this:

1. They start with a question from leadership, metrics, sales pressure, or a customer escalation.
2. They search across 4 to 8 places: research docs, tickets, Gong/Salesforce notes, Slack, analytics, prior PRDs, roadmap tools, and customer success notes.
3. They manually copy excerpts into a doc.
4. They cluster themes manually.
5. They ask design/eng/CS whether the synthesis feels right.
6. They write a PRD or decision memo.
7. They defend scope with source snippets.

Pain points:

- Hard to know whether all relevant sources were considered.
- Hard to separate repeated patterns from one loud customer.
- Hard to trust AI output without clickable sources.
- Hard to preserve nuance from interviews.
- Hard to turn themes into testable requirements.

## New Information Architecture

### 1. Sources

Primary jobs:

- See all documents.
- Add a document.
- Filter by source type/persona/workflow.
- See whether the corpus is balanced.

### 2. Research Run

Primary jobs:

- Ask a product question.
- See run progress.
- Understand how long the system took.
- See what source types were searched.

### 3. Answer

Primary jobs:

- Read concise synthesis.
- See themes.
- Click citations.
- Inspect sources in a side panel.

### 4. Decision Artifact

Primary jobs:

- Generate PRD brief.
- Review stories and acceptance criteria.
- Copy/export.

### 5. Trust

Primary jobs:

- See citation coverage.
- See source diversity.
- See retrieval confidence.
- See missing evidence/gaps.
- Run eval.

## Interaction Model

### Document Library

Every document row/card should show:

- Title.
- Type.
- Persona.
- Workflow.
- Date.
- Reliability.

The PM should be able to add a source manually in the MVP. This can later become file upload/connectors.

### Research Run

When the user runs a query, the UI should show steps:

1. Parsing question.
2. Searching sources.
3. Ranking evidence.
4. Synthesizing themes.
5. Building PRD.

This creates trust because the AI is not a black box.

### Answer With Citations

Citations should be clickable. Clicking a citation should:

- Highlight the source.
- Open source details.
- Show why it was fetched.
- Show matched terms.
- Show the snippet.

### Trust Calibration

Quorum should say "Medium trust" or "Needs review" when evidence is thin. It should not overstate confidence.

Trust should be based on:

- Citation coverage.
- Source diversity.
- Retrieval confidence.
- Whether analytics and qualitative sources are both present.

## Design Direction

The UI should feel like a serious PM operations tool:

- Dense but calm.
- Left navigation for product workspace sections.
- Main canvas for the active research run.
- Right source drawer for citations.
- Tables/cards for documents.
- Clear empty/loading states.
- Minimal decoration.

This should feel closer to Microsoft/Atlassian enterprise surfaces than a marketing page.

## Next Implementation Step

Replace the current UI with:

- Left rail: Sources, Research Run, Answer, PRD, Trust.
- Sources section: document library + add document form.
- Run section: query composer + stage progress.
- Answer section: summary, themes, clickable citations.
- Right rail: selected source detail.
- Trust section: quality metrics and eval.

