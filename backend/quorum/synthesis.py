from __future__ import annotations

from collections import Counter

from .models import Evidence, PRDBrief, QualitySignals, Theme, UserStory, ValidationPlan


THEME_RULES = [
    {
        "name": "Admins cannot see what collaborators will access",
        "keywords": ["permission", "access", "role", "roles", "preview", "contractor", "exposing", "security", "collaborator", "collaborators"],
        "severity": "high",
        "description": "Workspace admins hesitate to invite collaborators because role labels do not make actual access clear.",
        "story": "As a Workspace Admin, I want to preview each collaborator's project and workspace access before sending invites, so that I can invite my team without exposing sensitive information.",
        "criteria": [
            "Shows projects, tasks, notes, and files visible to the invited collaborator.",
            "Explains whether workspace permissions or project permissions take precedence.",
            "Warns when an invite grants access to restricted or customer-sensitive content.",
        ],
    },
    {
        "name": "Invite emails lack project context",
        "keywords": ["email", "invite", "invites", "inviting", "slack", "context", "generic", "message", "ignored", "accept", "collaborator", "collaborators"],
        "severity": "medium",
        "description": "Team leads need to send separate messages because invite emails do not explain why the recipient should join.",
        "story": "As a Team Lead, I want to attach a project and short message to each invite, so that collaborators understand the task waiting for them before they join.",
        "criteria": [
            "Invite sender can add a short custom message.",
            "Invite email shows the relevant project or handoff.",
            "Invite acceptance page repeats the sender's context.",
        ],
    },
    {
        "name": "Invite timing happens before workspace readiness",
        "keywords": ["setup", "readiness", "checklist", "staging", "configure", "premature", "invite", "invites", "inviting", "collaborator", "collaborators"],
        "severity": "medium",
        "description": "Admins want to configure structure, templates, and permissions before inviting the broader team.",
        "story": "As a Workspace Admin, I want a workspace readiness checklist before inviting collaborators, so that I can launch the team into a prepared workspace.",
        "criteria": [
            "Checklist identifies missing projects, templates, and permission settings.",
            "Admin can postpone invites without losing setup progress.",
            "System recommends the best time to invite collaborators.",
        ],
    },
    {
        "name": "Admins fear noisy or confusing notifications",
        "keywords": ["notification", "notifications", "spam", "silently", "schedule", "confusion"],
        "severity": "low",
        "description": "Admins delay broad invites because they cannot preview or control invite-related notifications.",
        "story": "As an Operations Manager, I want to preview and schedule invite notifications, so that I can roll out RelayOps without confusing my team.",
        "criteria": [
            "Admin can preview invite emails and in-app notifications.",
            "Admin can schedule invites for a specific launch time.",
            "Admin can send reminders only to people who have not accepted.",
        ],
    },
    {
        "name": "PDF exports are unreliable for stakeholder reporting",
        "keywords": ["export", "pdf", "report", "reports", "filters", "timestamp", "qbr", "dashboard"],
        "severity": "high",
        "description": "Teams need shareable reports that preserve filters, date ranges, and generated timestamps.",
        "story": "As a RevOps Lead, I want reliable PDF exports with filters and timestamps, so that I can share accurate reports with executives and customers.",
        "criteria": [
            "PDF exports preserve active filters and date range.",
            "Exports show generated timestamp and report owner.",
            "Failed exports return a clear error state and recovery path.",
        ],
    },
    {
        "name": "Seat expansion stalls when pricing is unclear",
        "keywords": ["pricing", "billing", "seat", "seats", "prorated", "renewal", "cost", "finance"],
        "severity": "high",
        "description": "Admins delay adding seats when the billing page does not explain current cost, new cost, proration, and renewal impact.",
        "story": "As a Finance Admin, I want a plain-language cost breakdown before adding seats, so that I can approve expansion without contacting support.",
        "criteria": [
            "Show current cost, new cost, and delta before confirmation.",
            "Explain prorated charge due today.",
            "Show renewal date and renewal amount.",
        ],
    },
    {
        "name": "Mobile task assignment is too slow",
        "keywords": ["mobile", "task", "tasks", "assignee", "picker", "field", "scrolling"],
        "severity": "medium",
        "description": "Mobile users abandon task creation when they must choose from long, unscoped teammate lists.",
        "story": "As an Operations Manager, I want mobile assignee suggestions scoped to the current project, so that I can create and assign tasks quickly in the field.",
        "criteria": [
            "Show project members before the full company list.",
            "Support search inside the mobile assignee picker.",
            "Measure first-task creation and assignment completion on mobile.",
        ],
    },
    {
        "name": "Slack alert fatigue reduces integration trust",
        "keywords": ["slack", "alert", "alerts", "notification", "duplicate", "muted", "bot", "preset"],
        "severity": "medium",
        "description": "Teams mute or disable the Slack integration when default alerts are too noisy or duplicative.",
        "story": "As a Team Lead, I want configurable Slack alert presets, so that my team only receives important workflow updates.",
        "criteria": [
            "Default new Slack connections to important changes only.",
            "Provide quiet, standard, and launch-critical presets.",
            "Avoid duplicate alerts for the same task update.",
        ],
    },
    {
        "name": "Template discovery fails because naming does not match user language",
        "keywords": ["template", "templates", "gallery", "synonym", "recommended", "client", "launch", "handoff"],
        "severity": "medium",
        "description": "Users start from blank because template names do not match the words they use for their workflows.",
        "story": "As a Project Manager, I want template search to understand normal workflow language, so that I can start from the right project structure faster.",
        "criteria": [
            "Support synonym matching for common workflow terms.",
            "Show role-based recommended templates before the full gallery.",
            "Track project-created-from-template conversion.",
        ],
    },
    {
        "name": "Global search misses known work",
        "keywords": ["search", "zero", "archived", "alias", "aliases", "project", "code", "results"],
        "severity": "high",
        "description": "Users lose trust when global search returns no results for archived projects, aliases, or old project codes that actually exist.",
        "story": "As an Operations Manager, I want search to include archived work and known aliases, so that I can find past decisions and projects without manual navigation.",
        "criteria": [
            "Include archived projects with a clear archive badge.",
            "Index customer aliases and old project codes.",
            "Explain when filters exclude possible matches.",
        ],
    },
    {
        "name": "Automation builder language is too technical",
        "keywords": ["automation", "automations", "trigger", "condition", "conditions", "rule", "rules", "state", "attribute"],
        "severity": "medium",
        "description": "Users know the workflow they want but abandon rule creation when the builder uses technical condition language.",
        "story": "As a Team Lead, I want plain-English automation recipes, so that I can create common rules without learning technical terminology.",
        "criteria": [
            "Offer plain-language templates for common automations.",
            "Translate technical conditions into workflow language.",
            "Allow users to edit generated rules before activation.",
        ],
    },
    {
        "name": "SSO provisioning needs a dry run",
        "keywords": ["sso", "scim", "provisioning", "provision", "dry", "run", "groups", "matched", "deactivated"],
        "severity": "high",
        "description": "Enterprise IT admins need to preview user and group changes before enabling SSO or SCIM provisioning.",
        "story": "As an IT Admin, I want a provisioning dry run, so that I can review created, matched, deactivated, and conflicted users before rollout.",
        "criteria": [
            "Show users to create, match, deactivate, and review.",
            "Flag email alias conflicts before sync.",
            "Require confirmation before first production provisioning run.",
        ],
    },
    {
        "name": "Product decisions get buried in comments",
        "keywords": ["comment", "comments", "mention", "mentions", "decision", "decisions", "thread", "threads"],
        "severity": "medium",
        "description": "Important product decisions are lost in comment threads and become hard to defend later.",
        "story": "As a Product Manager, I want to mark a comment as a decision, so that the decision is preserved and linked to the related PRD or launch plan.",
        "criteria": [
            "Allow users to mark a comment as a decision.",
            "Add marked decisions to a searchable decision log.",
            "Link decisions back to the original thread and related PRD.",
        ],
    },
    {
        "name": "Webhook debugging is not self-serve",
        "keywords": ["api", "webhook", "webhooks", "replay", "payload", "logs", "delivery", "endpoint"],
        "severity": "high",
        "description": "API customers cannot move integrations into production without webhook delivery logs, payload previews, and replay.",
        "story": "As an Engineering Lead, I want webhook delivery logs and replay, so that my team can debug integrations without temporary tooling.",
        "criteria": [
            "Show webhook attempts with timestamp, endpoint, and response code.",
            "Show redacted payload previews.",
            "Allow failed events to be replayed.",
        ],
    },
    {
        "name": "Data imports need safer preview and rollback",
        "keywords": ["import", "imports", "migration", "csv", "mapping", "rollback"],
        "severity": "high",
        "description": "Users hesitate to import data when mapping errors, validation failures, and rollback behavior are not visible before commit.",
        "story": "As an Operations Manager, I want import preview, validation, and rollback, so that I can migrate data without corrupting my workspace.",
        "criteria": ["Preview field mapping before import.", "Show row-level validation errors.", "Allow rollback for failed imports."],
    },
    {
        "name": "Dashboard sharing needs clear access controls",
        "keywords": ["dashboard", "dashboards", "share", "sharing", "viewer", "stakeholder"],
        "severity": "medium",
        "description": "Teams struggle to share dashboards when viewer permissions, link access, and stakeholder visibility are unclear.",
        "story": "As a RevOps Lead, I want controlled dashboard sharing, so that stakeholders can view the right report without extra access risk.",
        "criteria": ["Show who can access a shared dashboard.", "Support expiring viewer links.", "Warn when a dashboard includes restricted data."],
    },
    {
        "name": "Bulk actions need preview and undo",
        "keywords": ["bulk", "batch", "undo", "preview", "tasks", "records"],
        "severity": "high",
        "description": "Admins avoid bulk actions because they cannot preview affected records or undo mistakes.",
        "story": "As a Team Lead, I want bulk action preview and undo, so that I can safely update many tasks at once.",
        "criteria": ["Preview affected records.", "Require confirmation for destructive changes.", "Provide undo for recent bulk updates."],
    },
    {
        "name": "Audit logs are required for access reviews",
        "keywords": ["audit", "logs", "log", "security", "access", "role"],
        "severity": "high",
        "description": "Enterprise admins need filterable audit logs to explain role changes, exports, and sensitive admin actions.",
        "story": "As an IT Admin, I want searchable audit logs, so that I can complete security reviews without manual investigation.",
        "criteria": ["Log role and permission changes.", "Filter audit events by user and object.", "Export audit logs for review."],
    },
    {
        "name": "Onboarding experiments need cohort visibility",
        "keywords": ["experiment", "experiments", "cohort", "activation", "checklist", "variant"],
        "severity": "medium",
        "description": "Growth teams cannot tell which onboarding variant improves activation without cohort-level experiment reporting.",
        "story": "As a Growth PM, I want onboarding experiment reporting, so that I can compare activation lift by cohort.",
        "criteria": ["Label users by experiment variant.", "Show activation lift by cohort.", "Preserve experiment history."],
    },
    {
        "name": "AI summaries need citation-level trust controls",
        "keywords": ["ai", "summary", "summaries", "citation", "citations", "trust"],
        "severity": "high",
        "description": "Users do not trust AI summaries unless they can inspect sentence-level citations and correct weak claims.",
        "story": "As a Product Manager, I want cited AI summaries, so that I can use generated synthesis in stakeholder discussions.",
        "criteria": ["Attach citations to summary claims.", "Show confidence labels.", "Allow users to correct or reject summaries."],
    },
    {
        "name": "Notification digests need priority controls",
        "keywords": ["digest", "digests", "notification", "notifications", "quiet", "priority"],
        "severity": "medium",
        "description": "Users ignore notifications when important updates are mixed with low-value noise.",
        "story": "As a Project Manager, I want configurable notification digests, so that I can see important updates without constant interruption.",
        "criteria": ["Support daily digest settings.", "Add priority filters.", "Respect quiet hours."],
    },
    {
        "name": "Mobile offline work needs reliable sync",
        "keywords": ["mobile", "offline", "sync", "draft", "field", "connectivity"],
        "severity": "high",
        "description": "Field teams lose work when mobile connectivity drops and offline sync state is unclear.",
        "story": "As a Field Coordinator, I want offline drafts and sync status, so that I can keep working without reliable connectivity.",
        "criteria": ["Save offline drafts.", "Show sync status.", "Resolve sync conflicts clearly."],
    },
    {
        "name": "Enterprise admins need delegated controls",
        "keywords": ["delegated", "admin", "admins", "policy", "approval", "enterprise"],
        "severity": "high",
        "description": "Large customers need scoped admin roles and approval policies without granting full account-owner access.",
        "story": "As an IT Admin, I want delegated admin controls, so that teams can manage their areas without full account privileges.",
        "criteria": ["Create scoped admin roles.", "Support approval policies.", "Show admin activity visibility."],
    },
    {
        "name": "Roadmap prioritization needs linked evidence",
        "keywords": ["roadmap", "prioritization", "prioritize", "evidence", "revenue", "opportunity"],
        "severity": "medium",
        "description": "PMs need to connect roadmap choices to customer evidence, revenue impact, and opportunity scoring.",
        "story": "As a Product Lead, I want evidence-weighted roadmap scoring, so that prioritization decisions are defensible.",
        "criteria": ["Link customer asks to roadmap items.", "Show evidence and revenue weighting.", "Track decision rationale."],
    },
    {
        "name": "Localization gaps hurt non-US activation",
        "keywords": ["localization", "translation", "locale", "regional", "date", "language"],
        "severity": "medium",
        "description": "Non-US teams struggle when setup, templates, dates, and approval language are not localized.",
        "story": "As a Regional Ops Lead, I want localized setup and templates, so that regional teams can activate without translation workarounds.",
        "criteria": ["Localize setup copy.", "Support regional date formats.", "Translate common templates."],
    },
    {
        "name": "Large workspaces need better performance feedback",
        "keywords": ["performance", "slow", "load", "loading", "latency", "large"],
        "severity": "high",
        "description": "Users think the app is broken when large workspaces load slowly without progress feedback.",
        "story": "As a Workspace Admin, I want faster loading and clear progress states, so that large projects remain usable.",
        "criteria": ["Improve p95 project load time.", "Show skeleton states.", "Expose progress for long loading operations."],
    },
]

