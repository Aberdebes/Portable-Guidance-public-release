# 08 - Governed Work, Delegation, and Execution Guide

Status: Trial

Owner: Aberdebes

Canonical for: Governed work, bounded work authorization, delegation, execution boundaries, handoffs, interruption and recovery, closeout, and execution receipts.

Purpose: Provide portable, proportional guidance for work that requires explicit scope, authority, boundaries, evidence, handoff, or disposition.

Scope: Applies to human work, delegated work, agent-assisted work, and conceptual automated work where activity may affect durable records, implementation, downstream decisions, or external commitments.

Non-scope: This guide does not define schemas, automation procedures or runtime behaviour, state-bearing fields or state transitions, provider/session contracts, task runners, workflow engines, prompt-engineering rules, Guide 05 pipeline doctrine, Guide 06 evidence taxonomy, Guide 07 prompt/agent doctrine, Guide 09 gates, Templates, or Active-promotion rules.

Depends on: 02 - Documentation Governance Guide; 03 - Architecture Boundary Guide; 04 - Specification and Contract Guide; 05 - Processing Pipeline Guide; 06 - Quality, Testing, and Evidence Guide; 07 - Agent Workflow and Prompt Governance Guide.

Evidence basis: Fresh Phase 17 Guide 08 source-basis and campaign-planning package, with historical Guide 08 material used only as partial source evidence. Historical Trial, Accepted, Approved, and Promotion labels are not current canonical authority.

Source abstraction status: Human-readable doctrine only. Project-local systems, generated outputs, historical drafts, and advisory records remain evidence sources or subordinate views unless separately accepted through the applicable authority path.

Last reviewed: 2026-09-12; created as Trial: 2026-09-12

# Purpose

Governed work is work that requires explicit scope, authority, boundaries, evidence, handoff, or disposition because its results may affect project state, doctrine, implementation, downstream decisions, or external commitments. This guide provides a proportional Portable Guidance layer for framing and carrying out that work.

Use the smallest control set that can defend the intended decision and protect the affected system, information, or artifact. Low-risk, reversible, non-durable activity may use a compact record. More formal work framing is appropriate when work is material, delegated, multi-step, irreversible, security-sensitive, evidence-dependent, cross-domain, externally constrained, or likely to outlive one session.

# Scope

This guide covers work authorization, delegation, work packages, task-manifest framing, bounded context and handoff artifacts, execution boundaries, interruption and recovery, closeout, execution receipts, delegated-work evidence, and proportionality.

It applies to human work and agent-assisted work without transferring authority to the actor. It may describe conceptual automated work boundaries, but it does not define an automation runtime or implementation mechanism.

# Governed work

Governed work should identify, as appropriate:

- the intended objective and decision effect;

- the authority source and accountable owner;

- included and excluded scope;

- affected artifacts, systems, records, or commitments;

- constraints, prohibited actions, dependencies, and stop conditions;

- expected outputs, evidence, handoff, and closeout;

- failure, interruption, recovery, escalation, or rollback expectations.

These are guidance concerns, not a mandatory machine record. The required level of detail is proportional to risk, reversibility, downstream authority, and automation effect.

# Work authorization

Work authorization defines what may be attempted within a bounded scope. It does not itself establish completion, acceptance, readiness, activation, conformance, release, or Active promotion.

Apply the shared authorization and contract semantics from Guide 04. Authorization should identify the activity, scope, permitted resources or mutation surfaces, constraints, prohibited actions, time or validity boundary where relevant, and escalation path for newly discovered work.

A work package or task manifest must not be treated as permission to make unrelated decisions, bypass architecture or custody controls, pass an evidence gate, or perform merge, release, activation, decommissioning, or destructive rollback unless a separate authority path explicitly grants that power.

Authorization may be withdrawn, narrowed, paused, or allowed to expire. A newly discovered objective requires a new or amended authority decision; execution must not silently expand the original scope.

# Delegation

Delegation assigns bounded work to a person, agent, process, or system without transferring source authority, owner authority, or review obligations.

Delegated work should preserve:

- the source basis and authority ceiling;

- the objective, included scope, exclusions, and constraints;

- expected outputs and evidence;

- handoff, escalation, and stop conditions;

- applicable review and owner-disposition requirements.

One actor may hold several operational roles for low-risk work, but combined roles and reduced independence must be visible. Performing delegated work does not authorize self-approval or replace an independent review where one is required.

# Work packages and task manifests

Work packages and task manifests are optional planning and execution artifacts. They can frame objective, authority, scope, roles, inputs, outputs, checks, evidence, handoff, and closeout expectations in human-readable guidance.

