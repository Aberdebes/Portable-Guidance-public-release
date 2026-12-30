# Template Interface Contract

Status: Trial template

Owner: Aberdebes

Canonical for: Contracts between components, modules, services, agents, documents, or external systems.

Use when: Two sides need a stable agreement about inputs, outputs, errors, side effects, or evidence.

Related guidance: Architecture Boundary Guide; Specification and Contract Guide; Quality, Testing, and Evidence Guide.

Contract name

[Name]

Version

[Version]

Status

Draft / Review / Active / Superseded / Deprecated

Owner

[Owner]

Providers and consumers

- Provider: [Component, service, team, or agent]

- Consumer: [Component, service, team, or agent]

Purpose

[What boundary this contract governs.]

Authority and lifecycle

- Authority level: [Project active / draft / advisory / generated]

- Review cadence: [When reviewed]

- Change approval: [Who approves changes]

Inputs

- Name: [Input]

- Required: Yes / No

- Type or schema: [Shape]

- Validation: [Rules]

- Privacy or sensitivity: [Handling]

- Default: [If any]

Outputs

- Name: [Output]

- Type or schema: [Shape]

- Completion rule: [What makes it complete]

- Consumer obligation: [What downstream may assume]

Preconditions

- [Condition required before call or handoff]

Postconditions

- [Condition true after successful completion]

Failure modes

- Error: [Name]

- Trigger: [Cause]

- Representation: [Exception, status, record, message, etc.]

- Recovery: [Retry, stop, skip, fallback, escalate]

Side effects

- [Files written, records updated, state changed, external calls, logs emitted]

Observability and evidence

- Logs or events: [Required fields]

- Test evidence: [Required checks]

- Raw output: [Where captured]

- Review evidence: [Who reviews and how]

Versioning and compatibility

- Breaking-change triggers: [List]

- Backward-compatibility rule: [Rule]

- Migration notes: [If needed]

Open questions

- [Question]

Change history

- [YYYY-MM-DD] Created: [short note]

# Promotion Controls

Interaction mode

Synchronous / asynchronous / queued / manual / hybrid

Compatibility and deprecation

- Backward-compatible with: [Versions or consumers]

- Deprecated fields or behaviours: [List]

- Migration requirement: [None / required / deferred]

Repeatable blocks

Repeat inputs, outputs, and failure modes for each distinct boundary case.

Evidence links

- Raw evidence: [linked label]

- Contract test evidence: [linked label]

- Review evidence: [linked label]

Trial Promotion Update - 2026-05-11

Disposition: Promoted from Review-ready to Trial template.

Reason: The previous blockers for interaction mode, repeatable boundary cases, compatibility, deprecation, and evidence links have been remediated through Promotion Controls. The template is now sufficient for trial use in component, service, agent, document, external-system, or manual handoff contracts.

Trial validation focus:

- Provider and consumer responsibilities are unambiguous.

- Interaction mode is explicit and affects failure/retry expectations.

- Inputs, outputs, and failure modes can be repeated without making the contract hard to scan.

- Compatibility, deprecation, migration, and breaking-change controls are usable by real consumers.

- Privacy/sensitivity, side effects, observability, and evidence links are recorded where relevant.

- Contract changes trigger review before downstream consumers break.

Active promotion blocker: Trial observations are required before this template can become Active.

# Promotion Coordination Status - 2026-05-11

Current status: Trial template under the package-level promotion coordination plan in 00 - Master Guidance Index.

Remaining before Active promotion: collect Trial observations from real interface contracts; confirm provider/consumer boundaries, interaction mode, repeatable blocks, compatibility, failure modes, and evidence links work without additional explanation.
