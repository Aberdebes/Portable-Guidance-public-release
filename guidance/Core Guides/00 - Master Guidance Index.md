# 00 - Master Guidance Index

Status: Trial

Owner: Aberdebes

Canonical for: Navigation, authority order, package scope, and use rules for the Master Guidance set.

Purpose: Provide the entry point for the portable project-guidance package abstracted from the free-floating software-development and specification corpus.

Scope: This index covers the core guidance documents, template pack, authority model, evidence rules, and recommended reading order.

Non-scope: This index does not define detailed architecture, testing, pipeline, prompt, or contract rules. Those belong in the linked guidance documents.

### What Portable Guidance is

**Portable Guidance (PG)** is standalone, passive, human-readable guidance for planning, doing, evaluating and improving work. It is organised as Core Guides (universal principles), Domain Guides (specialist methodology), Supporting Guidance (cross-domain practice), Templates (optional documentation aids) and historical evidence. These are kinds of material, not execution layers. PG needs no particular tool, language, provider or runtime.

PG does not execute work, hold operational state or enforce decisions. A person or agent may read and apply it using whatever tools they are authorised to use. A separately developed system may derive tools or automation from PG; it is independent, keeps its own architecture, authority and responsibilities, and holds no PG authority by encoding or applying PG content.

Earlier PG drafts described optional machine-readable and automation layers. Those are superseded; this edition presents the current standalone guidance.

Depends on: Documentation Governance Guide; Project Operating Doctrine.

Evidence basis: Abstracted from independently developed planning, specification, architecture, quality, and AI-assisted workflow documents. Detailed source mapping is retained privately.

Source abstraction status: Planning/specification evidence only. Source documents, prompt libraries, generated-test prompts, generated summaries, and embedded code fragments are not implementation proof unless separately verified.

Last reviewed: 2026-05-11; promoted to Trial: 2026-05-11

# Purpose

The Master Guidance set is a language-agnostic guidance package for planning, specifying, building, testing, investigating, documenting, and governing projects, whether software, AI-assisted, scientific, engineering, analytical or other knowledge-intensive work. Its software heritage remains valid; specialist method lives in Domain Guides.

It is intended to be reusable across projects regardless of programming language, framework, runtime, deployment model, or AI tooling. It abstracts durable principles from a loose corpus of prior planning, specification, testing, prompt, and architecture documents.

# Package status

This master index is currently Trial. Each document declares its own lifecycle status.

The master index may be used for trial navigation and coordination. A document is Trial or Active only as its own declaration and recorded promotion decisions say.

Use the guidance that fits the work, and choose any supporting tools independently. No tool, runtime or computational system is required to apply PG.

# Core guidance documents

Read these in canonical order:

1. 00 - Master Guidance Index

- Navigation, authority order, package map, and use rules.

2. 01 - Project Operating Doctrine

- Project-level purpose, scope discipline, non-goals, decision priorities, assumptions, and evidence expectations.

3. 02 - Documentation Governance Guide

- Authority levels, lifecycle states, source classes, canonicalization, duplicate handling, and evidence qualification.

4. 03 - Architecture Boundary Guide

- Responsibility boundaries, orchestration, adapters, runtime layers, ownership, and change-boundary discipline.

5. 04 - Specification and Contract Guide

- Interface contracts, command contracts, schema contracts, stage contracts, input/output rules, and change triggers.

6. 05 - Processing Pipeline Guide

- Intake, validation, parsing, transformation, formatting, output, configurable stages, and hybrid deterministic/AI-assisted processing.

7. 06 - Quality, Testing, and Evidence Guide

- Risk-family testing, generated-test governance, raw outputs, interpreted summaries, failure analysis, verification, and evidence handoff.

8. 07 - Agent Workflow and Prompt Governance Guide

- Prompt libraries, system messages, personas, staged execution, context packaging, instruction hierarchy, and AI-output evidence rules.

9. 08 - Governed Work, Delegation, and Execution Guide

- Governed work, work authorization, delegation, execution boundaries, handoffs, interruption/recovery, closeout, and execution receipts. Trial status.

10. 09 - Evidence Gates, Independent Review, and Readiness Guide

- Evidence gates, independent review, gate decisions, correction/recheck, bounded readiness, and separate decision claims. Trial status.

# Domain and supporting guidance

Domain guidance applies the Core Guides to a particular kind of work. Supporting guidance describes practice that cuts across kinds of work. Neither is a Core Guide. Both consume Core Guide doctrine and must not redefine it, neither changes the authority order below, and if either conflicts with a Core Guide the Core Guide governs. Project-specific active governance retains its authority.

The Core Guides are written largely with software and AI-assisted projects in mind. Their principles on purpose, scope, evidence, authority and review apply equally to scientific and other intellectual work; domain guidance is where field-specific method lives.

- Scientific Investigation Guide (Domain Guides) — Trial. Specialist method for theoretical, computational, empirical, exploratory and applied investigation: investigation types, scientific claim boundaries, model and simulation credibility, experimental and automated-search practice, mechanism identification, reproducibility, and research progression.

