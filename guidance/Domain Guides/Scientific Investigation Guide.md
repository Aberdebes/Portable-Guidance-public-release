# Scientific Investigation Guide

Status: Trial

Owner: Aberdebes

Domain guidance. Applies Core Guides 00–09 to scientific and technical investigation. It does not redefine Core Guide doctrine and is not a Core Guide.

Canonical for: Scientific-investigation methodology: investigation types, scientific claim distinctions, model and simulation credibility questions, experimental and automated-search practice, mechanism identification, reproducibility meaning, scientific knowledge recording, and research progression and stopping.

Purpose: Improve the reliability, efficiency, explanatory power and practical relevance of theoretical, computational, empirical, exploratory and applied investigations, and keep what was learned honestly bounded.

Scope: Mathematical and theoretical work, computational science and numerical simulation, physical experimentation, observational research, automated experimental discovery, comparison and optimization, mechanism identification, feasibility investigation, unconventional scientific or computational architectures, and the progression from findings to practical application.

Non-scope: This guide does not define a universal scientific method or lifecycle, mandatory statistical techniques, numerical tolerances or credibility thresholds, search algorithms, simulation backends, software frameworks, machine-readable schemas, registries, or automation. It does not own project framing (01), source and record governance (02), architecture (03), contracts (04), pipelines (05), the evidence taxonomy and claim domains (06), agent workflow (07), work authorization (08), or review and decision authority (09). It does not amend Templates.

Depends on: 01, 02, 06, 08 and 09 (primary); 03, 04, 05 and 07 where an investigation touches those subjects.

Source basis: See "Source basis and limits" below. Field projects are illustrative evidence only.

No provider, runtime, language or framework is assumed.

# How to use this guide

This is domain guidance (see Guide 00). If it conflicts with a Core Guide, the Core Guide governs. The Core Guides are written largely with software and AI-assisted projects in mind; their principles on purpose, scope, evidence, authority and review apply equally to research, and this guide is where field-specific method lives.

Read it when the work is an investigation whose result will be believed, built on, or used for a decision: "does this phenomenon exist", "why does it happen", "is this model trustworthy", "is this candidate any good", "should we keep going".

Use the Core Guides for everything they already govern. This guide adds only the scientific distinctions those guides do not make. A short investigation needs a short record; the sections below are questions to answer when they matter, not forms to fill.

A scientific investigation draws on several working modes (see the Working Modes Reference) such as exploration, investigation, analysis and experimentation, and the mode in use does not change the claims the evidence supports. An investigation is not one linear procedure. Exploration, model building, testing, mechanism work and application can interleave, repeat or stop at any point. The types below describe what a piece of work is trying to contribute, not a required sequence.

# Investigation types

| Type | Intended contribution |
|---|---|
| Exploratory | Candidate phenomena, possibilities or hypotheses. |
| Descriptive | Characterization of observed behaviour. |
| Confirmatory | Assessment of an already identified hypothesis against appropriate evidence. |
| Mechanistic | Causal interactions and explanations. |
| Comparative | Alternatives assessed under comparable conditions. |
| Predictive | Behaviour outside previously observed conditions. |
| Applied | Practical scientific or engineering capability. |
| Foundational | Adequacy of an underlying theory or representation. |

Types may combine or change during work. State which type a result belongs to when it matters for how the result may be used.

Four activities must stay distinguishable in the record:

- **Hypothesis-generating exploration** looks for what might be true. It does not need to invent a hypothesis in advance.
- **Hypothesis-testing confirmation** assesses a hypothesis whose criteria were fixed before the evidence was examined.
- **Post hoc interpretation** explains evidence already seen. It is a legitimate source of new hypotheses and is not a test of them.
- **Independent confirmation or replication** supplies evidence not used to form or select the hypothesis, ideally from a different route.

Evidence used to select, tune or shape a hypothesis must not be presented as independent confirmation of that hypothesis. Confirmatory criteria must not be altered silently after results are seen; if they change, record the change and treat the affected result as exploratory or re-planned.

# SI-01 Research direction

Frame an investigation with Guides 01 and 08 and add the following where they affect decisions:

