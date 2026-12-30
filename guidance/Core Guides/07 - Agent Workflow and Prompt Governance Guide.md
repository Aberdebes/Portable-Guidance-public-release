# 07 - Agent Workflow and Prompt Governance Guide

Status: Trial

Owner: Aberdebes

Canonical for: Prompt libraries, system messages, personas, staged execution, context packaging, instruction hierarchy, and AI-output evidence rules.

Purpose: Make AI-assisted work usable, reviewable, and governable instead of treating prompts and generated outputs as invisible process residue.

Scope: Applies to AI prompts, agent roles, personas, system messages, generated tests, generated summaries, orchestration plans, context bundles, and handoffs.

Non-scope: This guide does not define provider-specific API usage. Provider references must be verified against current official documentation before operational use.

Depends on: 02 - Documentation Governance Guide; 04 - Specification and Contract Guide; 06 - Quality, Testing, and Evidence Guide.

Evidence basis: Abstracted from independently developed planning, specification, architecture, quality, and AI-assisted workflow documents. Detailed source mapping is retained privately.

Source abstraction status: Prompt-derived material and AI-generated outputs remain draft evidence until reviewed and accepted.

Last reviewed: 2026-05-11; promoted to Trial: 2026-05-11

# Purpose

AI-assisted work should have the same discipline as other project work: clear purpose, inputs, constraints, outputs, evidence, review, and handoff. Prompts are not magic incantations; they are operational artifacts with contracts.

This guide keeps agents, prompts, personas, generated tests, and summaries aligned with project governance.

## Portable agent-workflow boundaries

A PG prompt or agent-workflow instruction is human-readable guidance for scoped agent use, context preparation, execution expectations, review, and handoff. An agent may read and apply it using whatever tools it has been authorised to use; doing so does not make PG an execution runtime. Project-local prompts, agent definitions, routing files, orchestration scripts, tool adapters, provider settings, machine-readable records, and workflow engines are implementation evidence or adapter detail unless generalized and accepted through Portable Guidance. Agents and automation act within explicitly granted authority (Guide 00; Guide 08 for work authorization).

Agent execution is a scoped claim. It is not by itself validation, independent review, owner disposition, implementation authorization, readiness, activation, conformance, release, or Active promotion.

# Prompt governance principles

1. Treat prompts as controlled project artifacts when they influence outcomes.

2. Separate instruction hierarchy from task content.

3. Package context deliberately.

4. Specify output shape and evidence expectations.

5. Review generated outputs before promotion.

6. Preserve uncertainty, conflicts, and assumptions.

7. Avoid stale provider assumptions in active guidance.

8. Record what the agent actually verified.

# Instruction hierarchy

Use a clear hierarchy:

1. Safety, law, privacy, and platform constraints.

2. Project-specific active governance.

3. Active Master Guidance.

4. Task-specific user instructions.

5. Prompt card constraints and output format.

6. Advisory examples, style hints, or source notes.

When instructions conflict, resolve at the highest applicable authority and record important tradeoffs.

Instruction hierarchy supports conflict handling and scoping; it is not a provider, runtime, or session control system. Context packets, personas, and role definitions are bounded workflow aids and do not replace source authority, review, or owner disposition. Context contents remain subject to the authority and traceability of their underlying sources.

# Prompt card contract

A prompt card should define:

- Name and version.

- Purpose.

- Intended user or agent role.

- Inputs required.

- Context package.

- Constraints.

- Output format.

- Evidence and citation rules.

- Review standard.

- Failure or uncertainty behaviour.

- Known risks.

- Change history.

# Persona governance

Personas can help with framing, expertise, and user experience, but they should not override evidence, safety, or project governance. A persona card should state role, scope, allowed decisions, prohibited claims, preferred evidence, and handoff obligations.

Use personas for perspective and workflow quality. Do not use them as authority substitutes.

Persona tone, style, or role framing must never override user instructions, project governance, safety constraints, evidence requirements, or the stated output contract. If a persona conflicts with higher authority, narrow or ignore the persona and record the conflict when it affects the result.

# Context packaging

A context package should include only what the task needs:

- Project purpose and current state.

- Relevant active guidance.

- Source excerpts or links.

- Constraints and assumptions.

- Required output shape.

- Evidence standard.

- Known stale-risk or unverified areas.

