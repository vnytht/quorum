# Research Notes

## Problem Evidence

Knowledge work has a large search and synthesis tax. The most relevant takeaway for this project is not a precise universal percentage, but the pattern: employees lose meaningful time finding, reconciling, and reusing information across fragmented systems.

Useful references:

- McKinsey, "The social economy" and related knowledge-worker productivity research: https://www.mckinsey.com/
- IDC-style enterprise search studies, often cited for time spent searching and not finding information.
- Enterprise RAG research is increasingly focused on realistic internal corpora with noise, duplicates, contradictions, and cross-document dependencies.

Product implication:

Do not build a generic summarizer. Build a system that reduces search, synthesis, and trust friction across messy internal documents.

## Current Product Landscape

Productboard:

- Productboard positions its AI around analyzing feedback at scale, AI-generated feature specs, summaries, and product-context-grounded work.
- Source: https://www.productboard.com/product/ai-for-product-management/
- Source: https://support.productboard.com/hc/en-us/articles/15113485128467-Productboard-AI

Dovetail:

- Strong qualitative research repository and tagging workflow.
- Useful benchmark for research synthesis and source traceability.

AI PRD generators:

- PRD Stacks: https://www.prdstacks.com/
- Keeborg PRD generator: https://www.keeborg.com/generate/prd
- IdeaForge: https://www.ideaforge.chat/
- GetStory: https://getstory.io/
- PRD Forge: https://prdforge.app/

Observed gap:

Many tools generate product documents, but fewer make the source-to-decision chain inspectable with citations, contradictions, confidence, and evaluation.

## Interview Context

Tekion is the interview audience, not the target customer for this product. The project should impress them because it shows product judgment, engineering depth, AI evaluation discipline, and a real market problem.

Useful Tekion context:

- Tekion homepage: https://tekion.com/
- Tekion DMS page: https://cloud.tekion.com/products/dms
- Tekion agentic AI/NADA 2026 announcement: https://cloud.tekion.com/blog/new-standard-agentic-ai-automotive-retail-nada-2026

Signals to mirror in the interview, without making the product Tekion-specific:

- End-to-end systems thinking.
- AI grounded in real workflows.
- Clear business value and ROI.
- Full-stack execution.
- Product, design, and engineering collaboration.
- Ability to question whether the product is solving the right problem.

Product implication:

Frame Quorum as a serious product management tool for any product team drowning in fragmented evidence. The demo should use a general B2B product scenario, not an automotive workflow. Tekion relevance comes through the way you built it: rigorous discovery, inspectable AI, measurable outcomes, and production-minded architecture.

## Reference Project Assessment

Existing class project strengths:

- Clear RAG architecture.
- Source-grounded generation.
- Structured JSON outputs.
- Evaluation framework.
- Quantitative results: retrieval recall, MRR, faithfulness, story quality.

Existing class project limitations:

- CLI-first, not productized.
- Synthetic Databricks corpus, not aligned to a general PM workflow.
- Dense-only retrieval.
- Generates user stories but does not support the broader PM workflow.
- No inspectable product UI.
- No evidence confidence, contradiction detection, or business impact scoring.

Strategic move:

Use the class project as proof that you understand RAG and evaluation. Build the new version as proof that you can do product discovery, UX, full-stack implementation, and product-quality AI for a real PM problem.