- the objective and what is already understood;
- the consequential unknowns, stated as research questions;
- scientific and practical relevance, and who or what decision the result is meant to inform;
- assumptions and constraints (equipment, compute, time, fidelity, access);
- the knowledge expected from the work, and the condition under which the work should progress, change direction or stop.

Novelty is sometimes the objective and sometimes not. In fundamental, theoretical and exploratory research, finding something new may be exactly what the investigation is for. In applied investigation the objective may instead be effectiveness, feasibility, reliability or constructibility, and a simple established approach that serves that objective better is then preferable to a novel one; the investigation should be able to conclude that. Novelty alone establishes neither scientific significance nor practical usefulness. The investigation's actual objective decides how much novelty matters.

# SI-02 Literature and knowledge acquisition

- Prefer primary sources, and say when only secondary sources were available.
- Check the source's edition or date where consequence depends on it, and say what was actually read versus only catalogued.
- Weigh methodological and evidential quality, not only the conclusion. Record conflicting findings rather than selecting one.
- Record known and unresolved limitations in the literature, and what a novelty claim rests on.
- Methods from adjacent disciplines may be transferred; state the assumptions that must hold for the transfer and whether they were checked.

Source authority and record handling follow Guide 02. This guide does not create a separate source-authority hierarchy.

# SI-03 Model and theory development

A model is a deliberate simplification built for a stated question. Record where they matter:

- the representation and its governing equations or rules, with boundary and initial conditions;
- the assumptions, omitted interactions and intended domain of applicability;
- the numerical representation, where one is used;
- alternative formulations that were considered.

Prefer the simplest representation adequate for the question, and add complexity when evidence or the applicability requirement demands it. Complexity is not credibility.

Keep four properties apart: formal mathematical correctness (the mathematics is right), model correctness (the intended model is what was implemented), numerical accuracy (the solution is accurate enough), and empirical validity (the model represents the real system for the intended use). Establishing one does not establish the others.

# SI-04 Hypotheses and experimental design

Choose the design that suits the question. Consider, as applicable:

- the research question and any hypothesis, with competing explanations stated;
- factors, response variables and controlled conditions;
- baselines or reference cases, and comparable conditions for comparisons;
- sampling, and the independence of what is treated as independent;
- randomization, blocking or replication where they address a real source of bias or variation;
- measurement method, its uncertainty, and known confounding factors;
- whether the design can detect the effect that matters (sensitivity);
- for confirmatory work, decision criteria fixed before examining the evidence; for any work, what a positive, negative and inconclusive outcome would each mean;
- protocol deviations, recorded when they occur.

No statistical technique is required. Use one when it fits the question and the data, and say why it fits. Sequences of small experiments are often more informative than one large one.

# SI-05 Simulation and computational credibility

Credibility is several separate questions. Do not collapse them into a single "validated" label. Here "verification" and "validation" carry their modelling-and-simulation meanings (conformance to the intended model; suitability for the intended use). A Guide 06 validation check is a narrower thing and supports only the claim it tested.

1. Is the intended model correctly implemented? (implementation verification)
2. Is the numerical solution sufficiently accurate? (solution verification)
3. Does the model adequately represent the intended real or computational system? (validation against appropriate referent evidence)
4. Are the conclusions robust to relevant uncertainty in inputs, parameters and model form?
5. Are results being used inside the established validity envelope?

Techniques that may serve these questions include analytical benchmarks, convergence and resolution or time-step studies, solver-tolerance sensitivity, conservation checks, stability analysis, comparison with an independent implementation, comparison with empirical data, parameter sensitivity, and uncertainty quantification including model-form uncertainty. Choose by what could actually mislead the result.

Successful implementation tests are not evidence of physical validity. A run that converges is not thereby a correct representation of nature. No universal tolerance or credibility threshold is set here; the investigation states the accuracy and credibility its decision needs and reports what was achieved against it. Fidelity limitations belong in the claim, not only in the notes.

# SI-06 Automated exploration and discovery

State the search objective, because it changes what a good result is: optimization (best value), feasibility (any acceptable candidate), diversity exploration (coverage of distinct behaviours), uncertainty reduction (information about the space), or mechanism discovery (candidates that discriminate explanations).

Where relevant, account for:

