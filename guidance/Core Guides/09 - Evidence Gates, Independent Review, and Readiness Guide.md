# 09 - Evidence Gates, Independent Review, and Readiness Guide

Status: Trial

Owner: Aberdebes

Canonical for: Human-readable evidence-gate, independent-review, bounded-readiness, correction, and decision-boundary guidance.

Purpose: Provide portable, proportional guidance for deciding whether evidence supports a defined claim or next action while preserving separate authority, review, owner, readiness, conformance, release, activation, and promotion decisions.

Scope: Applies to evidence gates, independent review, gate decisions, acceptance, rejection, return for correction, correction and recheck, owner disposition, readiness, closure and publication decisions, and the limits of generated and field-system evidence.

Non-scope: This guide does not define Guide 06 evidence taxonomy or environment-failure interpretation, Guide 08 work authorization or execution doctrine, Guide 07 prompt or agent doctrine, Guide 05 pipeline doctrine, Guide 04 specification and contract ownership, Guide 03 architecture boundaries, Guide 02 documentation governance, schemas or machine-readable gate records, state fields or state transitions, automation procedures or runtime behaviour, provider/session contracts, task runners, workflow engines, Templates, release implementation, or Active-promotion implementation.

Depends on: 02 - Documentation Governance Guide; 03 - Architecture Boundary Guide; 04 - Specification and Contract Guide; 05 - Processing Pipeline Guide; 06 - Quality, Testing, and Evidence Guide; 07 - Agent Workflow and Prompt Governance Guide; 08 - Governed Work, Delegation, and Execution Guide.

Evidence basis: Fresh Phase 20 Guide 09 source-basis and campaign-planning package, with historical Guide 09 material used only as partial source evidence. Historical Trial, Accepted, Approved, Activation, and Promotion labels are not current canonical authority.

Source abstraction status: Human-readable doctrine only. Generated outputs, field-system outputs, historical drafts, and advisory records remain evidence sources or subordinate views unless separately accepted through the applicable authority path.

Last reviewed: 2026-09-12; created as Trial: 2026-09-12

# Purpose

An evidence gate is a bounded decision point that evaluates whether available evidence is sufficient for a defined claim or next action. This guide keeps that decision useful without making the gate, its records, or its outputs broader than the authority and evidence actually support.

# Scope

Guide 09 covers human-readable decision boundaries for evidence gates, independent review, gate decisions, acceptance, rejection, return for correction, correction and recheck, owner disposition, readiness, closure, publication, and separate conformance, release, activation, and Active-promotion claims. It is proportional to risk, reversibility, downstream authority, external commitment, and automation effect.

# Evidence gates

Evidence gates evaluate whether the available evidence is sufficient for a stated claim or next action. The gate scope must identify the artifact, package, claim, decision authority, evidence basis, limitations, and intended next action.

An evidence gate does not create source authority, owner authority, readiness, release, activation, conformance, or Active promotion by itself. A gate result supports only the claim and next action that its authority and evidence basis cover.

Gate handling must preserve the distinction between evidence sufficiency, review, owner disposition, implementation authorization, readiness, conformance, release, activation, and promotion. A passing check is not automatically a passing gate, and a passing gate is not automatically a release or activation decision.

# Independent review

Independent review evaluates evidence, scope, boundaries, risks, limitations, and claim domains from a contextless source packet. The reviewer records what was inspected, what was not inspected, findings, limitations, and a bounded disposition.

Independent review does not replace owner disposition. A review may recommend owner review, identify correction, return the package, or identify a blocker; it does not grant owner authority unless the applicable governance explicitly assigns that authority.

Review records must remain durable and distinguish review verdict, correction status, owner disposition, readiness, conformance, release, activation, and Active promotion.

# Gate decisions

A gate decision records the decision for the defined evidence gate, its evidence basis, limitations, authority, scope, and next-action boundary. It must not silently expand the claim to unrelated artifacts, environments, lifecycle states, or downstream commitments.

Environment failures, mismatches, and unavailable evidence are interpreted under Guide 06 evidence and claim-limit doctrine. Guide 09 may govern how the gate handles that limitation, but it does not redefine Guide 06 evidence classes or failure meaning.

# Acceptance, rejection, and return for correction

Acceptance, rejection, and return for correction are distinct outcomes. Acceptance records that the bounded artifact, package, or claim was accepted by the applicable authority. Rejection records that it was not accepted. Return for correction records that specified defects or omissions must be addressed before the bounded decision can proceed.

Return for correction may be bounded or blocking depending on the defect class, authority, risk, and effect on the claim. It must not become an automatic hard stop when the defect is safely correctable within scope, and it must not be used to hide a substantive authority or dependency blocker.

# Correction and recheck

Correction and recheck preserve the original review and decision records. The correction record identifies the finding, change, affected scope, evidence basis, and re-evaluation result. A recheck does not erase the original review or convert an unresolved failure into a pass without evidence.

Where a correction changes source basis, scope, authority, dependencies, or material risk, the package must be re-evaluated at the appropriate decision boundary rather than treated as a clerical update.

# Owner disposition