- Working Modes Reference (Supporting Guidance) — Trial. Describes the working intent of an activity and the conduct that fits it. A working mode is not a permission, status, result, verdict, disposition or readiness decision, and needs no declaration or approval.

Use them when the work calls for them. Their Trial status is not Active status, and a pointer to them from a Core Guide is guidance, not a requirement.

# Template pack

The template pack supports practical use of the core guidance:

- Template Decision Record

- Template Specification

- Template Interface Contract

- Template Pipeline Stage Contract

- Template Test Evidence Report

- Template Prompt Card

- Template Persona Card

- Template Handoff

Templates are operational aids. They do not override the core guidance documents.

# Authority order

When guidance conflicts, use this authority order:

1. Project-specific active governance for the current project.

2. Active Master Guidance documents.

3. Draft Master Guidance documents.

4. Advisory source analysis or extraction notes.

5. Original free-floating source documents.

6. Prompt libraries, generated outputs, summaries, and embedded code fragments.

Generated or prompt-derived material never becomes authoritative without review and evidence. External implementations and representations derived from PG hold no PG authority.

# Evidence classes

PG owns doctrine, authority principles, proportionality, source/evidence treatment, conceptual work/evidence/review rules, and derivation, trial, promotion, quarantine, rejection, revision, unresolved, and negative-pattern rules. Guide 00 consumes approved formal terminology and state-domain registries for navigation only; it does not own, replace, override, supersede, or become those registries.

An automated or machine-readable system that a project builds from or alongside PG guidance is that project's own implementation. An automated mechanism may act only within explicitly granted authority, through arrangements subject to appropriate project oversight, accountability and control. Guidance text, generated outputs, passing checks and agent interpretations do not independently confer authority. A project may use third-party, proprietary or provider-managed tools and need not own or inspect every internal detail of them; it should nevertheless understand and evaluate their relevant limitations, behaviour and available controls in proportion to the action and its consequences. No particular mechanism is required. Guide 00 does not define such systems. Other guides apply this principle to their subjects; Guide 08 (work and automated execution) and Guide 09 (gates, review, disposition and promotion) carry its main applications.

PG-derived projects may produce field evidence, including successful patterns, failures, contradictions, source limitations, project-local mechanisms, project-local automation, and negative patterns. Field evidence does not become Portable Guidance doctrine until it is reviewed, generalized, trialled where required, and owner-accepted through the Portable Guidance promotion process. Field systems are evidence sources, not authoritative PG.

Historical evidence is retained privately for provenance. Earlier stack or execution-layer architecture is superseded.

Use these evidence classes consistently:

- Source planning document: A loose source document containing plans, prompts, design notes, code fragments, or analysis.

- Extracted principle: A generalized rule derived from one or more source documents.

- Canonical guidance: Reviewed and accepted guidance in this package.

- Implementation evidence: Verified code, tests, logs, releases, outputs, or direct execution results.

- Generated evidence: AI-generated tests, summaries, plans, prompts, or reports. Generated evidence requires review before use.

# Core package rules

The ten documented negative-pattern safeguards remain relevant; see the [companion safeguards summary](../Reading-safeguards.md). The summary is explanatory, not a new authority. Generated projections, receipts, reports, and advisory outputs remain subordinate to their canonical sources and are not independent authority.

Acceptance of an evidence, planning, or draft package is not implementation, readiness, activation, conformance, release, or Active promotion. This wording does not authorize any later successor work item.

- Keep guidance language-neutral.

- Do not preserve project-specific names unless used as examples.

- Distinguish planning evidence from implementation evidence.

- Prefer concise principles with clear review questions.

- Avoid duplicate guidance; cross-link instead.

- Treat prompts, generated tests, and AI summaries as draft material until reviewed.

- Promote documents only after scope, authority, and evidence basis are clear.

# Recommended use

For a new project, begin with:

1. Project Operating Doctrine

2. Documentation Governance Guide

3. Architecture Boundary Guide

4. Specification and Contract Guide

5. Quality, Testing, and Evidence Guide

For a pipeline-heavy project, also use:

- Processing Pipeline Guide

- Pipeline Stage Contract Template

- Test Evidence Report Template

For an AI-assisted or agent-heavy project, also use:

- Agent Workflow and Prompt Governance Guide

- Prompt Card Template

- Persona Card Template

- Handoff Template

For scientific or technical investigation, also use:

- Scientific Investigation Guide

To choose conduct that fits the immediate purpose of a piece of work, see the Working Modes Reference.

# Package setup status

- The current index is the navigation surface of this guidance edition.

- Initial content has been populated for each core guidance document.

- Initial content has been populated for each template.

- The documentation site provides navigation between the released guides and templates.

- Promotion planning and detailed source records are retained privately; publication is not promotion.

- Two Trial documents sit outside the Core Guide set: the Scientific Investigation Guide (Domain Guides) and the Working Modes Reference (Supporting Guidance). They are optional, not Active, and do not change any Core Guide or Template status.

# Related documents

- 01 - Project Operating Doctrine