NON_AFFECTED_PERSONAS = {
    "Product Analyst",
    "Product Leadership",
    "Customer Success Manager",
    "Economic Buyer",
}


def synthesize(query: str, evidence: list[Evidence]) -> tuple[list[Theme], list[UserStory], PRDBrief, ValidationPlan, QualitySignals]:
    themes = build_themes(query, evidence)
    stories = build_stories(themes)
    prd = build_prd(query, themes)
    validation = build_validation_plan(themes)
    quality = build_quality(evidence, themes, stories)
    return themes, stories, prd, validation, quality


def build_themes(query: str, evidence: list[Evidence]) -> list[Theme]:
    combined = " ".join(item.snippet.lower() for item in evidence)
    query_terms = {term.strip("?,.").lower() for term in query.split()}
    ranked_themes: list[tuple[float, Theme]] = []
    for rule in THEME_RULES:
        hits = [item for item in evidence if any(keyword in item.snippet.lower() for keyword in rule["keywords"])]
        if not hits and not any(keyword in combined for keyword in rule["keywords"]):
            continue
        query_overlap = len(query_terms.intersection(set(rule["keywords"])))
        if query_overlap == 0:
            continue
        citations = [item.citation_id for item in hits[:4]] or [item.citation_id for item in evidence[:2]]
        personas = sorted(
            {item.persona for item in hits if item.persona and item.persona not in NON_AFFECTED_PERSONAS}
            or {item.persona for item in evidence if item.persona and item.persona not in NON_AFFECTED_PERSONAS}
        )
        source_diversity = len({item.doc_type for item in hits}) or len({item.doc_type for item in evidence})
        confidence = min(0.95, 0.45 + 0.12 * len(hits) + 0.08 * source_diversity)
        relevance = (query_overlap * 5) + (len(hits) * 2) + source_diversity
        ranked_themes.append(
            (
                relevance,
                Theme(
                    name=rule["name"],
                    description=rule["description"],
                    severity=rule["severity"],
                    affected_personas=personas[:4],
                    evidence_count=max(len(hits), len(citations)),
                    source_diversity=source_diversity,
                    confidence=round(confidence, 2),
                    citations=citations,
                ),
            )
        )
    return [theme for _, theme in sorted(ranked_themes, key=lambda item: item[0], reverse=True)[:4]]