- how the search space is represented, and what that representation excludes;
- how candidates are generated and selected, and what coverage and diversity result;
- premature convergence and redundant evaluations;
- sampling and initialization, and selection-induced bias;
- the computational budget, and adaptive or surrogate selection of experiments;
- use of reduced-fidelity models and the rule for escalating to higher fidelity;
- what a candidate's score means. Keep apart: (a) the measured score under the defined search objective; (b) uncertainty or approximation in that measurement; (c) selection-induced optimism, which can arise when the best candidate is chosen from uncertain or noisy estimates, so that its underlying performance is expected to fall short of its estimate even when the estimates are individually unbiased; (d) performance under independent evaluation; (e) performance under higher-fidelity models; (f) performance in the physical or operational system of interest. When the evaluation is exact for the defined objective, selecting the best candidate does not by itself invalidate its score under that objective. Claim selection optimism only where a source of uncertainty in the estimates is identified or reasonably expected;
- independent evaluation of consequential selected candidates, in proportion to the consequence, particularly where search and evaluation share uncertain data, approximations or restrictive environmental assumptions;
- preservation of significant negative results, and an evidence-based stopping condition.

No search algorithm, framework or backend is prescribed.

# SI-07 Measurement and interpretation

Keep apart:

- observation and explanation;
- a measurement and the capability it is meant to indicate;
- statistical significance and practical significance;
- correlation and causation;
- precision and accuracy;
- uncertainty and failure;
- lack of evidence and evidence of absence;
- findings that hold in one model and conclusions established in general.

Quantify in the way the investigation warrants. Do not apply significance testing where it is not meaningful for the question.

# SI-08 Mechanism identification

To investigate why something happens, use what can discriminate between explanations: controlled interventions, ablations, counterfactual comparisons, comparison against simpler systems, reproduction under modified conditions, sensitivity to system properties, and isolation of confounders. Check explicitly for numerical or measurement artefacts before treating a phenomenon as real.

An unexplained behaviour can be scientifically interesting without any mechanism being established. A proposed mechanism stays a proposal until evidence discriminates it from credible alternatives. An effect that survives several interventions, or a response that is not additive, does not by itself show that several mechanisms are at work or that a single simple mechanism is excluded. A single nonlinear mechanism can behave non-additively; an intervention may not actually act on the mechanism it was meant to; compensation, coupling or confounding can mask an intervention's effect; and different mechanisms can produce similar outcomes. Design mechanistic experiments to discriminate between credible competing explanations, and where possible state, before interpreting the results, what the hypotheses predict differently. Do not infer several mechanisms merely from complexity, persistence or non-additivity. A phenomenon can be important before its mechanism is understood.

# SI-09 Reproducibility and independent confirmation

Apply Guide 06's evidence claim record and evidence storage and reference doctrine to scientific results. A result that others are expected to rely on should let a reader tell: what ran (code revision, solver and model identity), on what (input and configuration identity, random seeds and stochastic conditions), where (runtime and environment), what was observed (raw observations), how it was analysed, and what deviated from plan. Where evidence cannot be shared, say what restriction applies and why.

State what a repeat or confirmation establishes. The distinctions below are explanatory scientific guidance, not registered terms or evidence-status values.

| Activity | What it shows | Basis |
|---|---|---|
| Re-execution | The computation can be run again. On its own it shows nothing about agreement. | PG synthesis. |
| Computational reproduction | Consistent computational results are obtained using corresponding input data, methods, code and conditions. The agreement must actually be observed against a stated criterion. | Paraphrased from the definition in the National Academies news release (secondary source; report text not read). |
| Reanalysis | The analysis or interpretation of existing data is re-examined. | PG synthesis. |
| Independent implementation | Results from a separately implemented computational method are compared. Shared physical assumptions can give consistent but physically inaccurate results, so agreement is not empirical confirmation. | PG synthesis. |
| Independent replication | Consistent results are sought in studies addressing the same question with independently obtained data. A successful replication does not guarantee that the original result was correct, and one failed replication does not conclusively refute it. | News release (secondary source). |
| Empirical validation | The correspondence between a model and the relevant physical system is assessed for its intended use. | NASA-STD-7009B sense of validation. |

