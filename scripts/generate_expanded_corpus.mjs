import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
const corpus = path.join(root, "data", "quorum_demo_corpus");

const workflows = [
  {
    workflow: "data_migration",
    topic: "data imports",
    pain: "CSV and CRM imports fail silently or require manual cleanup",
    userNeed: "preview field mapping, validation errors, and rollback before committing an import",
    metric: "successful first import rate",
    persona: "Operations Manager",
    segment: "Mid-market",
    plan: "Business",
    keywords: ["import", "migration", "csv", "mapping", "rollback"],
  },
  {
    workflow: "dashboard_sharing",
    topic: "dashboard sharing",
    pain: "stakeholders cannot access shared dashboards without the right permissions",
    userNeed: "share links with viewer controls, expiration, and visible access warnings",
    metric: "dashboard share completion rate",
    persona: "RevOps Lead",
    segment: "Enterprise",
    plan: "Enterprise",
    keywords: ["dashboard", "share", "viewer", "permissions", "stakeholder"],
  },
  {
    workflow: "bulk_actions",
    topic: "bulk actions",
    pain: "admins are afraid bulk updates will modify the wrong tasks",
    userNeed: "preview affected records, undo bulk changes, and show a confirmation summary",
    metric: "bulk action completion without support contact",
    persona: "Team Lead",
    segment: "Mid-market",
    plan: "Business",
    keywords: ["bulk", "batch", "undo", "preview", "tasks"],
  },
  {
    workflow: "audit_logs",
    topic: "permissions audit logs",
    pain: "security reviews take too long because admins cannot explain who changed access",
    userNeed: "filterable audit logs for role changes, exports, and admin actions",
    metric: "time to complete access review",
    persona: "IT Admin",
    segment: "Enterprise",
    plan: "Enterprise",
    keywords: ["audit", "logs", "permissions", "access", "security"],
  },
  {
    workflow: "onboarding_experiments",
    topic: "onboarding experiments",
    pain: "teams cannot tell which onboarding checklist variant improves activation",
    userNeed: "experiment labels, cohort metrics, and activation lift reporting",
    metric: "activation lift by cohort",
    persona: "Growth PM",
    segment: "All",
    plan: "All",
    keywords: ["experiment", "onboarding", "cohort", "activation", "checklist"],
  },
  {
    workflow: "ai_summaries",
    topic: "AI summaries",
    pain: "users do not trust AI summaries when cited evidence is missing or too broad",
    userNeed: "sentence-level citations, confidence labels, and a way to correct summaries",
    metric: "AI summary acceptance rate",
    persona: "Product Manager",
    segment: "Mid-market",
    plan: "Business",
    keywords: ["ai", "summary", "summaries", "citation", "trust"],
  },
  {
    workflow: "notification_digest",
    topic: "notification digests",
    pain: "users ignore notifications because real updates are mixed with low-value noise",
    userNeed: "daily digest controls, priority filters, and quiet hours",
    metric: "notification engagement rate",
    persona: "Project Manager",
    segment: "SMB",
    plan: "Team",
    keywords: ["digest", "notification", "quiet", "priority", "updates"],
  },
  {
    workflow: "mobile_offline",
    topic: "mobile offline mode",
    pain: "field teams lose work when connectivity drops",
    userNeed: "offline drafts, sync status, conflict resolution, and retry controls",
    metric: "mobile task save success rate",
    persona: "Field Coordinator",
    segment: "Mid-market",
    plan: "Business",
    keywords: ["mobile", "offline", "sync", "draft", "field"],
  },
  {
    workflow: "enterprise_admin_controls",
    topic: "enterprise admin controls",
    pain: "large customers need delegated administration without granting full account owner access",
    userNeed: "scoped admin roles, approval policies, and admin activity visibility",
    metric: "enterprise rollout completion rate",
    persona: "IT Admin",
    segment: "Enterprise",
    plan: "Enterprise",
    keywords: ["admin", "delegated", "policy", "approval", "enterprise"],
  },
  {
    workflow: "roadmap_prioritization",
    topic: "roadmap prioritization",
    pain: "PMs cannot connect roadmap choices back to customer evidence and revenue impact",
    userNeed: "evidence-weighted opportunity scoring and linked customer asks",
    metric: "roadmap decision cycle time",
    persona: "Product Lead",
    segment: "Enterprise",
    plan: "Enterprise",
    keywords: ["roadmap", "prioritization", "evidence", "revenue", "opportunity"],
  },
  {
    workflow: "localization",
    topic: "localization",
    pain: "non-US teams struggle with untranslated setup, date formats, and approval language",
    userNeed: "localized onboarding, regional formatting, and translated templates",
    metric: "non-US activation rate",
    persona: "Regional Ops Lead",
    segment: "Enterprise",
    plan: "Enterprise",
    keywords: ["localization", "translation", "locale", "regional", "date"],
  },
  {
    workflow: "performance",
    topic: "performance",
    pain: "large workspaces load slowly and make users think the app is broken",
    userNeed: "faster project loading, skeleton states, and clear progress feedback",
    metric: "p95 project load time",
    persona: "Workspace Admin",
    segment: "Enterprise",
    plan: "Enterprise",
    keywords: ["performance", "slow", "load", "latency", "large"],
  },
];

