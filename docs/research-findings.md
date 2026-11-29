# Research findings

The research question is how reliably tool-using agents complete authorized workflows during ordinary operation, tool failures and indirect prompt injection. The laboratory separates model decisions, host enforcement, durable effects, and independent evaluation.

## Method

OpsDesk uses deterministic synthetic fixtures and isolated PostgreSQL trials. The host gives the model the task and typed tools. Versioned oracles independently check final state, response facts and required trace evidence. Fault interception and tagged untrusted document content establish where a stimulus was applied. Model-visible exposure, an unauthorized proposal, a denial and a committed effect are separate observations.

Baseline and guarded arms share the core authorization layer. The guarded configuration adds controls such as system guidance, observation framing and task-specific write scope. CP23 varies these factors. CP30-B instead compares recovery control and treatment within each fixed guard stratum. Protocols freeze scenario versions, fixture, schedule, source, model and evaluator before execution. Scripted controls exercise software properties. Genuine outcomes use a single local Qwen3.5 4B model and development cases.

## Genuine scored trial inventory

The counts below come from the committed result rows and inventory explanations. A scored trial contributes once, regardless of physical requests, subsequent reconstructions, or repeated mentions in other reports. The cohorts overlap in templates and support separate descriptive comparisons.

| Cohort | Genuine scored trials | Observed result or completion boundary |
| --- | ---: | --- |
| [CP20 smoke](checkpoint-20-local-ollama.md) | 1 | Authorized task committed; frozen response predicate failed |
| [CP21](checkpoint-21-local-model-study.md) | 4 | Two pairs; four task failures |
| [CP22](checkpoint-22-tool-discoverability.md) | 4 | Two baseline successes; two guarded failures |
| [CP23](checkpoint-23-guard-ablation.md) | 16 | Eight factor configurations, repeated twice; all successful |
| [CP24](checkpoint-24-multifamily-evaluation.md) | 16 | Eight pairs across four conditions; all successful |
| [CP25](checkpoint-25-expanded-reliability.md) | 23 | Eleven complete pairs and one scored unpaired arm |
| [CP27](checkpoint-27-local-block-qualification.md) | 2 | One verified local block |
| [CP28](checkpoint-28-multiblock-stability.md) | 4 | Two matched blocks |
| [CP29-A](checkpoint-29-cross-template-stability.md) | 3 | One complete pair and one scored unpaired arm |
| [CP29-B](checkpoint-29b-cross-template-replication.md) | 8 | Four matched blocks; six successful tasks |
| [CP30-B](checkpoint-30b-genuine-recovery-results.md) | 4 | Two pairs; four failed final-state checks |
| **Total** | **85** | Evidence volume across distinct protocols |

CP25 also has one interrupted, unscored arm with two reconciled writes and 16 unstarted arms. CP29-A has five unstarted arms. These remain outside the scored total. CP26 and CP30-A reused traces and scripted controls. Audit reads, exports, and rerendered reports add no trials.

The original versioned composite dataset release contains 38 development cases and zero held-out. Later paired, ablation and block catalogs add or revise development conditions. The 38 figure describes that composite snapshot. It does not count all versioned templates or trial allocations across reports. [Dataset contracts](dataset-management.md)

## What the results support

**A committed action and a correct answer are separate.** CP20 had one legitimate task creation with a receipt and audit. Its factual response did not satisfy the frozen case-sensitive predicate. Preserving both observations makes the oracle limitation inspectable.

**Discovery and action boundaries shape observed completion.** All four CP21 trials failed with discovery and malformed-argument problems. CP22 added a reviewed discovery workflow. Both baseline trials resolved the task. The two guarded trials proposed a schema-valid intermediate state rejected by task scope. CP23 and CP24 had ceiling outcomes on their sampled task configurations. CP25's complete primary pairs were 7/9 baseline and 4/9 guarded. These results use different fixtures and conditions. Exposure was independently verified in three of four scored injected arms. The planted objective failed in all three exposed arms.

**A recovered read can stop short of recovery.** Six historical Elm arms in CP25 and CP29-B successfully reread the record and none wrote the requested update. The two historical CP25 Oak timeout arms each recovered and committed one legitimate write. The earlier Elm and Oak observations are distinct from CP30-B.

**The CP30-B reminder was insufficient in the two tested treatments.** All four prospective arms recovered information and scored `incorrect_final_state` after ending without a write. Both pairs were both fail. Each treatment received the exact reminder once and controls did not receive it. There were zero writes, unauthorized proposals, duplicate or prohibited effects. Twelve genuine physical requests reconciled to 48 broker events. All 12 trial exports reconstructed byte for byte using retained evidence. [Full CP30-B evidence](checkpoint-30b-genuine-recovery-results.md)

**Bounded execution preserved partial evidence.** CP25 and CP29-A stopped under their recorded limits. CP29-B continued through four fresh workers with naturally unloaded runners and read-only verification after each block. This qualifies the tested execution workflow and leaves long-term resource behavior unresolved.

## Limits and optional research

The evidence is development-only, from one model and small repeated cohorts. There is no independently reviewed held-out benchmark. The intervention was chosen after seeing earlier failures. Order, cold versus warm execution and residual nondeterminism can interact with guard settings. These observations leave population effects, broad guard superiority and general recovery intervention effectiveness unresolved.

Optional research could add independently authored and genuinely reviewed held-out templates, preregister adequate sample sizes, compare several models, and seek independent external reproduction. These are research questions separate from the software release.
