# 05 - Processing Pipeline Guide

Status: Trial

Owner: Aberdebes

Canonical for: Intake, validation, parsing, transformation, formatting, output, configurable stages, and hybrid deterministic/AI-assisted processing.

Purpose: Provide a reusable model for designing and reviewing staged processing systems.

Scope: Applies to file processors, report generators, content compilers, code analyzers, transcription systems, AI-assisted processors, and workflow engines.

Non-scope: This guide does not define a specific implementation framework or queue engine.

Depends on: 03 - Architecture Boundary Guide; 04 - Specification and Contract Guide.

Evidence basis: Abstracted from independently developed planning, specification, architecture, quality, and AI-assisted workflow documents. Detailed source mapping is retained privately.

Source abstraction status: Planning/specification evidence only unless backed by verified execution evidence.

Last reviewed: 2026-05-11; promoted to Trial: 2026-05-11

# Purpose

A processing pipeline turns inputs into outputs through named stages. The value of a pipeline is not only that it runs in order; it makes each step reviewable, testable, replaceable, and observable.

The source corpus repeatedly favors staged designs: preprocessing, parsing, formatting, compilation, validation, logging, progress tracking, fallback handling, and output generation. This guide abstracts those patterns into portable rules.

## Portable pipeline boundaries

Documentation that describes a pipeline is human-readable guidance for staged work, review, handoff, and bounded decision-making. A project's actual pipelines, task runners, scripts, workflow engines, adapters, machine-readable records, and status files are project-local implementation, evidence, or adapter detail unless generalized and accepted through Portable Guidance. Describing a pipeline is distinct from running it, and automating one follows the authority principle in Guide 00.

Pipeline completion is a scoped claim and does not by itself establish validation, review acceptance, owner disposition, implementation authorization, readiness, activation, conformance, release, or Active promotion.

# Pipeline principles

1. Make stages explicit.

2. Validate before expensive or irreversible work.

3. Keep each stage responsible for one main transformation.

4. Define stage input, output, and failure contracts.

5. Preserve intermediate evidence when debugging or review matters.

6. Distinguish deterministic processing from AI-assisted judgement.

7. Track skipped, failed, partial, and completed stages separately.

8. Prefer configurable stages over hidden branching.

# Common stage model

- Intake: Accept files, records, requests, audio, prompts, or upstream artifacts.

- Validation: Check paths, schemas, permissions, configuration, required fields, and supported formats.

- Preprocessing: Normalize encodings, chunk content, extract metadata, filter noise, or prepare input.

- Parsing: Turn raw material into structured data.

- Transformation: Apply business logic, enrichment, analysis, summarization, or classification.

- Formatting: Shape structured material for the target output.

- Compilation: Combine parts into reports, documents, datasets, or records.

- Output: Save, publish, export, return, or hand off the result.

- Review: Inspect evidence, logs, samples, errors, and acceptance criteria.

# Pipeline specification versus stage contract

A pipeline specification describes the whole run: purpose, stage order, allowed branches, shared configuration, lifecycle states, evidence handoff, and acceptance criteria. A stage contract describes one boundary inside that run: accepted input, produced output, failure modes, bypass rules, retry policy, side effects, and evidence. Keep the pipeline specification short enough to review, and move stage-level detail into the Pipeline Stage Contract template.

Before treating a named stage, script, checklist, manifest, status file, generated report, command, or folder as pipeline control, identify its authority source, owner or responsible actor where applicable, caller or consumer, producer, decision effect or chokepoint, validation or evidence path, failure behavior, and rollback, fallback, escalation, or disable path. A named mechanism is not control by existence or reuse alone. These expectations are proportional to risk, reversibility, downstream authority, and automation effect.

# Stage contract

Each stage should declare:

- Stage name and version.

- Purpose.

- Accepted inputs.

- Produced outputs.

- Preconditions.

- Postconditions.

- Failure modes.

- Skip or bypass rules.

- Retry policy.

- Evidence produced.

- Observability events.

- Downstream dependencies.

# Minimal stage record example

A compact stage record should be enough to support review without replacing the Pipeline Stage Contract template:

- Stage: Validate input package.

- Version: v1.0.

- Input: Uploaded file bundle and declared processing options.

- Output: Accepted input manifest or validation error report.

- Preconditions: File paths, permissions, supported formats, and required metadata are present.

- Failure modes: Missing file, unsupported format, invalid option, access failure, or unsafe content.

- Evidence: Validation log, rejected-item list, warnings, and manifest checksum.

- Downstream dependency: Parsing may begin only after validation passes or an explicit partial-processing rule applies.

# Persisted-output versioning

If a stage output is stored, exported, replayed, or consumed downstream, the stage contract must identify the output version, compatibility expectations, migration or replay rule, and change trigger. A pipeline should not silently change persisted output shape, status meaning, field names, or evidence format without a recorded version decision.

# Validation and fallback

Validation should fail early and explain what can be fixed. A pipeline should not continue with invalid inputs unless a stage explicitly supports partial processing.

Fallback behaviour should be intentional:

- Skip bad item and continue.

- Retry with backoff.

- Use a simpler parser or model.

- Emit partial output with warnings.

- Stop the pipeline and preserve diagnostics.

Pipeline outputs, generated reports, summaries, digests, receipts, status views, validator outputs, and projections are subordinate evidence or advisory views unless accepted through the proper authority path. A pipeline-control check supports only the specific claim it validates; it does not replace independent review or owner disposition.

# AI-assisted stages

AI-assisted stages need stronger evidence discipline than deterministic stages. They should identify prompt, model or tool, input context, output format, confidence or uncertainty signals, review status, and accepted changes.

Do not let an AI-generated summary replace the source record unless a review step accepts it. Generated content should carry its evidence class and lifecycle state.

Agent-produced material may be used as a pipeline input, intermediate output, draft, or evidence artifact. This guide does not define prompt, persona, context-package, instruction-hierarchy, provider/session, or agent-workflow governance; those boundaries remain with the applicable guidance, including Guide 07.

# Progress and status

A pipeline should distinguish:

- Not started.

- Running.

- Skipped.

- Completed.

- Completed with warnings.

- Failed recoverably.

- Failed terminally.

- Cancelled.

Progress should reflect real work units, not only stage count. File-level, item-level, and stage-level progress may need separate counters.

# Observability

Pipelines should emit enough information to reconstruct what happened:

- Run ID.

- Stage name and version.

- Input identifier.

- Output identifier.

- Start and end time.

- Status.

- Error type and message.

- Retry count.

- Evidence artifact path or link.

- Reviewer or review status when applicable.

# Pipeline review checklist

- Stages are named and ordered.

- Each stage has a contract.

- Validation happens before irreversible work.

- AI-assisted steps are marked and reviewable.

- Partial success and failure states are defined.

- Outputs and side effects are declared.

- Logs and evidence can support debugging.

- Stage changes have versioning and change triggers.

# Related documents

- 03 - Architecture Boundary Guide

- 04 - Specification and Contract Guide

- 06 - Quality, Testing, and Evidence Guide

- 07 - Agent Workflow and Prompt Governance Guide

- Template Pipeline Stage Contract

- Template Test Evidence Report

# Source Traceability

Detailed source mapping and historical review records are retained privately. The substantive guidance and current Trial limitations are retained here.

# Promotion Coordination Status - 2026-05-11

Current status: Trial under the package-level promotion coordination plan in 00 - Master Guidance Index.

Remaining before Active promotion: observe trial use, confirm stage-contract boundaries and persisted-output versioning language work in real pipeline reviews, and add row-level source IDs only where exact traceability is required for Active pipeline-governance claims.
