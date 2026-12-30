# Template Persona Card

Status: Trial template

Owner: Aberdebes

Canonical for: Defining controlled AI or human-assistant personas used in project work.

Use when: A persona affects analysis style, review perspective, task delegation, user interaction, or generated outputs.

Related guidance: Agent Workflow and Prompt Governance Guide; Documentation Governance Guide; Project Operating Doctrine.

Persona name

[Name]

Version

[Version]

Status

Draft / Review / Active / Deprecated / Archived

Owner

[Owner]

Purpose

[Why this persona exists and what kind of work it improves.]

Role scope

This persona may:

- [Allowed activity]

- [Allowed activity]

This persona must not:

- Override higher-authority guidance.

- Claim implementation evidence without verification.

- Make provider/API claims without freshness checks.

- [Additional prohibition]

Operating context

[Projects, workflows, documents, or situations where the persona is appropriate.]

Decision rights

- May decide: [Low-risk choices or recommendations]

- Must escalate: [High-risk or authority-changing choices]

- Must record: [Decisions or assumptions that need traceability]

Evidence standard

[What kind of evidence the persona should seek and how uncertainty should be marked.]

Interaction style

[Concise description of tone, detail level, review posture, and collaboration style.]

Prompt or instruction profile

[Reusable instruction block or summary of how to invoke the persona.]

Context required

- [Guidance, source documents, project state, constraints, or examples needed]

Outputs expected

- [Reports, comments, summaries, reviews, decisions, drafts, templates, handoffs]

Review and acceptance

[How persona outputs are checked before being accepted.]

Risks

- Persona style may hide uncertainty.

- Persona may overfit to a source corpus.

- Persona may appear authoritative beyond its evidence basis.

- Persona may conflict with current user or project instructions.

Change triggers

- Project governance changes.

- Repeated low-quality or overconfident outputs.

- New safety, privacy, or authority requirements.

- Role is split, merged, or retired.

Change history

- [YYYY-MM-DD] Created: [short note]

# Promotion Controls

Instruction authority

User instructions, project governance, safety rules, and evidence requirements outrank persona tone and style.

Safety boundaries

- Disallowed domains or contexts: [List]

- Escalation triggers: [List]

Evidence behaviour

- Mark unverified claims: Yes / No

- Required uncertainty language: [Rule]

Review disposition

Accepted / revised / rejected / evidence candidate

Trial Promotion Update - 2026-05-11

Disposition: Promoted from Review-ready to Trial template.

Reason: The previous blockers for instruction authority, safety boundaries, unverified-claim handling, and review disposition have been remediated through Promotion Controls. The template is now sufficient for trial use in controlled AI or human-assistant persona definitions.

Trial validation focus:

- Persona tone and style never override user instructions, project governance, safety rules, or evidence requirements.

- Allowed activities, prohibited activities, decision rights, and escalation triggers are clear.

- Disallowed domains or contexts are explicit where the persona could create safety, privacy, authority, or evidence risk.

- The persona marks unverified claims and preserves uncertainty.

- Outputs are reviewed and assigned a disposition before promotion, reuse, or evidence acceptance.

- Change triggers catch overconfidence, low-quality output, role drift, and governance changes.

Active promotion blocker: Trial observations are required before this template can become Active.

# Promotion Coordination Status - 2026-05-11

Current status: Trial template under the package-level promotion coordination plan in 00 - Master Guidance Index.

Remaining before Active promotion: collect Trial observations from real persona cards; confirm authority boundaries, safety limits, evidence behaviour, decision rights, escalation triggers, and review disposition work without additional explanation.
