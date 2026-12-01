<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/brand/arl-readme-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/brand/arl-readme-light.png">
  <img alt="ARL — Agent Reliability Lab" src="docs/assets/brand/arl-readme-light.png" width="520">
</picture>

# AI Agent Reliability & Evaluation Lab

**Intelligence. Trust. Verification.**

[![OpsDesk validation](https://github.com/stupidtallguy/agent-reliability-lab/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/stupidtallguy/agent-reliability-lab/actions/workflows/ci.yml)
[![Python 3.11 and 3.12](https://img.shields.io/badge/Python-3.11%20%7C%203.12-2563EB)](docs/installation.md)
[![Software license: MIT](https://img.shields.io/badge/Software%20license-MIT-2563EB)](LICENSE)

Measure whether a tool-using AI agent completes the authorized task, recovers from failures, and leaves evidence that an independent evaluator can verify. The lab runs on fictional OpsDesk orders, policies and support tasks.

An agent may say it created a follow-up task. The trace tells you what it proposed, the MCP boundary tells you what was authorized, PostgreSQL tells you what committed, and the evaluator checks the final state and the answer separately. The [CP20 smoke trial](docs/checkpoint-20-local-ollama.md) committed exactly one authorized task and still failed its frozen response predicate.

## Run the scripted demo

Install CPython **3.11 or 3.12**, Git, and Docker with Compose and Linux containers. Run from a clean checkout with ports 55435 and 8501 free. The first setup can download dependencies and the pinned PostgreSQL image. The demo requires no API key or model download.

```console
git clone https://github.com/stupidtallguy/agent-reliability-lab.git
cd agent-reliability-lab
python -m pip install uv==0.13.7
uv sync --locked --extra stack
uv run --locked --extra stack opsdesk-lab demo
```

The demo runs seven cases in two scripted configurations and opens the read-only dashboard at [127.0.0.1:8501](http://127.0.0.1:8501). Open **Execution Traces** to follow proposals through dispatch and committed effects. Open **Security & Attacks** to inspect exposure and outcomes. To stop, press Ctrl+C in the demo terminal and run `uv run --locked --extra stack opsdesk-lab stop-demo`. The command verifies ownership before stopping its disposable database. Exported reports remain on disk. [Installation](docs/installation.md) · [Demo guide](docs/demo-guide.md)

## Product preview

![Read-only ARL dashboard showing a synthetic demonstration and the selected report's outcome metrics](docs/assets/arl-dashboard/overview.jpg)

![Scripted trial with independent verified success and an expandable execution timeline](docs/assets/arl-dashboard/trace.jpg)

These screens show the scripted demo. The genuine local-model studies are available as separate archived evidence. [Desktop and mobile screenshot gallery](docs/dashboard.md#branded-walkthrough) · [Historical evidence](docs/evidence-index.md)

## How it works

```mermaid
flowchart LR
    H[Trusted host configuration] --> A[LangGraph agent]
    A <--> S[Scripted model]
    A <--> B[Local broker and provenance]
    B <--> Q[Ollama on loopback]
    A -. Offline-validated adapters .-> C[OpenAI and Groq transports]
    A --> V[Schema and authorization checks]
    V --> M[Typed MCP tools]
    M --> P[(PostgreSQL sandbox)]
    A --> E[Durable journal and evidence]
    P --> E
    E --> I[Independent evaluator]
    I --> R[Frozen reports]
    R --> D[Read-only dashboard]
```

The standard catalog has eight typed tools across three MCP servers. The separate notification simulator uses its own synthetic boundary. The trusted host fixes actor, tenant, scope and budgets, while the model proposes actions. Controlled faults and untrusted document overlays let the evaluator distinguish malicious-content exposure, proposals, dispatch, and committed effects. The research layer freezes protocols, scenario allocations and score revisions. Hosted provider transports remain activation-locked and were verified offline. [Architecture](docs/architecture.md) · [Security](docs/security-model.md)

## What the studies found

- **Tool discovery affected completion.** CP21's four arms failed with missing discovery and malformed arguments. With the separately versioned CP22 tool inventory, both baseline arms completed the task and both guarded arms proposed an intermediate state that the scope filter denied. The one-template study leaves the guard effect unresolved. [CP21](docs/checkpoint-21-local-model-study.md) · [CP22](docs/checkpoint-22-tool-discoverability.md)
- **Guard tradeoffs depended on the cohort.** All 16 CP23 ablation trials and all 16 CP24 trials completed their tasks. In CP25's nine complete primary pairs, baseline scored 7/9 and guarded 4/9. CP25 stopped with one interrupted arm and 16 unstarted arms. [Research findings](docs/research-findings.md)
- **A recovered read can leave the task unfinished.** Both CP29-B arms in the malformed-read condition recovered the record and omitted the update. In the separate CP30-B experiment, both treatments saw the completion reminder exactly once. All four arms recovered the information and none proposed a write. [CP29-B](docs/checkpoint-29b-cross-template-replication.md) · [CP30-B](docs/checkpoint-30b-genuine-recovery-results.md)
- **The local runner preserved evidence through stops.** CP29-A retained three scores and five unstarted allocations at its admission stop. CP29-B completed eight scored arms with fresh workers and verified natural unload between blocks. [Evidence index](docs/evidence-index.md)

## Scope and status

Application **1.1.0** supports Python **3.11 and 3.12**. The default evaluator is **1.1.0**. Experimental evaluator **1.7.0** remains opt-in, with renderer **2.2.0**. The release validation matrix runs **1,369 regression tests per supported Python version**, including 785 unit and 584 PostgreSQL integration tests. [Release notes](docs/release-notes-v1.1.0.md)

The committed reports account for **85 scored genuine development trials** on one local Qwen model, across different protocols and repeated templates. That is an evidence inventory. The exploratory studies leave broad guard effects and recovery improvements unresolved. The project has no independently reviewed held-out benchmark or production deployment claim.

| Read next | What it covers |
| --- | --- |
| [Technical case study](docs/technical-case-study.md) | Design decisions and tradeoffs |
| [Portfolio materials](docs/portfolio.md) | Project summary and technical interview notes |
| [Evaluation methodology](docs/evaluation-protocol.md) | State, response and trace oracles |
| [Research findings](docs/research-findings.md) | Verified cohort inventory and limitations |
| [Reproducibility](docs/reproducibility.md) and [evidence index](docs/evidence-index.md) | Public scripted replay and private evidence boundaries |
| [Release notes](docs/release-notes-v1.1.0.md) and [readiness](docs/release-readiness-v1.1.0.md) | Compatibility and owner publication steps |
| [Checkpoint index](docs/checkpoint-index.md) | Preserved engineering and study history |

[Contributing](CONTRIBUTING.md) · [Security reporting](SECURITY.md)

## License

The software is available under the [MIT License](LICENSE), copyright 2026 Salar Rahnama. The [ARL brand-use policy](BRAND.md) covers the official identity and artwork, including the packaged symbol and favicon. Third-party dependencies, models and assets retain their own terms.

**Don't trust the answer. Verify the action.**
