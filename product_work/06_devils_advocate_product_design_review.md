# Devil's Advocate Product And Design Review

## Executive Take

Quorum is solving a real problem, but the first version risks looking like a prettier RAG demo unless it makes the user's workflow, evidence trust, and decision checkpoints extremely explicit.

The product should not say: "Ask your docs and get a PRD."

The product should say:

> "Show me the evidence behind this product question, explain why it matters, reveal what is uncertain, and help me turn it into a decision I can defend."

## First-Principles Product Critique

### What Is Strong

1. The problem is real.

PMs do operate across fragmented evidence: research, support, sales, analytics, roadmap docs, launch notes, and customer success context.

2. The workflow has a clear before and after.

Before: manual search, weak synthesis, ungrounded PRDs.

After: evidence map, themes, stories, PRD brief, validation plan, and quality signals.

3. The class project gives technical credibility.

It already had a RAG pipeline and evaluation metrics. That means the new version can show iteration, not just invention.

### What Is Weak

1. The product could still feel like "chat over docs."

If the primary interaction is a query box and a generated answer, it will feel generic. The UI must foreground workflow stages, not chat.

2. The trust model is underdeveloped.

Users need to know:

- Why was this document fetched?
- What terms matched?
- What evidence type is this?
- Is this source reliable?
- Is the answer over-indexing on one persona?
- What evidence is missing?
- Which claims are generated versus directly sourced?

3. The "PM decision" is not explicit enough yet.

A PM does not only need a summary. They need to decide:

- What problem are we solving?
- Who is affected?
- How severe is it?
- What should be built first?
- What are the risks?
- How will we validate it?

4. The corpus is still too small.

A small corpus is fine for the first local build, but a serious demo needs 30 to 50 documents with tension and contradictions.

5. The AI should ask for confirmation at key points.

Good human-AI products let the user steer. Quorum should let the PM accept, reject, merge, or edit themes before generating the PRD.

## Inspiration From Mature Products

### Asana

Asana frames AI around workflows and goals, not isolated prompts. Quorum should follow this principle: AI should sit inside the PM workflow, with stages and handoffs.

Reference: https://asana.com/product/ai/ai-studio

### Microsoft Human-AI Interaction Guidelines

Microsoft's human-AI guidance emphasizes making system behavior understandable, supporting correction, showing uncertainty, and helping users calibrate trust.

Reference: https://www.microsoft.com/en-us/research/articles/how-to-build-effective-human-ai-interaction-considerations-for-machine-learning-and-software-engineering

### Anthropic Citations

Anthropic's citation work reinforces the idea that source-grounded answers need first-class citation UX, not hidden footnotes.

Reference: https://claude.com/blog/introducing-citations-api

### Dovetail And Productboard

Dovetail is strong on qualitative evidence and themes. Productboard is strong on feedback-to-roadmap workflow. Quorum should combine these patterns but make evaluation and trust more visible.

## Ideal User Flow

### 1. Land In A Workspace

The user sees:

- Corpus name.
- Documents loaded.
- Source type distribution.
- Last eval score.
- Suggested product questions.

The first screen should answer: "What evidence do I have, and what can I ask?"

### 2. Ask A Product Question

The user asks a question, but the product should frame it as a research run.

Example:

> Why are teams dropping off before inviting collaborators?

The app should show:

- Query.
- Filters.
- Retrieval depth.
- Run timestamp.

### 3. Review Evidence

Before any PRD output, show evidence.

Each source card should answer:

- What is this source?
- Why was it fetched?
- What terms or concepts matched?
- What persona does it represent?
- How reliable is it?
- What quote matters?

### 4. Review Themes

Themes should be editable and inspectable.

Each theme should show:

- Claim.
- Evidence count.
- Source diversity.
- Affected personas.
- Confidence.
- Citations.
- Risk of overclaiming.

### 5. Decide What To Generate

The user should choose:

- Generate PRD.
- Generate stories.
- Generate validation plan.
- Generate stakeholder summary.
- Generate research follow-up plan.

### 6. Inspect Quality

Quality should not be hidden.

The product should show:

- Recall score from eval set.
- Citation coverage.
- Source diversity.
- Missing source types.
- Unsupported claims.
- Contradictions.

### 7. Export Or Iterate

The user should be able to:

- Edit generated output.
- Copy Markdown.
- Save the run.
- Mark evidence as useful or not useful.
- Rerun with filters.

## Interaction Design Recommendations

### Use A Three-Layer Layout

Left: workspace and documents.

Center: current run, themes, PRD.

Right: evidence inspector and trust panel.

This mirrors how PMs work: context, synthesis, proof.

### Make AI Behavior Visible

Add labels like:

- "Fetched because: permission, invite, collaborator"
- "Source type: support ticket"
- "Reliability: high"
- "Used in themes: permissions preview"

### Use Trust Calibration, Not Blind Confidence

Confidence should not imply truth. It should be explained as a function of:

- Retrieval score.
- Number of sources.
- Source diversity.
- Citation coverage.
- Whether analytics are present.

### Add Empty And Failure States

If evidence is weak, Quorum should say:

- "This answer is under-supported."
- "No analytics source was retrieved."
- "Evidence is concentrated in support tickets."
- "Ask a narrower question or add more research docs."

### Add Human Control

Future interaction improvements:

- User can pin a source.
- User can exclude a source.
- User can merge themes.
- User can mark a theme as unsupported.
- User can ask for "show me counter-evidence."

## Research And Testing Plan

### Concept Test

Test with 3 to 5 PMs:

- Show the problem and mock workflow.
- Ask whether it maps to their real synthesis process.
- Identify which output is most valuable: themes, stories, PRD, validation plan, or stakeholder summary.

### Usability Test

Task:

"Use Quorum to understand why team activation is dropping and produce a PRD direction."

Measure:

- Time to first useful insight.
- Whether user checks citations.
- Whether user trusts the output.
- Whether user understands confidence and gaps.

### Retrieval Quality Test

Use labeled eval questions:

- Recall@k.
- MRR.
- Source diversity.
- Missed-source analysis.

### Trust Calibration Test

Give users outputs with:

- Strong evidence.
- Weak evidence.
- Conflicting evidence.

Observe whether users can correctly tell which answer is more trustworthy.

### Comparative Test

Compare against:

- Manual search through docs.
- Chatbot-only RAG.
- Quorum evidence workflow.

Measure:

- Time.
- Accuracy.
- Confidence.
- Quality of final product decision.

## Next Product Improvements

P0 now:

- Document library.
- "Why fetched" explanations.
- Source reliability labels.
- Evidence type distribution.
- Better information architecture.
- Eval panel in the product.

P1:

- Edit and accept/reject themes.
- Evidence pinning and exclusion.
- Contradiction detection.
- Query refinement suggestions.
- Stronger corpus with more realistic contradictions.

P2:

- Real embedding retrieval.
- Hybrid retrieval with RRF.
- LLM-based synthesis with schema validation.
- Claim-level citation verification.
- Integrations with support/research/roadmap tools.

