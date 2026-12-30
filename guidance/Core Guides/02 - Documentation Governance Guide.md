# 02 - Documentation Governance Guide

Status: Trial

Owner: Aberdebes

Canonical for: Authority levels, lifecycle states, source classes, canonicalization, duplicate handling, and evidence qualification.

Purpose: Prevent a document corpus from becoming a pile of plausible but conflicting instructions.

Scope: Applies to project docs, source notes, generated summaries, prompt libraries, test reports, templates, and guidance packages.

Non-scope: This guide does not decide project architecture or implementation priority by itself.

Depends on: 00 - Master Guidance Index; 01 - Project Operating Doctrine.

Evidence basis: Abstracted from independently developed planning, specification, architecture, quality, and AI-assisted workflow documents. Detailed source mapping is retained privately.

Source abstraction status: Planning/specification evidence only unless supported by verified implementation evidence.

Last reviewed: 2026-05-11; promoted to Trial: 2026-05-11

# Purpose

Documentation governance decides which documents can be trusted for which purpose. It keeps historical plans, generated outputs, prompts, reference notes, and active specifications from collapsing into one undifferentiated authority layer.

The core rule is simple: a document may be useful without being authoritative.

# Authority levels

Use this authority order unless a project-specific governance document overrides it:

1. Project-specific active governance for the current project.

2. Active Master Guidance documents.

3. Draft Master Guidance documents.

4. Advisory source analysis or extraction notes.

5. Original free-floating source documents.

6. Prompt libraries, generated outputs, summaries, and embedded code fragments.

Generated or prompt-derived material never becomes authoritative without review and acceptance.

PG-derived projects, field systems, and local machine or automation mechanisms are source evidence unless their generalized doctrine has separately passed the applicable Portable Guidance review and owner-acceptance gates. Their records do not override canonical Portable Guidance.

# Document lifecycle states

- Draft: Created for review or trial use; not binding.

- Review: Under active evaluation for accuracy, completeness, and fit.

- Active: Accepted as current guidance or control material.

- Superseded: Replaced by a named successor.

- Deprecated: Retained but discouraged for new work.

- Archived: Historical record only.

- Removed from discovery: Not part of normal repository discovery even if a direct old ID still resolves.

# Source classes

Classify source material before using it:

- Source planning document: A loose source document containing plans, prompts, design notes, code fragments, or analysis.

- Extracted principle: A generalized rule derived from one or more source documents.

- Canonical guidance: Reviewed and accepted guidance in the portable package.

- Implementation evidence: Verified code, tests, logs, releases, outputs, or direct execution results.

- Generated evidence: AI-generated tests, summaries, plans, prompts, or reports that require review.

- Reference material: API docs, language docs, or library notes that may become stale.

- Template: A reusable structure for consistent project records.

# Canonicalization rules

Canonicalization is the act of choosing the best current document or template for a purpose. Do not select a canonical document only because it is longest, newest, or most polished.

A document is a canonical candidate when it:

- Covers the intended scope better than nearby variants.

- Has clear lifecycle state and owner.

- Has a known evidence basis.

- Avoids unresolved contradictions with higher-authority documents.

- Can be reviewed and updated without preserving unnecessary source noise.

A document should remain advisory when it:

- Contains unverified implementation claims.

- Is a prompt or generated output without review.

- Mixes several unrelated purposes.

- Is a project-specific artifact that has not been abstracted.

- Is a stale technical reference needing current verification.

When a machine-readable source and a generated projection both exist, identify the canonical source explicitly. Generated projections, reports, receipts, graphs, summaries, and digests are subordinate views or evidence; they do not become competing authority. Corrections to canonical content are made at the authoritative source, followed by regeneration or revalidation of dependent projections where applicable.

Where a projection or digest is used for review, record its source identity, version or hash where available, generation context, and freshness or drift limitation. A projection that cannot be traced to its source remains advisory and must not be used to silently repair canonical content.

# Advisory-to-canonical rule

Advisory source analysis becomes canonical guidance only after the rule is abstracted, checked against higher-authority guidance, assigned a lifecycle state and owner, and linked to a visible evidence basis. Until those steps are complete, keep the source advisory even if it is useful.

# Duplicate and variant handling

When similar documents exist, classify them rather than guessing:

- Canonical: Preferred current source for the purpose.

- Partial canonical: Authoritative for a defined subset only.

- Alternate: Usable in a different operating model.

- Supporting: Adds context but does not override the canonical document.

- Superseded: Replaced by a newer or better-governed document.

- Duplicate candidate: Needs comparison before removal.

- Misclassified: Belongs to another cluster or domain.

Prior source analysis illustrates why this matters: contract documents can form a modular pack, while a combined agreement remains an alternate; documents from an earlier orchestration project provide architecture evidence, but not proof of current runnable code; OpenAI API references carry stale-risk and must be verified before use.

# Evidence qualification

Every summary, guide, or template should state what kind of evidence supports it. Use direct wording:

- Planning evidence: The source says the thing was intended.

- Design evidence: The source describes a structure or contract.

- Generated evidence: The source was produced by an AI or prompt workflow.

- Implementation evidence: The claim was verified against code, tests, logs, release artifacts, or direct output.

- Unknown: The source has not been inspected enough to support the claim.

# Promotion rules

Before promoting a document from Draft to Active:

1. Confirm its purpose and non-scope.

2. Confirm it does not conflict with higher-authority guidance.

3. Resolve obvious duplicates or variants.

4. Qualify the evidence basis.

5. Remove placeholder language or mark it intentionally.

6. Confirm review ownership.

7. Add related-document links.

# Promotion ownership model

Each promotion decision should name a reviewer and an approver or accountable owner. The reviewer checks scope, evidence, conflicts, related-document links, and stale-risk flags. The approver or owner records the accepted lifecycle state, any authority limits, and any follow-up required before Active promotion.

# Review checklist

- Authority order is stated or inherited.

- Lifecycle state is visible.

- Evidence class is visible.

- Source-specific names have been abstracted unless used as examples.

- Generated material is marked as draft until reviewed.

- Duplicate and variant status is recorded.

- Stale-risk references are flagged for refresh.

- Open questions and next actions are clear.

# Related documents

- 00 - Master Guidance Index

- 01 - Project Operating Doctrine

- 04 - Specification and Contract Guide

- 06 - Quality, Testing, and Evidence Guide

- Template Decision Record

- Template Test Evidence Report

# Source Traceability

Detailed source mapping and historical review records are retained privately. The substantive guidance and current Trial limitations are retained here.

# Promotion Coordination Status - 2026-05-11

Current status: Trial under the package-level promotion coordination plan in 00 - Master Guidance Index.

Remaining before Active promotion: observe trial use, confirm the approval model and advisory-to-canonical rule work in real reviews, and add row-level source IDs only where exact traceability is required for Active governance claims.
