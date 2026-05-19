# Demo Corpus Plan

## Fictional Company

Company: RelayOps

Product: B2B collaboration and workflow platform for cross-functional teams.

Core product area for demo: Team onboarding and collaborator activation.

Why this domain:

- It is general B2B SaaS.
- PMs understand the activation problem quickly.
- It naturally involves multiple evidence types: interviews, support, sales, customer success, analytics, prior PRDs.
- It creates a clear product question with measurable outcomes.

## Core Product Question

Primary demo query:

> Why are teams dropping off before inviting collaborators?

Supporting queries:

- What are the biggest onboarding blockers for workspace admins?
- What evidence supports building a permissions preview?
- Which personas are most affected by invite and permission confusion?
- What user stories should we prioritize to improve team activation?
- What open questions should we validate before building?

## Product Context

RelayOps helps teams create shared workspaces, invite collaborators, assign permissions, and manage project handoffs.

The company has an activation problem:

- 64% of new workspaces create a project.
- 38% invite at least one collaborator.
- 22% reach the "activated team" milestone: three collaborators, one shared project, and one completed handoff.

Leadership asks the PM team to understand why teams stall before inviting collaborators.

## Hypothesized Pain Themes

Theme 1: Admins are unsure what invited collaborators can access.

- Users fear exposing sensitive project or customer data.
- Permission labels are too abstract.
- Admins delay invites until they can confirm access rules.

Theme 2: Invitation flow happens before teams understand workspace structure.

- Users are asked to invite collaborators before they know what project setup should look like.
- Empty-state guidance is generic.
- Users want to configure first, invite second.

Theme 3: Team leads cannot explain the value of joining.

- Invite emails feel generic.
- Collaborators ignore invites because the task/context is unclear.
- Team leads manually send separate Slack/email explanations.

Theme 4: Notifications create fear of spamming teammates.

- Admins worry invites will trigger too many notifications.
- No preview of what the invitee sees.
- Some teams test with personal emails first.

Theme 5: Sales promises setup flexibility that onboarding does not support.

- Prospects expect role templates.
- Customer success manually creates setup checklists.
- Product does not support common team structures out of the box.

## Document Set

Target: 36 documents.

Interviews: 8

- Workspace admin at mid-market SaaS.
- Team lead at design agency.
- Operations manager at healthcare startup.
- Project manager at enterprise IT.
- IC collaborator who ignored invite.
- Admin who delayed invite due to permissions.
- Team lead who created separate onboarding doc.
- Admin who abandoned setup.

Support tickets: 6

- Permission confusion.
- Invite email unclear.
- Notification concerns.
- Role template request.
- Collaborator cannot access right project.
- Admin wants invite preview.

Sales notes: 5

- Prospect asks about role templates.
- Enterprise buyer asks about data exposure.
- Team collaboration deal blocked by onboarding complexity.
- Sales engineer notes repeated permission demo questions.
- Competitive loss due to simpler onboarding.

Customer success notes: 5

- CSM manually walks admin through setup.
- Account at risk due to low team adoption.
- Onboarding call reveals invite hesitancy.
- Expansion blocked because only one champion uses product.
- Customer creates external spreadsheet for access planning.

Analytics summaries: 3

- Activation funnel.
- Invite email engagement.
- Permission setup behavior.

Prior PRDs: 4

- Workspace onboarding v1.
- Role-based permissions v1.
- Invite email redesign.
- Team templates exploration.

Decision logs / retros: 5

- Onboarding experiment retro.
- Permissions design review.
- Sales feedback synthesis.
- Activation metrics review.
- Roadmap decision log.

## Metadata Schema

```json
{
  "doc_id": "INT-001",
  "doc_type": "interview",
  "title": "Workspace admin onboarding interview",
  "date": "2026-01-12",
  "persona": "Workspace Admin",
  "company_segment": "Mid-market",
  "plan_type": "Business",
  "workflow": "team_invitation",
  "source_reliability": "high"
}
```

## Evaluation Set

Create 20 labeled eval questions.

Each eval item should include:

- `id`
- `query`
- `expected_sources`
- `expected_themes`
- `expected_personas`

Example:

```json
{
  "id": "Q01",
  "query": "Why are admins hesitant to invite collaborators?",
  "expected_sources": ["INT-002.txt", "TKT-001.txt", "CS-003.txt"],
  "expected_themes": ["permission confusion", "data exposure", "invite preview"],
  "expected_personas": ["Workspace Admin", "Team Lead"]
}
```

## Demo Narrative

1. PM sees activation drop-off in analytics.
2. PM asks Quorum why teams are not inviting collaborators.
3. Quorum retrieves evidence across interviews, support, sales, CS, analytics, and prior PRDs.
4. Quorum clusters evidence into themes.
5. PM inspects citations and direct snippets.
6. Quorum generates PRD brief and user stories.
7. Quality panel shows citation coverage and gaps.
8. PM exports an evidence-backed brief.

## Why This Corpus Works

It creates a realistic PM challenge:

- Data says what is happening.
- Qualitative evidence explains why.
- Sales and CS reveal commercial impact.
- Support tickets show repeated friction.
- Prior PRDs show product history.
- Retros and decision logs show organizational context.

This is exactly the kind of messy evidence environment Quorum is meant to handle.