Merely re-running a computation does not establish reproducibility. Exact numerical agreement is not always necessary or meaningful (stochastic or chaotic systems, different hardware); where it is not, state an agreement criterion suited to the phenomenon, its stochastic behaviour and the intended claim. Scientific replication is not independent review in Guide 09's sense.

# SI-10 Scientific knowledge accumulation

Treat scientific knowledge as a revisable body of evidence. Distinguish, as relevant: conjectures, observations, reproduced results, supported explanations, contradicted findings, inconclusive findings, independent confirmation, established applicability, practical utility, and remaining uncertainty.

These are dimensions of a finding. They are not stages, and a finding can be strong on one and absent on another. They are descriptive and are not values of the registered claim-maturity domain; recording one never advances a claim under that domain. Do not combine them into one maturity label. Keep contradictory and negative evidence when it materially informs future work. Do not write a report for each unsuccessful computational candidate; record the cases that change what a future investigator would do, and summarize the rest in aggregate.

# SI-11 Research progression and stopping

Authority to continue, redirect, suspend, terminate or advance toward application follows Guides 08 and 09; the words used here describe scientific judgement and do not set any registered disposition. Scientific judgement covers whether to continue, redirect, change fidelity, choose a follow-up experiment, suspend, terminate a direction, advance toward application, or escalate. Justify further experiments by their expected contribution to knowledge or to a decision that depends on them. The principle that well-chosen experiments maximize the information obtained for a given amount of experimental effort is from the NIST/SEMATECH handbook (section 5.1.1). The separation of kinds of further work below and the roles of Guides 08 and 09 are PG synthesis.

Separate: necessary evidence; optional improvement; interesting additional work; unproductive repetition (further trials unlikely to change the relevant decision); an unresolved dependency; and questions the current model or equipment cannot answer. The last two call for a different resource or approach, not more of the same.

# Scientific claim boundaries

These are descriptions of what a scientific claim asserts. They apply Guide 06's claim-boundary discipline to scientific content and sit on a different axis from Guide 06's claim domains (validation, review, readiness and the like). They are not new PG state domains and carry no status.

| Claim | What it asserts | Does not by itself establish |
|---|---|---|
| Theoretical or mathematical | Follows from stated assumptions or a derivation. | That nature satisfies the assumptions. |
| Computational | A computation produced a result. | Physical validity or a causal explanation. |
| Numerical accuracy | The solution is accurate within a stated tolerance for the tested cases. | That the model is right. |
| Observational | A measurement or observation was made under stated conditions. | Why it occurred. |
| Physical validity | The model matches real behaviour within a stated envelope. | Behaviour outside that envelope. |
| Mechanistic | A stated mechanism produces the effect. | Anything, until evidence discriminates it from alternatives. |
| Predictive | Behaviour outside observed conditions. | Generality beyond the tested extrapolation. |
| Generalizability | Holds across stated conditions or systems. | Practical use. |
| Engineering feasibility | Can be built and operated within constraints. | Practical utility or performance in service. |
| Practical utility | Useful for its intended purpose. | That the theory behind it is correct. |

A computational result does not establish physical validity, a correct causal explanation, applicability outside the tested conditions, feasibility or usefulness. A useful empirical phenomenon does not validate the proposed theory of it.

## Evidence families

Different evidence families contribute differently, and none replaces Guide 06's principles or the registered terminology: formal proof or analytical derivation; analytical benchmarks; numerical convergence; controlled computational experiments; observational measurement; physical experiments; independent replication; mechanistic interventions; engineering demonstrations. Name the family that supports a claim and the claim it does not support.

# Recording a scientific finding

Where a finding needs a record, keep it proportionate. A brief observation can be recorded in a sentence or two that says what was seen, under what conditions, where the raw output is, and its standing (for example, exploratory). Add dimensions only where they materially improve interpretation, reproducibility, a decision or later use. The table below is an illustration of independent dimensions, not a form to complete:

| Dimension | Content |
|---|---|
| Claim | The statement being made. |
| Observation | What was observed and under what conditions. |
| Reproduction | What reproduction was done and what it establishes. |
| Numerical credibility | What numerical credibility was established, and over what range. |
| Mechanistic understanding | What is understood about why, in words. |
| Independent confirmation | What independent evidence exists, or that none has been sought. |
| Practical utility | What is known about usefulness, or that it is not evaluated. |
| Applicability | The conditions within which the finding is claimed. |
| Limitations | Unresolved effects and competing explanations. |

