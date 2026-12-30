# 03 - Architecture Boundary Guide

Status: Trial

Owner: Aberdebes

Canonical for: Responsibility boundaries, orchestration, adapters, runtime layers, ownership, and change-boundary discipline.

Purpose: Help projects describe where responsibilities live before implementation details sprawl across unrelated modules, documents, or prompts.

Scope: Applies to software systems, workflow engines, pipelines, AI-assisted tools, UI/backend systems, and documentation-driven reconstruction work.

Non-scope: This guide does not prescribe a specific architecture style, framework, language, or runtime.

Depends on: 01 - Project Operating Doctrine; 04 - Specification and Contract Guide.

Evidence basis: Abstracted from independently developed planning, specification, architecture, quality, and AI-assisted workflow documents. Detailed source mapping is retained privately.

Source abstraction status: Planning/specification evidence only. Embedded code fragments and generated diagrams are not implementation proof unless separately verified.

Last reviewed: 2026-05-11; promoted to Trial: 2026-05-11

# Purpose

Architecture boundaries define what each part of a system is responsible for, what it must not own, and how it communicates with neighboring parts. Clear boundaries reduce accidental coupling, repeated logic, hidden state ownership, and fragile orchestration.

The source corpus repeatedly shows the same durable pattern: successful designs separate orchestration, domain processing, metadata/state, adapters, UI, persistence, logging, and tests.

# Source example rule

Portable Guidance (PG) is human-readable guidance. A project's own architecture, including any automation, machine-readable representation or tooling it chooses to build, is project-local implementation. That implementation is a system the project owns; it is not a component of PG and acquires no PG authority by applying PG guidance.

Project-local architecture choices, provider details, runtime mechanisms, and implementation patterns are evidence or adapter detail unless separately abstracted and accepted as portable guidance. Reuse, popularity, or apparent success does not make a field implementation authoritative PG.

Named source clusters in this guide are examples used to explain boundary risks. They do not become binding architecture patterns unless a project-specific architecture decision or active specification adopts them.

# Boundary principles

Architecture should select the smallest design that serves the current work path. Do not pull current work toward capability merely because it is available or attractive. A boundary claim must remain proportional to the project's purpose, authorization, and evidence.

1. Name the responsibility before naming the component.

2. Keep orchestration separate from domain work.

3. Keep adapters thin and replaceable.

4. Give state one clear owner.

5. Make lifecycle transitions explicit.

6. Treat concurrency as an architecture concern, not a local optimization.

7. Use contracts to cross boundaries.

8. Test each boundary separately before relying on end-to-end behaviour.

# Common architectural layers

- Interface layer: CLI, UI, API, document, or agent entry points.

- Orchestration layer: Coordinates order, lifecycle, readiness, retries, and shutdown.

- Domain layer: Performs the project-specific transformation or decision work.

- Adapter layer: Connects external APIs, file systems, models, databases, or services.

- State and metadata layer: Owns durable identifiers, statuses, audit data, and persistence state.

- Pipeline layer: Performs staged intake, validation, parsing, transformation, formatting, and output.

- Observability layer: Logs, events, metrics, traces, errors, and review artifacts.

- Test layer: Verifies units, contracts, integrations, behaviours, and evidence handoff.

# Ownership rules

Each component should have exactly one primary ownership statement:

- Owns: The data, decisions, and behaviours the component controls.

- Receives: Inputs it can trust only after validation.

- Emits: Outputs, events, records, or side effects it is allowed to produce.

- Must not own: Responsibilities intentionally assigned elsewhere.

- Contract boundary: The interface or schema used to communicate.

# State ownership

Distinguish authoritative records and state from generated projections, graphs, reports, receipts, digests, dashboards, and status views. These generated surfaces may support evidence or navigation, but remain subordinate to an identified authoritative source and cannot independently authorize work, mutate canonical state, or become canonical through convenience. Record source identity and freshness or drift limits where a projection materially informs a decision.

State should not be duplicated across components without a declared synchronization rule. Prior architecture planning highlights a recurring risk: node state, metadata state, queues, and lifecycle flags can become competing truth sources unless one layer owns canonical state and other layers observe or request changes through contracts.