Context packages must also name sensitivity boundaries: private data, credentials, secrets, personal information, proprietary material, retention limits, and content that should not be sent to a provider or downstream agent. If sensitivity is unknown, mark it as unknown instead of assuming it is safe.

Avoid dumping large corpora into prompts without routing. A source-index cluster model is the better pattern: group source material, identify canonical candidates, and fetch details when needed.

# Staged agent workflow

For substantial work, use stages:

1. Ground the target artifact.

2. Gather source material.

3. Plan the edit or generation.

4. Draft the output.

5. Review against authority, evidence, and scope.

6. Repair gaps.

7. Verify final content.

8. Hand off with what is verified and what remains open.

Staged agent workflows are reviewable workflow patterns, not an automation system. A project that automates dispatch, scheduling, monitoring, enforcement, receipts, fallback, recovery, or notification does so within authority it has explicitly granted. Guide 07 may refer to Guide 05 pipeline stages as workflow context or execution surfaces, but it does not redefine pipeline-stage doctrine, stage handoff, pipeline outputs, or pipeline completion claims. Prompt and agent-workflow guidance must remain proportional to risk, reversibility, downstream authority, and automation effect.

# Working intent

An agent's work has an immediate purpose, such as exploring, investigating, designing, implementing, verifying, reviewing or correcting. An agent should infer that working intent from the authorized objective and context and conduct the work to suit it. The Working Modes Reference describes recognizable intents and the conduct that distinguishes them. No declaration, record or approval of a working mode is required, and working intent normally guides conduct without being named: an agent should not routinely announce its mode or changes of mode, produce transition records, ask permission to change approach inside existing scope, or treat mode vocabulary as evidence of compliance.

Working intent describes conduct. It is not an instruction-hierarchy level, a permission, a persona, a governed-work state, an execution result, a review verdict, an owner disposition or a readiness decision, and it does not override any higher authority in the instruction hierarchy. An agent that takes a critical-review stance is not thereby independent; independence is governed by Guide 09. Where intent is unclear in a way that would materially change what is done, and interaction is possible, ask a proportionate clarifying question or state the working assumption; do not ask about trivial choices.

# Generated-output rules

AI-generated outputs should carry a status:

- Raw generated: Not reviewed.

- Reviewed draft: Read and adjusted, but not authoritative.

- Accepted guidance: Reviewed, scoped, and promoted.

- Rejected: Not suitable for use.

- Evidence candidate: May support a claim only after verification.

Agent outputs, generated projections, reports, receipts, summaries, digests, graphs, status views, and checklist or validator outputs are drafts, recommendations, evidence, or advisory views unless accepted through the proper review and owner-disposition path. They remain subordinate to the canonical sources they describe or project. Provider, API, and model references are implementation context unless separately accepted through the proper authority path; this guide remains provider/session-neutral and does not define model-selection policy.

# Prompt-output review records

When generated material contributes to a canonical document, prompt card, persona card, test suite, summary, or handoff, keep a review record. The record should identify the prompt or agent used, context package, output status, reviewer, accepted changes, rejected or unverified claims, evidence references, and any follow-up checks. Generated material should not silently become canonical text without a recorded review decision.

# Provider and API references

Provider-specific references, model details, and API behaviour change over time. Mark them as stale-risk unless freshly verified from official sources. Portable guidance should describe principles and verification obligations, not freeze dated API facts into canonical rules.

# Review checklist

- Prompt or persona purpose is clear.

- Inputs and context package are defined.

- Output shape is specified.

- Evidence requirements are stated.

- Generated outputs are not treated as verified by default.

- Authority conflicts are resolved explicitly.

- Stale provider references are flagged.

- Handoff records what was actually verified.

# Related documents

- 02 - Documentation Governance Guide

- 04 - Specification and Contract Guide

- 05 - Processing Pipeline Guide

- 06 - Quality, Testing, and Evidence Guide

- Template Prompt Card

- Template Persona Card

- Template Handoff

# Source Traceability

Detailed source mapping and historical review records are retained privately. The substantive guidance and current Trial limitations are retained here.

# Promotion Coordination Status - 2026-05-11

Current status: Trial under the package-level promotion coordination plan in 00 - Master Guidance Index.

Remaining before Active promotion: observe trial use, confirm prompt-output review records, context sensitivity boundaries, persona-authority limits, and provider-reference freshness rules work in real AI-assisted workflows, and add row-level source IDs only where exact traceability is required for Active governance claims.