They are not authority merely because they exist, are named, are stored in a status file, or are generated by a tool. A project may represent them in its own tools, but a representation does not make them authority. This guide does not define schemas, packages, fields, records, or state transitions.

Guide 07 owns prompt, agent, persona, instruction-hierarchy, and provider-neutral workflow governance. A task manifest or context artifact used in agent work must not create duplicate generic authority with Guide 07.

# Context packets and handoffs

Context packets support bounded execution and handoff. They may identify source references, baseline, included and excluded context, freshness or limitations, sensitivity, receiver, and the decision or task for which the context was prepared.

Context packets do not make their contents authoritative beyond the cited source authority. A summary, projection, digest, report, or agent interpretation inside a packet remains subordinate to the source record.

Handoffs should state what was assigned or transferred, what was actually completed or verified, what remains open, what evidence is available, what limitations apply, and what the receiver is expected to do. Handoff does not equal acceptance or owner disposition.

# Execution boundaries

Execution is the performance of authorized work within scope. Execution does not equal acceptance, owner disposition, readiness, activation, conformance, release, or Active promotion.

Human execution may use local tools, records, or project systems. Agent-assisted execution remains subject to the same source authority, review, owner-disposition, and claim-boundary requirements as human work.

Automated execution such as scheduling, dispatch, enforcement, monitoring, fallback, recovery or notification is a project's own implementation, and it is work authorization like any other. It acts only within explicitly granted authority, through arrangements subject to oversight, accountability and control proportionate to the action and its consequences (Guide 00). A project may use third-party or provider-managed automation without owning or inspecting its internals, but should understand its relevant limitations, behaviour and controls in proportion to what it can do. Work packages, task manifests, context packets and execution receipts are not authority for automation by themselves.

Project-local orchestration systems, scripts, adapters, dashboards, queues, and work-management tools are implementation evidence or adapter detail, not Portable Guidance authority.

# Execution receipts and closeout

Execution receipts record what was done, observed, produced, skipped, changed, or blocked. A receipt may identify the assigned activity, actor or executor, relevant baseline, result, evidence, limitations, unresolved conditions, and handoff.

Receipts are evidence. They do not establish acceptance, owner disposition, readiness, activation, conformance, release, or promotion.

Work closeout records completion or stopping of assigned activity. Closeout should reconcile scope, actual work, outputs, evidence, limitations, unresolved work, handoff, and recovery or rollback needs where applicable. Closeout does not necessarily mean that the output is accepted or ready.

# Interruption and recovery

Interruption and recovery should preserve the authorized scope, baseline, evidence, handoff, and restart context. Recovery begins by inspecting actual current state rather than assuming that an interrupted record is complete.

Before resuming, reconcile recorded information with the current workspace, artifacts, dependencies, and unexpected changes. Duplicate or conflicting work must be routed through the applicable authority and integration path. Recovery must not silently expand scope or turn an incomplete receipt into an acceptance claim.

# Working intent and changes of approach

Work is carried out with a working intent (see the Working Modes Reference). Ordinary changes of approach inside authorized work, such as investigating a fault found during implementation or correcting a defect found during verification, need no new authorization, record or approval, and should not be formalized beyond what the work's risk warrants, provided the change stays within the authorized scope.

A change of approach is a governance matter when it would materially change matters such as the authorized objective, permitted mutation scope, expected deliverables, evidence requirements, acceptance criteria, material risks, external commitments, or review or decision authority. The newly discovered objective then follows the authorization rules in this guide, and the decision goes to the authority that owns it (Guide 09 where an evidence gate, independent review or owner disposition applies).

Working intent alone never grants permission. Whether an investigation may lead to remediation, or a review to correction of the reviewed material, depends on the authorized scope and any independence requirement, not on the mode. A finding outside the authorized scope is preserved and reported rather than silently pursued.

An urgent finding, a material risk or a consequential blocker is communicated when it becomes relevant to an authorized decision, not held back for closeout. Communicating it grants no authority to act on it, and it does not by itself require stopping: safe work within existing authority may continue, and the affected activity is suspended when its risk warrants, not merely because the working intent has changed. Checks after a correction follow the actual impact, cost and risk; rerunning a small, inexpensive complete check can be more proportionate than selecting a subset, and expensive evidence is not repeated without an affected claim or dependency.

# Human, agent-assisted, and automated work boundaries

The same authority and claim limits apply whether work is performed by a human, an agent, a process, or a system. The actor may produce work, evidence, drafts, recommendations, or receipts; the actor does not thereby gain source authority, owner authority, review authority, or promotion authority.

Agent workflow, prompt, persona, instruction hierarchy, provider/session neutrality, and agent-output governance remain with Guide 07. Pipeline stage and pipeline-completion semantics remain with Guide 05. Evidence interpretation and claim-domain separation remain with Guide 06.

