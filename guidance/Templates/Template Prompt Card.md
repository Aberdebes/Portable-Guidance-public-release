# Template Prompt Card

Status: Trial template

Owner: Aberdebes

Canonical for: Controlled reusable prompts and AI-assisted task instructions.

Use when: A prompt influences project work, generated evidence, testing, summarization, review, or handoff.

Related guidance: Agent Workflow and Prompt Governance Guide; Documentation Governance Guide; Quality, Testing, and Evidence Guide.

Prompt name

[Name]

Version

[Version]

Status

Draft / Review / Active / Deprecated / Archived

Owner

[Owner]

Purpose

[What this prompt is intended to achieve.]

Intended role or agent

[Human role, AI agent, model/tool, or workflow stage]

Authority level

Project active / Master Guidance / draft guidance / advisory / generated / experimental

Inputs required

- [Input]

- [Input]

Context package

Include:

- [Required document, source, excerpt, file, or project state]

Exclude:

- [Material that should not be included]

Instructions

[Prompt text or instruction block. Keep stable instructions separate from task-specific content.]

Constraints

- [Constraint]

- [Constraint]

Output format

[Required structure, fields, schema, document shape, table shape, or file format.]

Evidence and citation rules

- Source requirements: [Rules]

- Citation format: [Rules]

- Verification requirement: [Rules]

- Generated-output status: Raw until reviewed / other status

Uncertainty behaviour

[What the agent should do when source material is missing, stale, conflicting, or insufficient.]

Failure and refusal behaviour

[When to stop, ask for help, refuse, or mark output as unverified.]

Review standard

[How output should be reviewed before acceptance.]

Known risks

- Hallucinated source details.

- Stale provider or API assumptions.

- Overwriting higher-authority guidance.

- Treating generated material as verified evidence.

- [Additional prompt-specific risk]

Change triggers

- Provider or model behaviour changes.

- Output schema changes.

- Authority or evidence rules change.

- Repeated review failures.

- Project lifecycle state changes.

Change history

- [YYYY-MM-DD] Created: [short note]

# Promotion Controls

Instruction layers

- System or platform constraints: [Summary]

- Project governance: [Linked label]

- Reusable prompt instructions: [Instruction block]

- Task-specific variables: [Fields]

Allowed tools/connectors

[Tools, connectors, or none]

Context sensitivity

- Privacy/sensitivity class: [Class]

- Excluded sensitive context: [Rules]

Output review disposition

Accepted / revised / rejected / evidence candidate

Trial Promotion Update - 2026-05-11

Disposition: Promoted from Review-ready to Trial template.

Reason: The previous blockers for instruction layering, allowed tools/connectors, privacy and context sensitivity, and output review disposition have been remediated through Promotion Controls. The template is now sufficient for trial use in controlled reusable prompts and AI-assisted task instructions.

Trial validation focus:

- Instruction layers remain separate from task-specific content.

- Authority level does not allow prompts to override project governance or verified evidence.

- Context packages include required material and exclude sensitive or irrelevant material.

- Allowed tools and connectors are explicit when prompt success depends on them.

- Output format, evidence rules, citation rules, uncertainty handling, and refusal behaviour are specific enough for review.

- Generated outputs receive explicit disposition before promotion, reuse, or evidence acceptance.

- Stale provider, model, tool, or API assumptions trigger review.

Active promotion blocker: Trial observations are required before this template can become Active.

# Promotion Coordination Status - 2026-05-11

Current status: Trial template under the package-level promotion coordination plan in 00 - Master Guidance Index.

Remaining before Active promotion: collect Trial observations from real prompt cards; confirm instruction layering, allowed tools/connectors, context sensitivity, output contract, uncertainty handling, and review disposition work without additional explanation.
