# Template Pipeline Stage Contract

Status: Trial template

Owner: Aberdebes

Canonical for: Defining a single processing-pipeline stage.

Use when: A pipeline stage needs clear inputs, outputs, errors, observability, and review rules.

Related guidance: Processing Pipeline Guide; Specification and Contract Guide; Quality, Testing, and Evidence Guide.

Stage name

[Name]

Stage version

[Version]

Status

Draft / Review / Active / Deprecated

Owner

[Owner]

Pipeline

[Pipeline name and version]

Stage purpose

[What this stage does and why it exists.]

Position in pipeline

- Previous stage: [Name]

- Next stage: [Name]

- Can run independently: Yes / No

- Can be skipped: Yes / No, with rule

Accepted inputs

- Input: [Name]

- Shape: [Schema, type, file, record, prompt, artifact]

- Required: Yes / No

- Validation: [Rules]

- Rejection behaviour: [What happens when invalid]

Produced outputs

- Output: [Name]

- Shape: [Schema, file, record, artifact]

- Completion criteria: [Observable rule]

- Downstream consumer: [Name]

Preconditions

- [Condition]

Postconditions

- [Condition]

Failure modes

- Failure: [Name]

- Cause: [Cause]

- Status emitted: [Status]

- Recovery: [Retry, skip, fallback, stop, escalate]

Retry and fallback

- Retry policy: [Count, backoff, timeout]

- Fallback policy: [If any]

- Partial-output policy: [Allowed or not]

AI-assisted behaviour

- Uses AI: Yes / No

- Prompt card: [Name/version if applicable]

- Review required: Yes / No

- Generated evidence status: Raw / reviewed / accepted / rejected

Observability

Required event fields:

- Run ID

- Stage name and version

- Input identifier

- Output identifier

- Start and end time

- Status

- Error details

- Retry count

- Evidence link

Tests and evidence

- Unit or stage test: [Required]

- Contract test: [Required]

- Integration test: [Required]

- Raw evidence location: [Location]

- Acceptance criteria: [Criteria]

Open questions

- [Question]

Change history

- [YYYY-MM-DD] Created: [short note]

# Promotion Controls

Stage identity

- Stage ID: [ID]

- Stage owner: [Owner]

Replay and side effects

- Idempotent: Yes / No / conditional

- Replay safe: Yes / No / with constraints

- Side effects: [Files, records, external calls, state changes]

Failure scope

- Item-level failure behaviour: [Rule]

- Stage-level failure behaviour: [Rule]

Promotion readiness

- Reviewer: [Name]

- Review date: [YYYY-MM-DD]

- Lifecycle state supported by evidence: Draft / Review / Trial / Active

# Trial Promotion Update - 2026-05-11

# Disposition: Promoted from Review-ready to Trial template.

# Reason: The previous blockers for stage ID, stage ownership, idempotency, replay safety, side effects, and item-versus-stage failure scope have been remediated through Promotion Controls. The template is now sufficient for trial use in real processing-pipeline stage definitions.

# Trial validation focus:

# - Stage identity remains stable across runs, versions, logs, and evidence records.

# - Stage position, skip rules, and independent-run capability are clear.

# - Accepted inputs and produced outputs are specific enough for contract and integration testing.

# - Idempotency, replay safety, and side effects are explicit for persistence or output-producing stages.

# - Item-level and stage-level failure rules are distinct.

# - AI-assisted behaviour and generated-evidence status are reviewed before promotion.

# - Observability fields produce enough evidence for debugging, replay, and review without excessive boilerplate.

# Active promotion blocker: Trial observations are required before this template can become Active.

# Promotion Coordination Status - 2026-05-11

Current status: Trial template under the package-level promotion coordination plan in 00 - Master Guidance Index.

Remaining before Active promotion: collect Trial observations from real pipeline-stage contracts; confirm stage identity, replay safety, idempotency, side effects, item/stage failure handling, observability, and evidence links work without additional explanation.