def build_stories(themes: list[Theme]) -> list[UserStory]:
    stories: list[UserStory] = []
    for theme in themes:
        rule = next((item for item in THEME_RULES if item["name"] == theme.name), None)
        if not rule:
            continue
        stories.append(
            UserStory(
                story=rule["story"],
                acceptance_criteria=rule["criteria"],
                rationale=f"This story addresses the theme: {theme.description}",
                linked_theme=theme.name,
                citations=theme.citations,
            )
        )
    return stories


def build_prd(query: str, themes: list[Theme]) -> PRDBrief:
    top_theme_names = [theme.name for theme in themes]
    personas = sorted({persona for theme in themes for persona in theme.affected_personas})
    focus = ", ".join(top_theme_names) or "insufficient evidence"
    return PRDBrief(
        problem=(
            f"For the question '{query}', the strongest evidence points to: {focus}."
        ),
        goals=[
            "Reduce the highest-friction step shown in the retrieved evidence.",
            "Give users enough context to complete the workflow without support or manual workarounds.",
            "Improve the measurable conversion or completion rate tied to this workflow.",
        ],
        non_goals=[
            "Solve adjacent workflow problems not represented in the retrieved evidence.",
            "Replace human product judgment with an automatically generated PRD.",
        ],
        personas=personas or ["Workspace Admin", "Team Lead"],
        requirements=[
            "Address the top cited user pain with a visible product affordance.",
            "Explain system behavior before users commit to the action.",
            "Instrument the key funnel step so impact can be measured.",
        ],
        success_metrics=[
            "Increase completion rate for the affected workflow.",
            "Reduce support tickets related to the cited confusion.",
            "Reduce manual workaround usage reported by customers.",
        ],
        risks=[
            "The retrieved evidence may overrepresent a specific segment or persona.",
            "A fix may add extra steps if the interaction is not designed carefully.",
            "Analytics must distinguish intent, completion, and meaningful downstream value.",
        ],
        open_questions=[
            "Which persona experiences this problem most often?",
            "Is the issue caused by missing information, poor defaults, or product reliability?",
            "Which metric should define success for the first release?",
        ],
    )


