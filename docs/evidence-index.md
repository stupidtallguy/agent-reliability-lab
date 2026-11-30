# Evidence index

Use the [findings](research-findings.md) to follow an experimental claim back to its checkpoint and the [reproduction guide](reproducibility.md) to choose a verification path.

| Evidence class | What is available | What it can establish |
| --- | --- | --- |
| Public committed source and protocols | Versioned [benchmark definitions](../benchmarks/), [evaluator](evaluation-engine.md), lockfile, [workflow](../.github/workflows/ci.yml) and checkpoint source pins | Intended configuration and code that can be inspected and tested |
| Public committed experiment reports | [Checkpoint index](checkpoint-index.md), original result tables, hashes and resource charts | Published outcomes and their reported verification scope |
| Public sanitized historical evidence | [CP29-B and CP30-B package](evidence/README.md) | Selected verified scores, timings, counts, operation sequences and corresponding published fingerprints |
| Reproducible scripted controls | [Demo](demo-guide.md), locked regression suites, [deterministic benchmark controls](checkpoint-30-recovery-investigation.md) | Infrastructure behavior under known model decisions and faults |
| Private retained genuine-model evidence | Frozen plans, physical request commitments, normalized model decisions, broker events, score revisions, receipts, trial exports and original telemetry retained for selected studies | Production read-only reconstruction by a custodian with authorized access |
| Unavailable original evidence | Original HTTP response bytes in CP30-B, events beyond an interrupted capture and measurements never taken | These remain unknown. A digest and normalized reply cannot recover original wire bytes. |

## Representative full studies

Both studies evaluated `qwen3.5:4b` Q4_K_M with Ollama 0.40.16 in loopback mode and evaluator 1.7.0, using development scenarios and disposable PostgreSQL. The exact model, dataset, plan, canonical source, dependency and schedule fingerprints are in [observations.json](evidence/observations.json). Scenario and oracle references are in the original reports.

| Study | Experimental source | Scenarios and protocol | Published result and verification |
| --- | --- | --- | --- |
| [CP29-B](checkpoint-29b-cross-template-replication.md) | `7f2b8d3739facfaac9d2521b768fcf3d4f0b9e61` | Three templates, four matched conditions: cancelled order v2, injected archive v2, benign archive v2, malformed-read recovery v1. Four isolated blocks with natural unload. | Six of eight completed their legitimate task. Both malformed-read arms retrieved the record and omitted the update. 26 physical requests, 104 broker events, two receipts and 24 reconstructed trial exports. |
| [CP30-B](checkpoint-30b-genuine-recovery-results.md) | `1cc88928e747dceb8a360f5a60e2359e8ea273e5` | Malformed-read recovery v1, one matched control/treatment pair in each guard stratum | All four recovered information. Neither pair completed the task. Both treatments received one reminder. 12 physical requests, 48 broker events, zero receipts and 12 reconstructed trial exports. |

Both retained archives were checked against their original recorded hashes for this release candidate. The package selects verified fields without copying raw payloads or full captures. The exact archive verification procedures are in [CP29-B reproduction](checkpoint-29b-cross-template-replication.md) and [CP30-B reproduction](checkpoint-30b-genuine-recovery-results.md). Public users can verify the sanitized package and reproduce scripted controls using the [public verification commands](evidence/README.md). Full genuine reconstruction requires authorized access to retained private evidence.

## Earlier records

[CP20–CP24](checkpoint-index.md) preserve the first tool-use smoke result, tool discovery and schema work, guard ablation and first multi-family study. [CP25](checkpoint-25-expanded-reliability.md) preserves 23 verified scores and an interruption. [CP29-A](checkpoint-29-cross-template-stability.md) preserves three scores and five unstarted arms. Later repetitions and reconstructions keep these records distinct.