# Relationship to external implementations

PG is human-readable doctrine and guidance for governed work, delegation, execution, handoff, receipt, closeout, and work authorization. It is usable without any tooling, and it does not itself execute, dispatch or enforce anything.

A project may build its own tools for these purposes. Those tools are the project's implementation and hold no PG authority. Authority for automated execution is addressed under automated execution above and in Guide 00.

This guide does not define schemas, automation procedures, runtime behaviour, dispatch rules, scheduling rules, state-bearing fields, work-state transitions, provider/session contracts, tool adapters, task runners, or workflow engines.

# Relationship to Guides 02–07

- Guide 02 remains canonical for documentation governance, durable records, source authority, record preservation, and generated-document boundaries.

- Guide 03 remains canonical for architecture boundaries, mutation ownership, trust boundaries, concurrency, adapters, and implementation separation.

- Guide 04 remains canonical for specification and contract boundaries, authorization semantics, interface contracts, ownership, and contract interpretation.

- Guide 05 remains canonical for pipeline stages, stage contracts, pipeline outputs, fallback, pipeline completion, and pipeline-output authority limits. This guide must not redefine those concepts.

- Guide 06 remains canonical for evidence taxonomy, validation and test interpretation, claim domains, evidence limits, readiness/conformance/release separation, and environment-failure interpretation. This guide must not redefine those concepts.

- Guide 07 remains canonical for agent workflow, prompt governance, instruction hierarchy, personas, provider/session neutrality, context packets as prompt/workflow artifacts, agent outputs, and agent execution versus review, acceptance, readiness, release, and promotion. This guide must not redefine those concepts.

# Relationship to Guide 09

Guide 08 owns governed work, delegation, execution, work authorization, work packages, task-manifest framing, handoffs, receipts, closeout, interruption, and recovery boundaries.

Guide 09 owns evidence gates, independent review, readiness gates, gate decisions, acceptance/rejection/return-for-correction handling, conformance, release, activation, and Active-promotion decision boundaries.

Guide 08 may route work to an applicable Guide 09 gate, but it must not define Guide 09 lifecycle values, gate criteria, readiness rules, conformance rules, release decisions, activation decisions, or promotion decisions. Work authorization and work completion are not substitutes for those claims.

# Relationship to Templates

Guide 08 may identify concepts that future work-package, task, context, handoff, or receipt Templates could represent. It does not create, amend, normalize, or authorize Templates.

The existing Templates keep their declared statuses. A new Template, or a substantive amendment to one, needs its own authority. A Template remains a documentation aid and does not override this guide or become a schema or automation procedure by being used repeatedly.

# Validation, review, and owner disposition boundaries

Validation supports only the specific validation claim it checks. Independent review supports the reviewed scope. Owner disposition is the authority decision for the scoped package or claim. None of these automatically establishes implementation authorization, readiness, activation, conformance, release, or Active promotion.

Completion of assigned work, a passing check, an execution receipt, a generated report, a projection, a summary, a checklist, or a status view is not by itself acceptance or owner disposition. Generated outputs, field-system results, and advisory records remain subordinate evidence or support unless accepted through the applicable authority path.

# Proportionality

Work controls should be proportional to risk, reversibility, downstream authority, evidence dependence, delegation, and automation effect. A low-risk reversible activity should not inherit a material-work package solely because a named form or system exists. High-risk, irreversible, delegated, externally constrained, or automation-affecting work may require stronger scope, evidence, handoff, recovery, and review discipline.

Proportionality does not permit bypassing a separately required authority, evidence, safety, privacy, architecture, contract, review, or release boundary.

# Non-scope

This guide does not define:

- schemas, minimum-package requirements, state fields, machine records, or state transitions that a project defines;

- automation procedures, runtime behaviour, scheduling, dispatch, enforcement, fallback automation, or notification implementation;

- provider/session contracts, model-selection policy, tool-adapter contracts, operation parity, task runners, workflow engines, or project-specific mechanisms;

- prompt-engineering, personas, instruction hierarchy, provider references, or agent-workflow governance owned by Guide 07;

- pipeline stages, stage contracts, pipeline outputs, fallback, or pipeline completion owned by Guide 05;

- evidence taxonomy, claim-domain taxonomy, readiness, conformance, release, activation, or promotion doctrine owned by Guide 06 or Guide 09;

- Template wording, Template authorization, or Active-promotion rules.

Historical Guide 08/09 drafts, Template Pack records, field systems, generated outputs, reports, receipts, summaries, digests, projections, status views, checklist outputs, validator outputs, and advisory records remain source evidence or subordinate views. They do not override current canonical authority.
