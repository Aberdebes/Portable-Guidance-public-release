# 04 - Specification and Contract Guide

Status: Trial

Owner: Aberdebes

Canonical for: Interface contracts, command contracts, schema contracts, stage contracts, input/output rules, and change triggers.

Purpose: Turn intentions into testable agreements before implementation or AI-assisted generation begins.

Scope: Applies to APIs, commands, modules, pipeline stages, workflow nodes, prompts, templates, documents, files, and handoffs.

Non-scope: This guide does not replace legal contracts or project-specific specifications.

Depends on: 01 - Project Operating Doctrine; 03 - Architecture Boundary Guide.

Evidence basis: Abstracted from independently developed planning, specification, architecture, quality, and AI-assisted workflow documents. Detailed source mapping is retained privately.

Source abstraction status: Planning/specification evidence only. Contract claims become active only after review and acceptance.

Last reviewed: 2026-05-11; promoted to Trial: 2026-05-11

# Purpose

A specification says what should be true. A contract says what each side can rely on. Good projects use both: specifications define intent, while contracts define the boundary where inputs, outputs, errors, ownership, and evidence become testable.

Contracts are not only for APIs. A prompt can have a contract. A pipeline stage can have a contract. A document template can have a contract. A handoff can have a contract.

# Specification-to-contract rule

A specification defines intended behavior, constraints, acceptance evidence, and open questions. A contract defines a reliance boundary between producer and consumer: what is accepted, what is emitted, what may fail, what must be versioned, and what evidence proves the boundary still holds. A specification may contain contracts, but contract fields should be extracted into the relevant template when another component, person, agent, or document depends on them.

## Contract authority

Guidance contracts and project contracts are different things.

- A PG contract is a human-readable obligation, limit, acceptance rule, review criterion, or operating expectation. It is usable without any tooling.

- A project may express its own contracts as schemas, validation checks, machine-readable records or controlled state. Those are the project's implementation. Machine-readable validity does not by itself establish readiness, activation, conformance, acceptance, or promotion.

- A project that automates work does so within explicitly granted authority and proportionate oversight (Guide 00).

- A project-local interface, adapter, route, command, manifest, status file, or schema is implementation evidence unless it has been separately generalized and accepted as Portable Guidance. Its existence or reuse does not make it PG authority.

# Specification principles

1. Specify behaviour before implementation detail.

2. Name inputs, outputs, constraints, and failure modes.

3. Separate required behaviour from examples.

4. Mark assumptions and unresolved questions.

5. Define what evidence will verify the specification.

6. Update specifications when contracts change.

7. Do not let generated code or prompts become the only specification.

# Contract types

- Interface contract: How two components, services, modules, or agents communicate.

- Command contract: Inputs, flags, outputs, exit codes, side effects, and logs for a command.

- Schema contract: Field names, types, required/optional status, versioning, and validation rules.

- Pipeline stage contract: Stage purpose, accepted input, emitted output, errors, bypass rules, and evidence.

- Prompt contract: Role, task, inputs, constraints, output format, refusal or uncertainty behaviour, and review standard.

- Document contract: Required sections, lifecycle state, evidence basis, authority, and review checklist.

- Handoff contract: What has been done, what is verified, what remains open, and how the next actor should proceed.

# Contract type routing

Use this guide for shared contract rules. Use the template or companion guide when a contract needs operational detail:

- Specification: Template Specification.

- Interface or service boundary: Template Interface Contract.

- Pipeline stage: Template Pipeline Stage Contract and 05 - Processing Pipeline Guide.

- Prompt or agent interaction: Template Prompt Card and 07 - Agent Workflow and Prompt Governance Guide.

- Document authority, lifecycle, or evidence status: 02 - Documentation Governance Guide.

- Quality evidence: Template Test Evidence Report and 06 - Quality, Testing, and Evidence Guide.

- Handoff between people, agents, or sessions: Template Handoff.

## Interface boundary test

A named interface, adapter, route, command, manifest, generated view, or schema is not a contract merely because it exists or is reused. Before treating an interface as a contract, identify:

