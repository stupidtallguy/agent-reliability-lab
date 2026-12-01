# Agent Reliability Lab v1.1.0 — Evidence-Driven AI Agent Evaluation

<img src="assets/brand/arl-icon.png" width="48" alt="ARL verification symbol">

**Don't trust the answer. Verify the action.** Agent Reliability Lab measures whether a tool-using agent completed an authorized task and shows the evidence behind the result. The credential-free scripted demo uses scripted model decisions in fourteen scored trials across seven matched cases. It requires no provider account, API key, or model download.

Stateful LangGraph orchestration uses three MCP servers with eight standard typed tools. PostgreSQL provides transactional execution, isolated sandboxes, idempotency receipts, and audit records. The evaluator independently checks state, trace, and response. The read-only dashboard separates model proposals, authorization, fault injection, dispatch, and committed effects.

## Changes since 1.0.0

- Versioned benchmark catalogs, sealed-partition contracts, experimental allocation and cluster-level statistical planning.
- Durable PostgreSQL physical-call accounting, broker-bound provider authorization and evidence replay. OpenAI and Groq adapters were verified offline and external activation remains disabled.
- Native loopback Ollama research with exact model identity, exclusive inference and natural-unload block execution. Interrupted runs retain unstarted slots.
- Development studies on tool discovery, guard components, controlled faults and task recovery. CP30-B found that both treatments received the configured reminder and neither completed the task. Both controls failed the same final-state check.
- A clearer public start page, navigation through architecture and checkpoints, an evidence index with sanitized exports, a case study and portfolio materials.
- Selected trial provenance and model identity in the existing read-only dashboard.
- Official ARL artwork in the dashboard and repository, with packaged offline
  symbol and favicon assets and a [new screenshot gallery](dashboard.md#branded-walkthrough).
- [MIT-licensed software](../LICENSE) and a separate [ARL brand-use policy](../BRAND.md)
  for official artwork. Both notices ship with the distributions.
- An explicit source-distribution allowlist excludes private worktrees and
  ignored evidence directories from builds.

## Compatibility and upgrade

1.1.0 is the application version. The default evaluator stays 1.1.0. Optional experimental evaluator 1.7.0 and renderer 2.2.0 retain their contracts. CP31 adds no database migration, dependency changes, breaking API changes or scoring changes. Use the original evaluator and renderers for frozen historical outputs.

Install with CPython 3.11 or 3.12, uv 0.13.7 and Docker Compose. Existing checkouts should resynchronize using `uv sync --locked --extra stack`. Start with a fresh scripted demo and keep persistent research stores separate. [Installation](installation.md) · [Demo](demo-guide.md)

## Local-model findings and public evidence

The genuine local Qwen3.5 4B studies account for **85 scored development trials** across distinct protocols. This count is an evidence inventory. In CP30-B all four arms recovered the information and none completed the required write, including both arms that received the recovery reminder. The public evidence package contains **12 sanitized trial records** from CP29-B and CP30-B with checksums. The exploratory studies use one model and overlapping development templates. Held-out validation, independent benchmark review and production certification remain outside the verified release scope. [Findings](research-findings.md) · [Public evidence](evidence/README.md)

## Validation and distributions

The Windows and hosted Linux release matrix runs **1,369 regression tests per supported Python version** (785 unit and 584 PostgreSQL integration). macOS remains unvalidated. Release assets include a wheel, a source distribution and `SHA256SUMS.txt`. [Release checklist](release-readiness-v1.1.0.md) · [CI lock investigation](release-ci-lock-investigation-v1.1.0.md)