A boundary review should ask:

- Which layer owns canonical identity?

- Which layer owns current status?

- Which layer owns persistence snapshots?

- Which layer owns retry counts and failure states?

- Which layer may mutate state directly?

- Which updates must be queued, transactional, or immediately consistent?

# Lifecycle-state ownership

Every architecture review should name which layer owns lifecycle states such as created, ready, running, paused, failed, cancelled, complete, archived, and removed from discovery. Orchestration may coordinate transitions, but the canonical state owner must be explicit. Other layers should request or observe lifecycle changes through a contract rather than mutating status directly.

# Orchestration boundaries

Orchestration is the control plane. It should decide sequencing, readiness, lifecycle state, retries, cancellation, save/load safety, and shutdown. It should not contain domain parsing, formatting, API-specific details, or UI rendering logic.

If orchestration is implicit, make it explicit through one of these forms:

- A coordinator component.

- A state machine inside the main manager.

- An event bus with defined event order.

- A pipeline runner with stage contracts.

# Adapter boundaries

Adapters translate between the project and external systems. They should expose project-shaped operations and hide provider-specific details. Adapter contracts should name error modes, timeout behaviour, retry policy, data limits, privacy constraints, and stale-reference risks.

# Pipeline boundaries

Pipeline-heavy systems should define stages such as intake, validation, preprocessing, parsing, transformation, formatting, compilation, output, logging, and review. Each stage needs input, output, failure, evidence, and bypass rules. Earlier file- and content-processing plans both point toward modular stages rather than one large report-generation block.

# UI/backend boundaries

For visual or node-based systems, the UI should not silently become the backend state owner. A visual node may represent a backend node, but identifiers, execution state, persistence state, and graph validation need a declared backend contract. Invalid visual edges should not mutate backend graph state.

# Boundary smells

- A documented, generated, diagrammed, scripted, or named mechanism is treated as architectural control without a real caller, chokepoint, decision effect, enforcement path, evidence path, and rollback or disable path.

- A projection, receipt, report, graph, digest, or status view is treated as authoritative instead of its canonical source.

- Anticipated future capability attracts current work beyond its authorized scope or proportionality.

- A component both schedules work and performs all work.

- A UI object is the only source of backend identity.

- A node, stage, or adapter writes directly to shared metadata without a contract.

- Save/load reads state while update queues are still pending.

- Retry logic is duplicated across many components.

- Prompts or generated summaries contain operational rules not captured in active guidance.

- Diagrams show relationships that no specification or code contract supports.

# Boundary-map checklist

Before treating a mechanism as a control, identify its caller, chokepoint, authority source, decision effect, failure mode, evidence path, and rollback or disable path. If these cannot be identified, classify the mechanism as an unverified design claim, field evidence, or advisory projection rather than established control.

For each major component or layer, record: owner, owns, must not own, receives, emits, contract boundary, lifecycle states, state owner, failure modes, tests, and evidence handoff. Keep the map short enough to review; move detailed schemas and stage rules into the relevant contract templates.

# Review questions

- What are the major layers?

- What does each layer own?

- Where are boundaries crossed?

- What contract governs each crossing?

- Where can state diverge?

- What lifecycle events exist?

- What happens on failure, retry, cancellation, and shutdown?

- Which claims are architecture evidence and which are implementation evidence?

# Related documents

- 01 - Project Operating Doctrine

- 04 - Specification and Contract Guide

- 05 - Processing Pipeline Guide

- 06 - Quality, Testing, and Evidence Guide

- Template Interface Contract

- Template Pipeline Stage Contract

# Source Traceability

Detailed source mapping and historical review records are retained privately. The substantive guidance and current Trial limitations are retained here.

# Promotion Coordination Status - 2026-05-11

Current status: Trial under the package-level promotion coordination plan in 00 - Master Guidance Index.

Remaining before Active promotion: observe trial use, confirm boundary-map and lifecycle-state ownership language works in real architecture reviews, and add row-level source IDs only where exact traceability is required for Active architecture-boundary claims.
