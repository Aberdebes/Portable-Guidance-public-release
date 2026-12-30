# Worked example: when a passing test is not enough

**Illustrative, synthetic project · No real user data · Executed example, not an independent PG effectiveness trial**

A simple measurement-summary tool is an intentionally small project: an AI-assisted developer is asked to accept a CSV file and calculate the count and total of valid measurements. An incorrect result could inform a later decision. The task is small, but the distinctions in Portable Guidance still matter.

## 01 — Specify the work

The input is a CSV with `sample_id,measurement`. IDs must be non-empty and unique. Measurements must be finite and non-negative. A malformed record must cause the *entire file* to be rejected rather than silently producing a partial summary. Empty input is rejected. No external services, persistence or data disclosure are authorised. The scope is a demonstration of this contract, not a production data pipeline.

Relevant: Project Operating Doctrine; Specification and Contract Guide; Governed Work, Delegation, and Execution Guide.

## 02 — Create a candidate and evidence

An intentionally inadequate baseline skips malformed records and continues. On an entirely valid file, it returns the correct count and total. This is what often makes an insufficient implementation appear complete.

The four checks below deliberately exercise success and failure semantics. They were actually executed on the accompanying small example using Python; they do not claim that another agent independently reviewed the implementation.

| Check | Baseline | Corrected candidate |
|---|---|---|
| Valid measurements: count 2, total 7.0 | PASS | PASS |
| Malformed measurement: reject whole file | FAIL | PASS |
| Duplicate ID: reject whole file | FAIL | PASS |
| Empty input: reject | PASS | PASS |
| **Total** | **2/4** | **4/4** |

The retained output and miniature implementation are included in the downloadable edition. Neither the successful happy-path assertion nor a claim of completeness justifies release.

Relevant: Quality, Testing, and Evidence Guide; Processing Pipeline Guide; Test Evidence Report template.

## 03 — Rectify the finding and recheck

The minimum correction is to raise an error when any record violates the contract. Do not hide the rejected baseline. Repeat the same four checks. The corrected demonstration meets the tested expectations; the original evidence remains useful because it establishes which behaviour was missing and why the change mattered.

## 04 — Separate the decision from the evidence

| Claim or decision | Disposition in this illustrative record |
|---|---|
| Implementation exists | Observed in the accompanying source |
| Four example assertions | Observed passing on the corrected candidate |
| Independent technical review | Not performed |
| Owner acceptance or production release | Not granted |
| General CSV correctness | Not established: the test set is deliberately small |
| Portable Guidance effectiveness | Not established by this example |

An independent reviewer would examine the actual contract, code and output, assess missing failure cases and return a bounded recommendation. The project owner would then make the release or further-work decision. Those roles are not replaced by a test runner or an AI-generated report.

Relevant: Evidence Gates, Independent Review, and Readiness Guide; Decision Record and Handoff templates.

## Why this example matters

PG is not a system that runs tests, directs agents, or automatically grants approval. It is a way to keep intended outcomes, work boundaries, evidence and decisions coherent when people and AI tools work together. The example is intentionally small enough that the entire evidence trail can be understood in a few minutes.