def build_validation_plan(themes: list[Theme]) -> ValidationPlan:
    return ValidationPlan(
        research_questions=[
            "Do users understand the proposed fix without additional explanation?",
            "Does the fix reduce the manual workaround described in the evidence?",
            "Which segment or persona benefits most from the change?",
        ],
        metrics_to_monitor=[
            "Workflow completion rate.",
            "Support ticket volume for the affected workflow.",
            "Retry, abandonment, or manual workaround rate.",
            "Downstream activation or expansion impact.",
        ],
        experiment_ideas=[
            "Run a moderated usability test with 5 target users.",
            "A/B test the proposed affordance against the current flow.",
            "Review session recordings for the key drop-off step.",
        ],
        risks_to_validate=[
            "The solution may optimize for one segment while hurting another.",
            "The root cause may be reliability or policy rather than UI clarity.",
            "Users may still need human approval or process changes outside the product.",
        ],
        follow_up_evidence_needed=[
            "More evidence from users who abandoned the workflow.",
            "Segmented funnel analysis by company size and plan.",
            "Recent support tickets after the latest product release.",
        ],
    )


def build_quality(evidence: list[Evidence], themes: list[Theme], stories: list[UserStory]) -> QualitySignals:
    cited = {citation for theme in themes for citation in theme.citations}
    cited.update(citation for story in stories for citation in story.citations)
    citation_coverage = len(cited) / max(len(evidence), 1)
    source_diversity = len({item.doc_type for item in evidence})
    avg_score = sum(item.score for item in evidence) / max(len(evidence), 1)
    persona_counts = Counter(item.persona for item in evidence if item.persona)
    gaps = []
    if source_diversity < 3:
        gaps.append("Evidence comes from fewer than three source types.")
    if not any(item.doc_type == "analytics_summary" for item in evidence):
        gaps.append("No analytics evidence was retrieved for this question.")
    if persona_counts and persona_counts.most_common(1)[0][1] == len(evidence):
        gaps.append("Evidence is concentrated on one persona.")

    return QualitySignals(
        citation_coverage=round(min(citation_coverage, 1.0), 2),
        source_diversity=source_diversity,
        retrieval_confidence=round(avg_score, 2),
        unsupported_claim_warnings=[],
        known_gaps=gaps,
    )
