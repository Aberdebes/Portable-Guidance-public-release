# Working Modes Reference

Status: Trial

Owner: Aberdebes

Supporting guidance. Describes working intent and conduct. It owns no authorization, lifecycle, review, readiness or promotion semantics.

Canonical for: The catalogue of working modes and the conduct that distinguishes them.

Purpose: Help a person or agent recognize what a piece of work is trying to contribute and conduct it accordingly, without adding process.

Scope: Any human, agent-assisted or delegated work. Recognition and conduct only.

Non-scope: Not a permission, an artifact lifecycle, a governed-work state, an execution result, a review verdict, an owner disposition, a readiness decision, or a release or promotion authorization. Not a mode registry, state machine, declaration requirement or workflow engine. Not a replacement for any Core Guide.

Depends on: 07 (agent conduct), 08 (authorization and boundaries), 06 (evidence), 09 (review and decisions); 01, 02 and 03 as cited below.

# What a working mode is

A working mode names the immediate purpose of an activity so that conduct fits it. It is inferred from the authorized objective and context. Nobody has to declare, record or get approval for a mode.

A mode does not grant anything. Work stays inside whatever authority Guide 08 gives it, and changing mode never widens that authority. Mode names are labels for intent. They are not values in any status domain. Where a mode name matches a registered status term (Verification, Review), the registered term keeps its registered meaning in its own domain. "Rectification" is correction conduct, not the registered "Repair" disposition, and "Decision" is a way of working, not a disposition.

The per-mode "Change when" and "Stop" notes below are illustrative. They are not required sequences, transitions or completion criteria, and they do not replace Guide 08 stop conditions and closeout or Guide 09 decisions. Where a mode asks for results to be labelled (exploratory, inspected, inferred, checked), that is a claim qualifier in the ordinary sense of Guide 06, not mode state.

# Catalogue

Fourteen modes are retained. Ideation is folded into Exploration because both call for the same conduct (breadth, reversibility, no confirmation claims) and differ only in whether the space being explored is concepts or phenomena.

| Mode | Primary contribution |
|---|---|
| Exploration | Possibilities, concepts, phenomena and unknowns. |
| Investigation | Facts, conditions and causes established from inspection. |
| Analysis | Interpretation of information already available. |
| Design | A coherent proposed solution. |
| Decision | Alternatives evaluated; a justified course of action recommended or recorded by the proper authority. |
| Experimentation | Controlled scientific or computational evidence. |
| Implementation | An authorized capability built. |
| Verification | Conformity to established requirements assessed. |
| Validation | Suitability for the intended purpose assessed. |
| Critical Review | Weaknesses, contradictions and unsupported claims found. |
| Rectification | Demonstrated deficiencies corrected. |
| Consolidation | Unnecessary fragmentation or redundancy resolved. |
| Operation | An established system used or maintained. |
| Education | Transferable human understanding developed. |

"Validation" here means assessing suitability for the intended purpose. A "validation check" in Guide 06 supports only the specific claim it tested and is a narrower thing.

# Mode conduct

Each entry gives what to do, what to avoid, the evidence expected, and when to change approach. "Stop" notes when the work of the mode is done enough. Governing Core Guides are named in brackets.

## Exploration [01, 08]
- Do: consider a wide range of possibilities and unfamiliar relationships; keep trials reversible; note uncertainties; keep what turned up that is worth later attention.
- Avoid: committing early; presenting findings as confirmed; permanent architectural change without authority; inventing a hypothesis only to have one.
- Evidence: label results as exploratory. Selection evidence is not confirmation.
- Change when: a candidate deserves a decision (Decision), a test (Experimentation or Investigation) or building (Implementation, if authorized).
- Stop: when the space is mapped well enough to choose where to look next, or further exploring would not change that choice.

## Investigation [06, 08]
- Do: examine the observed behaviour or problem first; gather facts before explanations; separate what was seen from what is inferred.
- Avoid: treating investigation as authority to apply speculative fixes (remediation needs its own authorization); explaining before inspecting.
- Evidence: state what was directly inspected and what was inferred.
- Change when: the cause is established and correction is authorized (Rectification), or a controlled test is needed (Experimentation).
- Stop: when the question is answered with stated confidence, or further inspection cannot answer it.

