# 01 - Project Operating Doctrine

Status: Trial

Owner: Aberdebes

Canonical for: Project purpose, scope discipline, decision priorities, assumptions, constraints, and evidence expectations.

Purpose: Give any project a compact operating spine before architecture, specifications, tests, prompts, or implementation work begins.

Scope: Applies to software projects, automation projects, AI-assisted work, documentation systems, project-reconstruction efforts, and scientific, engineering, analytical and other investigative work.

Non-scope: This document does not define detailed architecture, interface contracts, test plans, or prompt libraries.

Depends on: 00 - Master Guidance Index; 02 - Documentation Governance Guide.

Evidence basis: Abstracted from independently developed planning, specification, architecture, quality, and AI-assisted workflow documents. Detailed source mapping is retained privately.

Source abstraction status: Planning and specification evidence only. Source documents are not implementation proof unless backed by verified code, tests, logs, or execution results.

Last reviewed: 2026-05-11; promoted to Trial: 2026-05-11

# Purpose

A project should begin by making its operating assumptions visible. Before choosing frameworks, writing code, generating prompts, or splitting work into tasks, the team should agree on what the project is for, what counts as success, what is deliberately out of scope, and what evidence will be accepted.

The doctrine is intentionally language-neutral. It should travel across projects and tools without depending on Python, JavaScript, Google Drive, a specific AI assistant, or a particular runtime.

# Operating principles

## Guidance and tools

Portable Guidance (PG) is human-readable guidance and needs no computational system to be applied. Choose the tools, representations and automation a piece of work actually benefits from, and no more: human-readable notes for documentation-only, exploratory or low-risk work; structured or machine-readable records where identity, validation, state or drift control demonstrably help; automation only for a bounded need that has been shown, within explicitly granted authority and proportionate oversight (Guide 00).

Do not adopt tools for completeness, popularity or future attraction. A project's own architecture, schemas and automation are project-local implementation, not PG.

1. State the project purpose before designing the system.

2. Separate durable goals from temporary implementation choices.

3. Treat scope boundaries as design controls, not paperwork.

4. Preserve uncertainty instead of hiding it inside confident prose.

5. Make decisions from evidence classes, not document volume.

6. Prefer small verifiable increments over large speculative rewrites.

7. Keep governance lightweight enough to use during real work.

# Project charter

Every project should maintain a short charter with these fields:

- Purpose: The user or organizational outcome the project exists to produce.

- Users: The people, systems, or agents that will use or depend on the result.

- Success criteria: Observable conditions that show the project is working.

- Non-goals: Outcomes the project explicitly will not pursue in the current phase.

- Constraints: Budget, time, privacy, runtime, dependency, legal, or operational limits.

- Evidence standard: The kind of proof required before a claim is accepted.

- Current lifecycle state: Draft, trial, active, deprecated, archived, or replaced.

# Scope discipline

PG-derived projects may produce field evidence, including successful patterns, failures, contradictions, limitations, and project-local mechanisms. Field evidence is evidence of the stated observation only; it is not Portable Guidance authority. A field pattern remains a candidate or trial result until it is abstracted, maturity-classified, independently reviewed, and owner-accepted through the applicable promotion process.

Before adopting a field-derived mechanism, identify its PG basis, current maturity, portability assumptions, failure evidence, and unresolved questions. Preserve negative patterns and stop when the proposed adoption would exceed the current project purpose, profile, or evidence standard.

Scope should be managed by explicit inclusion and exclusion. A feature belongs in scope only when it supports the current purpose, has an owner, has an evidence path, and does not silently require unresolved architecture or policy decisions.

Common scope risks:

- Treating a future roadmap item as an active requirement.

- Preserving every source-document idea instead of selecting a coherent subset.

- Letting examples become hidden requirements.

- Importing project-specific names into portable guidance without abstraction.

- Treating AI-generated suggestions as accepted decisions.

# Decision priorities

When project decisions conflict, use this order:

1. Safety, legality, privacy, and user trust.

2. Stated project purpose and active governance.

3. Verified evidence from implementation, tests, logs, or direct outputs.

4. Accepted specifications and interface contracts.

5. Maintainability, clarity, and operational simplicity.

6. Draft plans, prompts, generated summaries, and historical notes.

# Evidence expectations

Document completion, review acceptance, implementation authorization, conformance, readiness, activation, release, and Active promotion are separate claims requiring separate evidence. Passing or completing one does not establish the others.

A claim should carry its evidence class. Planning documents may justify a requirement or design option, but they do not prove the implementation exists. Generated tests may suggest coverage, but they do not prove behaviour until reviewed and run. Summaries may guide triage, but they should not replace source inspection where precision matters.

Minimum acceptable evidence by claim type:

- Project intent: Charter, decision record, or reviewed guidance.

- Architecture claim: Architecture guide, boundary map, or reviewed design note.

- Interface claim: Specification or contract with named inputs and outputs.

- Implementation claim: Code, release artifact, or direct execution result.

- Quality claim: Test result, review finding, log, or verified output.

- AI-output claim: Prompt, generated result, review note, and acceptance decision.

# Assumptions and open questions

Assumptions should be written down when they affect design, schedule, risk, privacy, or verification. Each assumption needs an owner, an expiry or review trigger, and a clear consequence if it turns out false.

Open questions should not block all work by default. Classify them as:

- Blocking: Work should not proceed until resolved.

- Design-affecting: Work may proceed in a reversible way.

- Verification-needed: A claim may be drafted but not promoted.

- Informational: Useful context, not a control point.

# Lifecycle states

Use these states consistently:

- Draft: Useful for review, not authoritative.

- Trial: Being applied in a limited setting.

- Active: Accepted for normal use.

- Deprecated: Still visible but no longer preferred.

- Archived: Retained for record only.

- Replaced: Superseded by a named document or artifact.

# Review checklist

Before project work is treated as governed, confirm:

- The purpose and non-goals are clear.

- The authority order is known.

- Evidence classes are defined.

- Scope boundaries are explicit.

- Assumptions and open questions are tracked.

- Current lifecycle state is stated.

- Project-specific details have not leaked into portable guidance unless clearly marked as examples.

# Related documents

- 00 - Master Guidance Index

- 02 - Documentation Governance Guide

- 03 - Architecture Boundary Guide

- 04 - Specification and Contract Guide

- 06 - Quality, Testing, and Evidence Guide

- Template Decision Record

- Template Specification

# Source Traceability

Detailed source mapping and historical review records are retained privately. The substantive guidance and current Trial limitations are retained here.

# Promotion Coordination Status - 2026-05-11

Current status: Trial under the package-level promotion coordination plan in 00 - Master Guidance Index.

Remaining before Active promotion: observe trial use, confirm doctrine/governance overlap remains useful, and add row-level source IDs only if exact traceability is required for Active governance claims.
