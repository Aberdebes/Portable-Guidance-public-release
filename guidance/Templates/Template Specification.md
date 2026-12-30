# Template Specification

Status: Trial template

Owner: Aberdebes

Canonical for: Project, feature, component, or document specifications.

Use when: Work needs a testable statement of purpose, scope, behaviour, constraints, and evidence before build or review.

Related guidance: Project Operating Doctrine; Architecture Boundary Guide; Specification and Contract Guide; Quality, Testing, and Evidence Guide.

Specification title

[Name]

Status

Draft / Review / Active / Superseded / Archived

Owner

[Owner]

Purpose

[What this specification exists to define and why it matters.]

Scope

In scope:

- [Item]

- [Item]

Out of scope:

- [Item]

- [Item]

Users or consumers

- [Person, role, component, system, agent, or downstream process]

Requirements

P0 requirements:

- [Must-have requirement]

- [Must-have requirement]

P1 requirements:

- [Important requirement]

- [Important requirement]

Deferred requirements:

- [Future or optional requirement]

Non-functional requirements

- Reliability: [Expectation]

- Performance: [Expectation]

- Security and privacy: [Expectation]

- Maintainability: [Expectation]

- Observability: [Expectation]

- Accessibility or usability: [Expectation]

Architecture and boundaries

[Name major components, layers, ownership boundaries, and contracts.]

Inputs

- Input: [Name]

- Source: [Where it comes from]

- Validation: [Rules]

- Failure behaviour: [What happens when invalid]

Outputs

- Output: [Name]

- Format: [Shape or schema]

- Consumer: [Who uses it]

- Evidence: [How output is verified]

Assumptions

- [Assumption and review trigger]

Risks

- [Risk, impact, mitigation]

Evidence and verification plan

- Required evidence: [Review, test, log, implementation output, etc.]

- Test coverage: [Unit, contract, integration, manual, generated-test review]

- Raw evidence location: [Where output will be stored or linked]

- Acceptance criteria: [Observable completion rules]

Open questions

- [Question]

- [Question]

Change history

- [YYYY-MM-DD] Created: [short note]

# Promotion Controls

Version

[Version]

Requirement traceability

- Requirement ID convention: [e.g. SPEC-001]

- Test/evidence mapping: [Where requirement-to-evidence mapping is recorded]

Evidence classes

- Review evidence: [linked label]

- Test evidence: [linked label]

- Implementation evidence: [linked label]

- Generated evidence: [linked label or not applicable]

Promotion readiness

- Lifecycle state supported by evidence: Draft / Review / Trial / Active

- Reviewer: [Name]

- Review date: [YYYY-MM-DD]

- Review disposition: Accepted / revised / rejected / evidence candidate

Trial Promotion Update - 2026-05-11

Disposition: Promoted from Review-ready to Trial template.

Reason: The previous blockers for requirement traceability, versioning, and evidence-class separation have been remediated through Promotion Controls. The template is now sufficient for trial use in real project, feature, component, or document specifications.

Trial validation focus:

- Scope and non-scope are clear enough to prevent expansion drift.

- P0, P1, and deferred requirements are interpreted consistently or linked to a project priority model.

- Requirement IDs map cleanly to tests, evidence, decisions, or implementation artifacts.

- Inputs, outputs, acceptance criteria, assumptions, and risks are specific enough for review.

- Evidence classes distinguish review, test, implementation, and generated evidence.

- Version and change-review handling prevent stale specifications from remaining silently authoritative.

Active promotion blocker: Trial observations are required before this template can become Active.

# Promotion Coordination Status - 2026-05-11

Current status: Trial template under the package-level promotion coordination plan in 00 - Master Guidance Index.

Remaining before Active promotion: collect Trial observations from real specifications; confirm priority handling, requirement traceability, acceptance criteria, evidence mapping, and change control work without additional explanation.