- 02 - Documentation Governance Guide

- 03 - Architecture Boundary Guide

- 04 - Specification and Contract Guide

- 05 - Processing Pipeline Guide

- 06 - Quality, Testing, and Evidence Guide

- 07 - Agent Workflow and Prompt Governance Guide

- 08 - Governed Work, Delegation, and Execution Guide

- 09 - Evidence Gates, Independent Review, and Readiness Guide

- Scientific Investigation Guide (Domain Guides; Trial; not mandatory; not Active)

- Working Modes Reference (Supporting Guidance; Trial; not mandatory; not Active)

# Package status matrix

- 00 - Master Guidance Index: Trial. Remaining work before Active: observe trial use and add row-level source IDs only if needed for exact traceability.

- 01 - Project Operating Doctrine: Trial. Remaining work before Active: observe trial use, confirm doctrine/governance overlap remains useful, and add row-level source IDs only if needed for exact traceability.

- 02 - Documentation Governance Guide: Trial. Remaining work before Active: observe trial use, confirm the approval model and advisory-to-canonical rule work in real reviews, and add row-level source IDs only if needed for exact traceability.

- 03 - Architecture Boundary Guide: Trial. Remaining work before Active: observe trial use, confirm boundary-map and lifecycle-state ownership language works in real reviews, and add row-level source IDs only if needed for exact traceability.

- 04 - Specification and Contract Guide: Trial. Remaining work before Active: observe trial use, confirm contract routing and provider/API freshness language work in real reviews, and add row-level source IDs only if needed for exact traceability.

- 05 - Processing Pipeline Guide: Trial. Remaining work before Active: observe trial use, confirm stage-contract clarity and persisted-output versioning work in real pipeline reviews, and add row-level source IDs only if needed for exact traceability.

- 06 - Quality, Testing, and Evidence Guide: Trial. Remaining work before Active: observe trial use, confirm lifecycle evidence thresholds and generated-test acceptance rules work in real reviews, and add row-level source IDs only if needed for exact traceability.

- 07 - Agent Workflow and Prompt Governance Guide: Trial. Remaining work before Active: observe trial use, confirm prompt-output review records, context sensitivity boundaries, persona-authority limits, and provider-reference freshness rules work in real AI-assisted workflows, and add row-level source IDs only if needed for exact traceability.

- 08 - Governed Work, Delegation, and Execution Guide: Trial. Remaining work before Active: observe trial use, including how working-intent and changes-of-approach guidance applies in real delegated work.

- 09 - Evidence Gates, Independent Review, and Readiness Guide: Trial. Remaining work before Active: observe trial use, including how gate, review-independence and owner-disposition distinctions apply in real reviews.

- Scientific Investigation Guide (Domain Guides): Trial; optional specialist guidance, not a Core Guide. Remaining work before Active: observe use in real investigations, including whether finding records stay brief and whether the SI-06, SI-08 and SI-11 statements hold; the SI-09 sourcing against the National Academies report was checked by an independent external reviewer (ChatGPT) against the primary report, as recorded in the private review evidence; continue to observe how SI-09 works in practice.

- Working Modes Reference (Supporting Guidance): Trial; optional supporting guidance, not a Core Guide. Remaining work before Active: observe use in real work, including whether modes stay silent and proportionate, whether urgent findings are communicated promptly, and whether scope interpretation is clear.

- Template Decision Record: Trial template. Remaining work before Active: validate completed decision records during Trial use; confirm authority, evidence, alternatives, consequences, and review triggers remain usable.

- Template Specification: Trial template. Remaining work before Active: validate completed specifications during Trial use; confirm scope, requirement traceability, acceptance criteria, evidence mapping, and change review remain usable.

- Template Interface Contract: Trial template. Remaining work before Active: validate completed interface contracts during Trial use; confirm provider/consumer boundaries, compatibility, migration, failure behaviour, and evidence handoff remain usable.

- Template Pipeline Stage Contract: Trial template. Remaining work before Active: validate completed stage contracts during Trial use; confirm stage identity, replay safety, idempotency, side effects, failure scope, observability, and evidence links remain usable.

- Template Test Evidence Report: Trial template. Remaining work before Active: validate completed evidence reports during Trial use; confirm result recording, generated-test review, failure preservation, lifecycle sufficiency, and evidence handoff remain usable.

- Template Prompt Card: Trial template. Remaining work before Active: validate completed prompt cards during Trial use; confirm instruction hierarchy, tool/context boundaries, uncertainty handling, refusal behaviour, and generated-output review remain usable.

- Template Persona Card: Trial template. Remaining work before Active: validate completed persona cards during Trial use; confirm authority limits, safety boundaries, disallowed contexts, uncertainty marking, escalation, and review disposition remain usable.

- Template Handoff: Trial template. Remaining work before Active: validate completed handoffs during Trial use; confirm sender/receiver clarity, lifecycle state, verification status, blockers, access needs, evidence links, and receiver acknowledgement remain usable.

Detailed source mapping, historical promotion plans and trial records are retained privately. This public reference edition does not promote any guide or template to Active.