Owner disposition records the owner’s decision on a bounded artifact, package, or claim. It does not automatically establish readiness, release, activation, conformance, or Active promotion.

Owner disposition must identify the accepted scope, exclusions, evidence limitations, unresolved items, and any separate authorization still required. Review acceptance and owner disposition remain separate records and claims.

# Readiness boundaries

Readiness is a bounded claim about whether a defined next action may proceed under stated conditions. Readiness is not implementation authorization, acceptance, conformance, release, activation, or Active promotion.

A readiness decision must identify the next action, prerequisites, conditions, blockers, evidence basis, expiry or invalidation conditions where relevant, and decision authority. Readiness must not be inferred merely from a passing validator, checklist, review verdict, owner disposition, or generated report.

# Conformance, release, activation, and Active promotion

Conformance, release, activation, and Active promotion are separate claims requiring their own explicit authority and supporting evidence. A gate decision or readiness decision does not establish any of them by implication.

Implementation completion does not establish conformance. Conformance does not authorize release or activation. Activation does not establish as-built closure. Active promotion requires explicit authorization and remains outside this Trial guide’s implementation scope.

# Closure and publication gates

Closure confirms that the bounded package has completed its required review, correction, disposition, validation, and publication records. Closure does not broaden the package’s authority or convert evidence/support records into doctrine.

Publication records should identify the committed scope, review and owner records, validation result, rollback basis, resulting status, and remaining deferred work. A publication gate does not authorize later campaigns or Template mutation without separate authorization.

# Generated-output, checklist, and validator limits

Validation output, checklist output, generated reports, summaries, projections, digests, status views, receipts, and advisory records are evidence/support only unless current canonical doctrine and owner authorization separately make a specific record authoritative.

No generated output or validator may replace source authority, independent review, owner disposition, readiness decision, conformance decision, release decision, activation authority, or Active-promotion authority.

# Field-system and advisory-record limits

Field systems may provide implementation evidence, observations, failures, receipts, reports, or projections. They are evidence sources, not Portable Guidance authority. Advisory records may inform a decision but do not become canonical doctrine by being repeated, generated, summarized, or displayed in a status view.

# Relationship to external implementations

Portable Guidance (PG) provides the human-readable gate, review, readiness, and decision doctrine. A project may build tools that assist in evaluating evidence or in implementing gates. Those tools are the project's own. A passing machine check, generated report, validator output, status view, or agent interpretation does not by itself confer authority, and a gate decision still requires the authority and evidence this guide describes. Automation may assist reviews and exercise expressly delegated decision authority, only within its authorised scope (Guide 00). Review independence, evidence sufficiency, owner disposition and promotion remain distinct requirements: delegation alone does not establish independence or fulfil evidential requirements, a reviewer does not become independent merely by appointment, and a passing check is not owner acceptance. No particular review provider, model family or tool is required.

# Relationship to Guides 02–08

- Guide 02 owns documentation governance, durable records, source authority, record preservation, generated documentation boundaries, and canonical document handling.
- Guide 03 owns architecture boundaries, mutation ownership, trust boundaries, concurrency, adapters, implementation separation, and architecture evidence limits.
- Guide 04 owns specification and contract boundaries, interface contracts, requirement semantics, ownership, and contract interpretation.
- Guide 05 owns pipeline stages, stage contracts, pipeline outputs, fallback, pipeline completion, and pipeline-output authority limits.
- Guide 06 owns evidence taxonomy, validation and test interpretation, claim domains, evidence limits, readiness/conformance/release separation, and environment-failure interpretation.
- Guide 07 owns agent workflow, prompt governance, instruction hierarchy, personas, provider/session neutrality, context packets as prompt/workflow artifacts, agent outputs, and agent execution versus review, acceptance, readiness, release, and promotion.
- Guide 08 owns governed work, work authorization, delegation, work packages, task manifests, handoffs, execution boundaries, receipts, closeout, interruption, and recovery.

Guide 09 coordinates decision boundaries across these guides without replacing their ownership.

# Relationship to Templates

Guide 09 may identify Template-relevant evidence, review, readiness, and decision concepts. It does not amend, create, or authorize Templates. The existing Templates keep their declared statuses. A new Template, or a substantive amendment to one, needs its own authority, and Templates remain optional documentation aids.

# Proportionality

Gate, review, correction, readiness, and publication controls should be proportional to risk, reversibility, downstream authority, external commitment, evidence uncertainty, and automation effect. Lightweight reversible work should not inherit high-risk bureaucracy without a reasoned basis; high-risk or externally consequential work should not use lightweight evidence as a substitute for its required decision authority.

# Non-scope

This guide does not define schemas or machine-readable gate records; state fields; gate, readiness, promotion, conformance, release, or activation state transitions; automation scheduling, dispatch, enforcement, fallback, or runtime behavior; provider/session contracts; model-selection policy; operation parity; tool adapters; task runners; workflow engines; Guide 05 pipeline stages or completion; Guide 06 evidence taxonomy; Guide 07 prompt/persona/provider doctrine; Guide 08 work/execution doctrine; Templates; release implementation; or Active-promotion rules.