Entries are free text, and any may say "not evaluated"; they are not a controlled vocabulary. Use existing Decision Record, Specification, Test Evidence Report and Handoff artifacts where they fit. This guide adds no template, schema, state machine or registry.

# Source basis and limits

- NASA-STD-7009B, *Standard for Models and Simulations*, approved 2024-03-05. Full text was read for this guide. It separates verification (conformance to requirements and specifications, in implementation and solution aspects) from validation (accuracy of representation for the intended use), assesses results through several factors including input pedigree, uncertainty characterization and results robustness, and states that it sets no sufficiency levels, only that levels be determined and reported. Used as a methodological input, not a compliance regime.
- NIST/SEMATECH e-Handbook of Statistical Methods. Selected pages on experimental design and process modelling were read, including section 5.1.1 in full; no edition or date was visible on them. Used for design-of-experiments principles (objectives, factors and responses, blocking, sequential experimentation, retaining raw data, information obtained for a given experimental effort) and the caution that a high R² does not guarantee a good fit.
- Smith, J. E. and Winkler, R. L. (2006), *The Optimizer's Curse*, Management Science 52(3), 311–322, doi:10.1287/mnsc.1050.0451. Only the abstract (via Crossref) and bibliographic metadata were read; the publisher page was not accessible. The abstract supports the point that selecting the apparently best alternative from value estimates that are subject to error leads to expected disappointment even when the estimates are unbiased. The statement about exact deterministic evaluation in SI-06 is PG synthesis, not from this source.
- National Academies of Sciences, Engineering, and Medicine (2019), *Reproducibility and Replicability in Science*, doi:10.17226/25303. The report chapters could not be read (bot-protection stub or access refused). Only the National Academies news release of 7 April 2019, which states the report's definitions of reproducibility and replicability and its transparency recommendations, was read. It is a secondary source; the SI-09 distinctions attributed to it rest on that release, and the rest of the table is PG synthesis or NASA-STD-7009B.
- Beyond the sources named above, SI-06, SI-08 and SI-11 are PG synthesis in this guide's own wording and are not traced to external sources; treat them as proposals for Trial observation. Field evidence was a prompt for the guide, not a source of doctrine, and it does not support the wider SI-08 statements.
- Field evidence (illustrative, not authority): an electromagnetic-simulation project's documented separation of prescribed-vacuum results from unqualified plasma behaviour, and a frustrated-network project's documented findings that a decaying-trace explanation fits and that selected cases do not establish a general benefit. These informed examples and tests, not requirements.

# Terms used here

- "Verification" and "validation" in SI-05 carry their modelling-and-simulation meanings, locally and for this guide. Guide 06 owns the PG meanings, and a Guide 06 validation check is a narrower thing.
- "Independent confirmation" and "independent replication" mean evidence not used to form or select the hypothesis. They do not mean independent review in Guide 09's sense and confer no review authority, and they are not the registered "independent review recorded" or "verification recorded" claim-maturity values.
- The words "continue", "redirect", "suspend", "terminate" and "escalate" in SI-11 describe scientific judgement. They are not the registered disposition values.

# Review checklist

- The investigation type, and the claim type for each result, are stated where they matter.
- Evidence used to select a hypothesis is not presented as confirming it.
- Verification, validation, numerical accuracy and robustness are not conflated.
- A mechanism is not asserted beyond what discriminating evidence supports.
- The reproduction claimed is what was actually done, and what it establishes is stated.
- Negative, contradictory and inconclusive evidence that matters is preserved.
- Further work is justified by its effect on knowledge or a decision.
- No threshold, method or tool is imposed that the question did not require.

# Related documents

- 01 - Project Operating Doctrine
- 02 - Documentation Governance Guide
- 06 - Quality, Testing, and Evidence Guide
- 08 - Governed Work, Delegation, and Execution Guide
- 09 - Evidence Gates, Independent Review, and Readiness Guide
- Working Modes Reference
