# 06 - Quality, Testing, and Evidence Guide

Status: Trial

Owner: Aberdebes

Canonical for: Risk-family testing, generated-test governance, raw outputs, interpreted summaries, failure analysis, verification, and evidence handoff.

Purpose: Define how a project proves that claims are true enough to use.

Scope: Applies to tests, reviews, logs, generated test prompts, AI summaries, reports, verification records, and release or handoff evidence.

Non-scope: This guide does not prescribe a single testing framework or coverage target.

Depends on: 01 - Project Operating Doctrine; 02 - Documentation Governance Guide; 04 - Specification and Contract Guide.

Evidence basis: Abstracted from independently developed planning, specification, architecture, quality, and AI-assisted workflow documents. Detailed source mapping is retained privately.

Source abstraction status: Generated tests and reports are evidence candidates, not proof, until reviewed and tied to actual execution results.

Last reviewed: 2026-05-11; promoted to Trial: 2026-05-11

# Purpose

Quality is the ability to make justified claims about behaviour, risks, and readiness. Testing is one way to produce quality evidence, but evidence also includes review notes, logs, manual checks, execution outputs, release artifacts, and failure analysis.

The central rule is: do not confuse generated coverage with verified behaviour.

## Claim domains and evidence boundaries

Quality work must keep its claims separate. Validation, review acceptance, owner disposition, implementation authorization, readiness, activation, conformance, release, package acceptance, and Active promotion are different claim domains with different evidence and authority paths.

- A passing validation check supports the specific validation claim it tested. It does not establish review acceptance, owner disposition, implementation authorization, readiness, activation, conformance, release, or Active promotion.

- Independent review acceptance supports the reviewed package or claim within its recorded scope. It does not amend canonical content, authorize implementation, prove readiness, activate a system, release an artifact, or promote doctrine unless those actions are separately authorized and recorded.

- Owner disposition is the authority decision for the scoped package or claim. It must state what is accepted, the evidence relied upon, and what remains excluded.

- Implementation authorization, readiness, activation, conformance, release, and Active promotion each require their own evidence basis and recorded authority path.

Package completion and successful checks must not be used as shorthand for any later claim domain.

# Evidence classes

- Raw execution output: Direct logs, terminal output, test output, reports, screenshots, exported files, or runtime artifacts.

- Interpreted summary: Human or AI explanation of raw output.

- Generated test: AI-created or template-created test case not yet reviewed.

- Reviewed test: Test accepted as relevant and correct.

- Passing test result: Reviewed test executed successfully in the target environment.

- Failure evidence: Error output plus reproduction context and analysis.

- Implementation evidence: Verified code, build, release, artifact, or direct execution result.

- Planning evidence: Requirement, design note, roadmap, prompt, or source summary.

# Testing principles

1. Test against contracts, not only implementation structure.

2. Cover risk families, not just happy paths.

3. Keep raw output linked to interpretation.

4. Review generated tests before trusting them.

5. Preserve failing evidence until the fix is verified.

6. Tie every high-priority requirement to at least one evidence path.

7. Prefer focused tests that explain a risk over broad tests that only inflate count.

# Quality baselines and non-regression

When a project chooses to track a quality dimension, distinguish the current observable baseline, the expectation that the result must not silently worsen, a measurement that is recorded but not yet enforced, and an explicit exception or deviation. A baseline should identify its scope, evidence source, environment, freshness, and owner where those facts affect the claim.

Non-regression expectations should state what must not be weakened without visible justification. Suppressing a check, deleting or weakening a test, stripping an assertion, lowering a threshold, or changing the measurement context to obtain a preferred result should be treated as an explicit change or exception, not ordinary progress.

If a defensible threshold has not been established, record the measured result and its limitations rather than inventing a target that the project cannot meet. A project may improve a quality dimension progressively through an evidence-supported ratchet, but ratcheting is optional and must remain proportional to risk, reversibility, and the cost of measurement. A measurement may remain informative without becoming an enforcement threshold.

This guide does not prescribe a universal number, coverage target, testing framework, checker, pipeline stage, quality file, or mandatory ratchet. It defines distinctions for interpreting quality evidence; project owners decide which dimensions, measurements, exceptions, and enforcement—if any—apply.