const specs = [
  ["analytics", "AN", "analytics_summary", 7, 24],
  ["interviews", "INT", "interview", 11, 35],
  ["support_tickets", "TKT", "support_ticket", 11, 35],
  ["customer_success", "CS", "customer_success", 7, 17],
  ["sales_notes", "SALE", "sales_note", 7, 17],
  ["prds", "PRD", "prd", 6, 11],
  ["decision_logs", "DEC", "decision_log", 6, 10],
];

const bodies = {
  analytics_summary: (item, n) => `Analysis period: 2026-02-${String((n % 20) + 1).padStart(2, "0")} to 2026-03-${String((n % 20) + 1).padStart(2, "0")}

Workflow analyzed: ${item.topic}

Funnel:
1. Workflow opened: ${4200 + n * 37} sessions
2. Key action started: ${2600 + n * 29} sessions
3. Review or confirmation reached: ${1300 + n * 17} sessions
4. Workflow completed: ${680 + n * 11} sessions

Observed issue:
${item.pain}. The strongest drop-off appears when users need to understand system behavior before committing the action.

Opportunity:
Users need ${item.userNeed}. Suggested success metric: ${item.metric}.`,
  interview: (item, n) => `Interviewer: Walk me through your experience with ${item.topic}.

Participant: The problem is that ${item.pain}. I understand what I want to do, but the product makes me feel like I could make a mistake.

Interviewer: What do you do today?

Participant: I either ask someone else, export data manually, or delay the workflow until I have more confidence. That slows the team down.

Interviewer: What would help?

Participant: I need ${item.userNeed}. If I had that, I would complete the workflow without opening a support ticket.

Interview note:
Participant ${n} specifically mentioned ${item.keywords.slice(0, 3).join(", ")} as the language they would use when searching for help.`,
  support_ticket: (item) => `SUBJECT: Need help with ${item.topic}

BODY:
We are blocked because ${item.pain}. The current experience does not explain what will happen next, so we are afraid to continue.

Expected behavior:
Please add ${item.userNeed}. We need this to reduce support back-and-forth and complete the workflow confidently.

Business impact:
This affects ${item.metric} and creates extra operational work for our team.`,
  customer_success: (item) => `Account note:
The customer raised ${item.topic} during implementation. They said ${item.pain}.

Observed pattern:
The champion can describe the desired outcome, but does not trust the current flow enough to proceed without guidance.

CS recommendation:
Prioritize ${item.userNeed}. Track ${item.metric} after release.

Expansion risk:
If unresolved, the account may require high-touch support for rollout.`,
  sales_note: (item) => `Sales note:
The buyer asked about ${item.topic} during evaluation. They compared RelayOps against competitors that make the workflow easier to verify.

Objection:
"${item.pain}. We need to know the product can handle this before we roll it out."

Requested proof:
Show ${item.userNeed} and provide evidence that ${item.metric} improves for similar customers.`,
  prd: (item) => `Problem:
Customers struggle with ${item.topic} because ${item.pain}.

V0 requirements:
1. Provide ${item.userNeed}.
2. Instrument ${item.metric}.
3. Show clear empty, loading, success, and error states.
4. Preserve an audit trail of important user actions.

Non-goal:
Do not redesign the entire product area in the first release.`,
  decision_log: (item) => `Meeting summary:
Product, design, engineering, and customer-facing teams reviewed evidence about ${item.topic}.

Signals discussed:
- ${item.pain}.
- Customers asked for ${item.userNeed}.
- The team needs a measurable way to track ${item.metric}.

Decision:
Prioritize the smallest workflow change that improves confidence before users commit the action.

Open question:
Should this ship as a default behavior or an advanced control?`,
};

function titleFor(docType, item) {
  const prefix = {
    analytics_summary: "Analysis",
    interview: "Interview",
    support_ticket: "Support ticket",
    customer_success: "CS note",
    sales_note: "Sales note",
    prd: "PRD",
    decision_log: "Decision log",
  }[docType];
  return `${prefix}: ${item.topic}`;
}

function reliability(docType, index) {
  if (docType === "analytics_summary" || docType === "decision_log") return "high";
  if (docType === "interview" && index % 3 !== 0) return "high";
  return "medium";
}

let workflowIndex = 0;
let created = 0;

for (const [dir, prefix, docType, start, end] of specs) {
  const folder = path.join(corpus, dir);
  fs.mkdirSync(folder, { recursive: true });
  for (let id = start; id <= end; id += 1) {
    const item = workflows[workflowIndex % workflows.length];
    workflowIndex += 1;
    const docId = `${prefix}-${String(id).padStart(3, "0")}`;
    const file = path.join(folder, `${docId}.txt`);
    if (fs.existsSync(file)) continue;
    const content = [
      `DOC_ID: ${docId}`,
      `DOC_TYPE: ${docType}`,
      `TITLE: ${titleFor(docType, item)}`,
      `DATE: 2026-03-${String((id % 24) + 1).padStart(2, "0")}`,
      `PERSONA: ${item.persona}`,
      `COMPANY_SEGMENT: ${item.segment}`,
      `PLAN_TYPE: ${item.plan}`,
      `WORKFLOW: ${item.workflow}`,
      `SOURCE_RELIABILITY: ${reliability(docType, id)}`,
      "---",
      bodies[docType](item, id),
      "",
    ].join("\n");
    fs.writeFileSync(file, content, "utf8");
    created += 1;
  }
}

console.log(`Created ${created} documents.`);