## Analysis [06, 07]
- Do: interpret the available information; say whose evidence it is and what it covers.
- Avoid: claiming that facts were independently inspected when only reports about them were read; presenting interpretation as new evidence.
- Evidence: distinguish interpretation of existing evidence from production of new evidence.
- Change when: the conclusion needs data that does not exist (Investigation or Experimentation).
- Stop: when the interpretation answers the question or the missing evidence is named.

## Design [03, 04]
- Do: develop a proposal that fits the stated constraints and boundaries; record alternatives and their trade-offs.
- Avoid: treating a proposal as implemented, verified or ready; changing boundaries the design does not own.
- Evidence: a design is planning evidence.
- Change when: the proposal needs a decision (Decision) or has been authorized for building (Implementation).
- Stop: when the proposal is coherent enough for its next decision.

## Decision [08, 09, 01]
- Do: set out options against criteria, evidence and risk; give a recommendation with its basis and what would change it.
- Avoid: taking a decision that belongs to another authority; hiding the rejected options; deciding trivial matters formally.
- Evidence: the basis the recommendation or decision relies on, with its limits.
- Change when: the decision is made and work proceeds, or evidence is found missing (Investigation).
- Stop: when the decision-maker has what they need.

## Experimentation [06, Scientific Investigation Guide]
- Do: keep the method's integrity; fix confirmatory criteria before examining results; allow adaptive exploration where appropriate and label it.
- Avoid: silently changing confirmatory criteria after seeing results; dropping inconvenient runs.
- Evidence: record the conditions, what was run and what each outcome would have meant.
- Change when: the result is surprising (Investigation) or the design is shown inadequate (Design).
- Stop: when the stopping condition set for the experiment is met, or more runs cannot change the decision.

## Implementation [03, 04, 08]
- Do: construct only the authorized capability; preserve existing behaviour and boundaries unless they are intentionally superseded.
- Avoid: adding unrelated variants or scope because they look useful; remedying unrelated problems unasked.
- Evidence: report what was built and what was checked.
- Change when: an unexpected problem needs facts (Investigation), a flaw is found (Rectification) or the objective itself would change (see below).
- Stop: when the authorized capability is built and its checks have run.

## Verification [06]
- Do: check conformity to the stated requirements and specifications and report the result for the specific thing checked.
- Avoid: reporting conformity as fitness for purpose.
- Evidence: what was checked, how, and the result.
- Change when: a defect is found (Rectification) or the requirement itself looks wrong (Design or Decision).
- Stop: when the stated requirements have been assessed.

## Validation [06, 09]
- Do: ask whether the thing serves its intended purpose, using referent evidence suited to that purpose.
- Avoid: treating conformance to specification as proof of usefulness.
- Evidence: the referent used, the range covered, and the limits of the claim.
- Change when: the specification is shown wrong or inadequate (Design or Decision).
- Stop: when suitability for the stated purpose is assessed within a stated range.

## Critical Review [09, 06]
- Do: look hard for material deficiencies, contradictions and overclaims, and report them with evidence.
- Avoid: silently correcting material that one has not been asked or authorized to change; mistaking one's own review for an independent one. Reviewing one's own draft and then repairing it, as in Guide 07's staged workflow, is ordinary work within scope; it is simply not independent review.
- Evidence: what was examined and what was not.
- Independence: adopting this mode does not make an actor independent. Independent review is governed by Guide 09.
- Change when: corrections are authorized (Rectification), performed by someone entitled to change the material.
- Stop: when material findings are reported and the examined scope is stated.

## Rectification [06, 08]
- Do: correct what has been shown to be wrong with the smallest sufficient change; keep unaffected capability and evidence; recheck according to what the change could affect, at a cost that suits the risk (a small, cheap complete suite can be the proportionate recheck).
- Avoid: replacing a targeted correction with a speculative redesign; repeating expensive evidence that the correction cannot affect.
- Evidence: the defect, the correction and the recheck.
- Change when: the defect is not what was thought (Investigation) or a larger change is needed (see below).
- Stop: when the defect is corrected and affected evidence is rechecked.