# Risk families

A test plan should consider:

- Input validation and malformed input.

- Missing dependencies, configuration, credentials, files, or permissions.

- Boundary values and empty states.

- Concurrency, race conditions, queue pressure, and shutdown.

- Persistence, save/load, schema migration, and replay.

- Retry, timeout, cancellation, and terminal failure states.

- Security, privacy, and data retention.

- External provider changes or stale API assumptions.

- UI/backend synchronization.

- AI-output variability, hallucination, and instruction conflict.

# Agent-behaviour evaluation

When agent behaviour materially affects a supported claim, evaluate the behaviour rather than treating routing or prompt selection as proof that the behaviour occurred. A routing result establishes only that the tested skill, prompt, agent, policy, or workflow was selected under the tested conditions. It does not establish that the model followed the intended behavioural contract.

An agent-behaviour evaluation should state, where relevant:

- expected behaviour;

- expected non-behaviour, refusal, or escalation;

- relevant context, fixture, source, or environment;

- applicable authority, constraints, and instruction boundaries;

- observable evidence and evaluation method; and

- the claim supported and the claim limits.

The evaluation should consider more than positive or happy-path activation when the risk warrants it. Relevant boundary families may include non-applicability, ambiguity, missing context, contradictory authority, pressure to bypass required evidence, correct refusal or escalation, premature completion, stale or version-mismatched sources, and evidence that is inappropriate to the claim. These are proportional risk families, not a mandatory checklist for every agent interaction.

Separate deterministic assertions and structural checks from heuristic judgments, model-mediated judgments, and human review. A model-mediated judgment must not be represented as deterministic proof. Guide 07 remains canonical for instruction hierarchy, context packaging, staged agent workflow, and agent uncertainty behaviour; this section defines how those behaviours may be evaluated as evidence without duplicating that workflow doctrine.

An agent-behaviour evaluation supports only the tested behaviour under the recorded context, model/provider/tool/environment conditions where relevant. It does not by itself establish universal model behaviour, provider parity, readiness, conformance, release, activation, or Active promotion. Apply this method only when agent behaviour is material to the claim; ordinary deterministic work does not require an agent-behaviour evaluation merely because an agent was used.

# Generated-test governance

Generated tests can be useful, especially for expanding edge cases and scaffolding repetitive suites. They must be reviewed for:

- Correct target behaviour.

- Correct imports, fixtures, and environment assumptions.

- Meaningful assertions.

- No mutation of production source unless explicitly intended.

- No fabricated APIs or fields.

- Coverage of real risks rather than only title-derived scenarios.

A generated test becomes useful evidence only when accepted, run, and recorded with its result.

# Generated-test acceptance rubric

Accept a generated test only when it passes all of these checks:

- It targets a real contract, requirement, failure mode, or risk family.

- It uses real project APIs, fixtures, inputs, and environment assumptions.

- It asserts observable behaviour rather than implementation trivia.

- It can fail for the intended reason.

- It does not mutate production source or persistent data unless the test explicitly owns that side effect.

- It has been executed or is clearly marked as reviewed-but-not-run.

- Its result is recorded with raw output or an artifact reference.

# Failure analysis

A failure report should include:

- What was expected.

- What happened.

- Exact command, input, or action.

- Raw output or artifact reference.

- Environment and version context.

- Suspected cause.

- Reproduction status.

- Fix status.

- Follow-up test or review requirement.

# Evidence handoff

When handing work to another person or agent, include:

- What was changed or decided.

- What was verified.

- What was not verified.

- Raw evidence references.

- Interpretation notes.

- Open risks.

- Next action.

# Evidence storage and references

Raw evidence must be stored or referenced close enough to the claim that a reviewer can re-check it without relying on memory or interpretation. A handoff, release note, review record, or evidence report should identify the artifact location, command or action used, environment or version context, execution date when relevant, and whether the evidence is raw output or an interpreted summary.

Do not paste long logs into guidance unless the log itself is the reviewed artifact. Prefer stable links, file paths, report IDs, exported artifacts, or concise excerpts with enough context to recover the original evidence.