- authority source and owner;
- caller or consumer and producer or provider;
- expected input and expected output;
- preconditions, postconditions, and side effects;
- validation evidence and validation path;
- failure mode and recovery or refusal behavior;
- rollback, disable, or revocation path.

If these commitments cannot be identified, keep the item as a project-local implementation detail, draft specification, or advisory projection rather than Portable Guidance authority.

# Minimum contract fields

Every reusable contract should include:

- Name and version.

- Purpose.

- Owner.

- Consumers.

- Inputs.

- Outputs.

- Preconditions.

- Postconditions.

- Failure modes.

- Side effects.

- Evidence requirement.

- Change triggers.

- Open questions.

## Contract claim and projection limits

Contract review acceptance, implementation authorization, conformance, readiness, activation, release, and Active promotion are separate claims. A validated contract does not establish any of the later claims by itself.

Generated contract projections, diagrams, summaries, status files, receipts, reports, and digests are subordinate views or evidence. They remain tied to the canonical source and cannot replace or override it.

Apply the smallest sufficient contract form. Do not require machine-readable or automated contracts where human-readable guidance is sufficient.

# Input and output rules

Inputs should be validated at the boundary where they enter the system. Outputs should be shaped for the next consumer, not just for the convenience of the current component.

For each input, define:

- Required or optional status.

- Type, shape, or schema.

- Valid range or allowed values.

- Default behaviour.

- Sanitization or privacy handling.

- Rejection behaviour.

For each output, define:

- Format and schema.

- Completion criteria.

- Error representation.

- Persistence or retention behaviour.

- Evidence or audit record.

- Downstream compatibility expectations.

# Change triggers

A contract must be reviewed when:

- A boundary moves between components.

- A field is added, removed, renamed, or retyped.

- A lifecycle state changes meaning.

- A failure mode is discovered or removed.

- A prompt or model changes expected output shape.

- A provider API, library, or external dependency changes.

- Tests reveal behaviour that contradicts the contract.

# Provider/API freshness rule

When a contract depends on a provider API, library, model, platform, legal rule, pricing model, or external dependency, current facts must be reverified against an authoritative source before the contract is used for implementation or Active governance. Treat provider-specific details in source planning documents as historical context unless they are freshly confirmed.

Provider/session contracts, runtime bindings, tool-adapter implementation contracts, operation-parity contracts, and state-bearing field definitions are outside the scope of this guide; a project defines them for itself where it needs them. This guide states contract-governance principles; it does not define a schema, an automation procedure or runtime, a provider contract, or a product-specific interface specification.

# Versioning

Use explicit versions for contracts that cross durable boundaries. Saved workflows, schemas, node definitions, public APIs, prompt cards, and handoff templates should carry version information. A version should answer: what changed, whether old consumers still work, and what migration or review is required.

# AI-assisted specification

AI-generated specifications are draft material until reviewed. They can accelerate coverage and reveal missing cases, but they should not silently become accepted behaviour. A prompt-derived contract must show its prompt/source context, review status, and evidence requirement.

# Contract review checklist

- Purpose and consumer are clear.

- Inputs and outputs are explicit.

- Preconditions and postconditions are testable.

- Failure modes are named.

- Side effects are declared.

- Evidence requirement is realistic.

- Versioning and change triggers are defined.

- Assumptions and open questions are visible.

- Generated material is marked as generated until reviewed.

# Related documents

- 03 - Architecture Boundary Guide

- 05 - Processing Pipeline Guide

- 06 - Quality, Testing, and Evidence Guide

- 07 - Agent Workflow and Prompt Governance Guide

- Template Specification

- Template Interface Contract

- Template Pipeline Stage Contract

- Template Prompt Card

- Template Handoff

# Source Traceability

Detailed source mapping and historical review records are retained privately. The substantive guidance and current Trial limitations are retained here.

# Promotion Coordination Status - 2026-05-11

Current status: Trial under the package-level promotion coordination plan in 00 - Master Guidance Index.

Remaining before Active promotion: observe trial use, confirm contract type routing and provider/API freshness language work in real specification reviews, and add row-level source IDs only where exact traceability is required for Active contract-governance claims.