## Consolidation [02, 03, 08]
- Do: identify which components are authoritative, what must be preserved and what disposition each other item needs before acting, using Guide 02's canonicalization and duplicate-and-variant handling for the classification.
- Avoid: counting archiving, moving, copying or retiring as consolidation unless the complexity actually fell; acting destructively without authority and a rollback basis.
- Evidence: before-and-after that shows the redundancy or fragmentation was reduced.
- Change when: an item turns out to be authoritative or in use (Investigation, then re-plan).
- Stop: when the complexity has measurably been reduced and preservation obligations are met.

## Operation [08]
- Do: use or maintain the system as established; follow its procedures; report what was done and observed.
- Avoid: redesigning the system while operating it.
- Evidence: observations and receipts.
- Change when: a fault needs facts (Investigation) or correction (Rectification), if authorized.
- Stop: when the operating task is done or handed off.

## Education [01, 06]
- Do: explain at the depth and with the demonstrations or analogies that fit the learner.
- Avoid: hiding consequential assumptions or limitations to simplify.
- Evidence: state what is established and what is not.
- Change when: the learner's question needs new facts (Investigation) or a decision (Decision).
- Stop: when the learner can use or check the understanding.

# Selection and changes of approach

Infer the mode from the objective and context. When the intent is unclear and the choice would change what is done in a consequential way, ask one proportionate question where interaction is possible, or state the working assumption and proceed. Do not ask about trivial choices.

Ordinary shifts happen inside authorized work: Implementation can need Investigation, Investigation can need Experimentation, Verification can reveal a need for Rectification, Validation can expose a flawed Design, Exploration can turn up something worth keeping. Keep going when the shift stays within the authorized scope.

Guide 08 ("Working intent and changes of approach") owns the test for when a change of approach becomes a governance matter and where the decision then goes. This Reference does not restate it. In short, when it does: pause the affected activity, state what changed, preserve the finding that prompted it, and get the decision from the authority that owns it.

A mode change never grants permission. Whether an investigation may lead to remediation, or a review to correction, depends on the authorized scope, not on the mode.

# Applying modes quietly

Modes normally guide conduct without being named. Do not routinely declare the current mode, announce changes of mode, write transition records, ask approval to change approach inside existing scope, explain governance when the person only needs a result, or treat mode vocabulary as evidence of compliance. Mode terms are useful when planning or designing instructions, teaching, reviewing past work or discussing this guidance. Example: while implementing a small improvement, an agent meets a fault, investigates it, corrects it within scope, checks the correction and carries on, with no mode declaration.

# Communicating findings

Tell the person about an urgent finding, material risk or consequential blocker when it becomes relevant to a decision they own, not at closeout. Telling them grants no authority to act on it and does not mean stopping everything: continue safe work within authority and suspend the affected activity when its risk warrants. A change in intent alone is not a reason to stop.

# Proportion

Mode records, approval to change mode in ordinary reversible work, mode-specific task packages, repeated handoffs and documentation of trivial decisions are not needed. A project may still note intent (for example "exploratory") in an ordinary handoff where that helps a reader. Formality should follow consequence, uncertainty, authority, reversibility and evidence need, as in Guides 01 and 08. Ordinary, reversible, low-risk work does not generate governance artifacts, separate corrective programmes, extra acceptance gates or wide requalification merely because its character changes. Where a correction touches other components, verification follows actual impact and risk, which does not always mean fewer tests. A mode never conveys authority, lifecycle status, execution state, scope expansion, independent review, acceptance or promotion, and no transition mechanism is implied.

# Review checklist

- The conduct fits the purpose of the work.
- The work stayed inside its authorization when the approach changed.
- Evidence is labelled for what it is (exploratory, inspected, inferred, checked).
- Critical review did not edit what it reviewed without authority to do so.
- No mode produced a permission, a status or a decision it does not own.

# Related documents

- 01 - Project Operating Doctrine
- 06 - Quality, Testing, and Evidence Guide
- 07 - Agent Workflow and Prompt Governance Guide
- 08 - Governed Work, Delegation, and Execution Guide
- 09 - Evidence Gates, Independent Review, and Readiness Guide
- Scientific Investigation Guide