## Evidence claim record

Every material evidence claim should identify, where applicable:

- the source artifact or authority;
- the claim scope and claim domain;
- the reviewer, validation method, or execution context;
- freshness, version, digest, or hash information;
- known limitations, uncertainty, and excluded claims;
- the owner disposition or authority path when an acceptance decision is asserted.

Generated tests, reports, projections, receipts, summaries, digests, graphs, status views, and repository-local validators are evidence support or subordinate views. They do not replace the source record, independent review, or owner disposition, and they cannot override canonical authority.

Field implementations may provide evidence, failures, contradictions, source limitations, and negative patterns. They do not become Portable Guidance authority through apparent success, reuse, or automation.

# Lifecycle evidence thresholds

Use lifecycle state to decide how strong the evidence must be:

- Draft: Planning evidence may be enough if unverified claims are clearly qualified.

- Review: The guide, requirement, or template must identify evidence classes, source basis, known gaps, and reviewer questions.

- Trial: The material must be coherent enough for real use, with unresolved risks recorded as Trial observations and with high-risk claims tied to evidence paths.

- Active: The material must have reviewer acceptance, stable source traceability, resolved promotion blockers, and implementation or execution evidence for claims that affect system behaviour, release readiness, safety, privacy, or external dependencies.

These thresholds describe evidence strength for the stated lifecycle claim; they do not collapse lifecycle, review, readiness, activation, conformance, release, or promotion into one status. A claim must identify the domain it supports and must not borrow evidence from a stronger or different domain without a separate decision.

# Promotion criteria

A requirement, guide, or template should not be promoted to Active until its evidence standard matches its risk. Low-risk guidance may need review only; high-risk implementation claims need execution evidence. API references require freshness checks. AI-generated outputs require review.

## Claim boundaries for guidance, implementations, and automation

- A guidance claim is human-readable doctrine and needs no tooling to be applied. PG itself does not run or enforce evidence standards.

- A specification claim states intended behaviour; observed implementation behaviour, and test and validation evidence, support separate claims about what was actually built and checked.

- A machine-readable representation, if a project uses one, supports evidence about that representation only. Its validity does not establish readiness, conformance, owner acceptance, or promotion.

- A claim about automation or operational effectiveness rests on evidence about that automation; passing checks and generated output do not by themselves confer authority (Guide 00).

Evidence requirements must be proportional to risk, reversibility, downstream authority, and automation effect. Evidence/readiness inflation is a defect: package completion, successful validation, generated output, or local implementation must not imply broader readiness, conformance, release, activation, or promotion.

This guide defines evidence and claim-boundary principles only. It does not define schemas, automation procedures or runtime behavior, provider/session contracts, tool-adapter contracts, operation-parity rules, state-bearing fields, test-framework implementation, release-process implementation, project-specific readiness checklists, or terminology/state-domain registries; these are outside PG's scope and a project defines them for itself where it needs them.

# Review checklist

- Evidence class is named.

- Raw output and summary are separated.

- Generated material is marked until reviewed.

- High-priority requirements have test evidence paths.

- Failure modes are tested or explicitly deferred.

- Unverified claims remain qualified.

- Handoff notes state residual risk.

# Related documents

- 02 - Documentation Governance Guide

- 04 - Specification and Contract Guide

- 05 - Processing Pipeline Guide

- 07 - Agent Workflow and Prompt Governance Guide

- Template Test Evidence Report

- Template Handoff

# Source Traceability

The agent-behaviour evaluation and optional quality-baseline/non-regression guidance draws on analysis of Addy Osmani’s agent-skills project. See the third-party notices supplied with this edition.

Detailed source mapping and historical review records are retained privately. The substantive guidance and current Trial limitations are retained here.

# Promotion Coordination Status - 2026-05-11

Current status: Trial under the package-level promotion coordination plan in 00 - Master Guidance Index.

Remaining before Active promotion: observe trial use, confirm lifecycle evidence thresholds and generated-test acceptance rules work in real reviews, and add row-level source IDs only where exact traceability is required for Active governance claims.
