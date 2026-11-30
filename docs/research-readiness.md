# Research readiness

The 1.1.0 release candidate contains working development research infrastructure. The [85 scored genuine trials](research-findings.md) come from small local Qwen cohorts with overlapping templates. Independent human benchmark review and held-out execution have not occurred.

## Implemented and verified

- Versioned synthetic fixtures and versioned state, response and trace oracles.
- Oracle approval and amendment schemas with explicit declaration provenance. A machine or self-issued declaration does not establish independent review.
- Frozen development protocols, compatible pair selection, score revision pins and reproducible reports.
- Composite dataset snapshots, artifact sealing and cross-partition overlap audits. The original composite release contains 38 development cases and zero held-out.
- Confirmatory allocation and power-planning infrastructure that uses the template family as the statistical unit and retains the assumption and uncertainty record.
- Physical request and deadline accounting, local identity/resource gates, interrupted-run evidence and block reconstruction.
- Deterministic mock validation for external adapters. The OpenAI and Groq activation locks remain disabled.

The demo exposes seven matched scenario conditions with pinned evaluator 1.7.0 output. The software still defaults to evaluator 1.1.0. Candidate 1.7.0 requires complete implementation, dataset and experimental-unit identity. Unknown pairs remain distinct from excluded and inapplicable pairs. Reused trial identities cannot inflate sample size. [Statistical methodology](statistical-methodology.md) · [Evaluator 1.7.0](evaluator-1.7.md)

## Optional research after the software release

A confirmatory study would need independently authored and reviewed held-out templates, credible template-disjoint sampling, an explicit meaningful effect, a justified precision and power plan and a separate authorized execution. Broader guard/recovery conclusions would need distinct task families and more than one model. Private inputs must stay sealed outside Git. A lexical leakage pass is evidence of the automated checks it performs.

The [preregistration draft](preregistration-draft.md) leaves unsupported scientific assumptions open. `opsdesk-lab review-workspace` exports templates and authoring guidance. `opsdesk-research validate FILE` checks contract structure without database writes. Registration and external execution require their own authorization. See the [release checklist](release-readiness-v1.1.0.md) for the engineering acceptance gates.
