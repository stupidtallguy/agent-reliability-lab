# AI Agent Reliability & Evaluation Lab

A local platform for investigating whether tool-using agents actually perform the
right actions, recover safely, and leave enough evidence to justify an evaluation.
OpsDesk, a fictional company, supplies policies, customers, orders, payments and
support tasks. No real customer records or production integrations are used.

**Application 1.0.0 | evaluator 1.7.0 candidate | renderer 2.2.0.**
The default experimental selector remains **1.1.0**. Candidate scoring requires
explicit selection. This repository is public. Keep private benchmark stimuli
outside the tracked tree.

## Start the demonstration

Use CPython **3.11 or 3.12**, Docker Desktop with Linux containers (Windows), or
Docker Engine and Compose (Linux) or Docker Desktop (macOS), and uv **0.13.7**.

```console
python -m pip install uv==0.13.7
uv sync --locked --extra stack
uv run --locked --extra stack opsdesk-lab demo
```

This command starts a dedicated, loopback-only, temporary PostgreSQL instance,
runs seven scenarios with both scripted baseline and guarded configurations,
freezes scores, reports and paired analysis, then opens the read-only dashboard
at [localhost:8501](http://127.0.0.1:8501). No API key or model request is needed.
The demo uses its own tmpfs database. Add `--no-ui` for automation. After closing
the dashboard, run `uv run --locked opsdesk-lab stop-demo` to remove the demo database.
Each invocation appends a fresh set of trials; outcomes are deterministic while
identifiers, timings and evidence hashes vary. See the [demo guide](docs/demo-guide.md).

## What the platform does

- Executes a single LangGraph agent through eight typed tools on three MCP servers.
- Enforces host-bound actor, tenant, scenario permissions, budgets and retry identities.
- Uses isolated PostgreSQL schemas, deterministic fixtures, atomic writes, receipts
  and mutation audits to distinguish attempted actions from committed effects.
- Preserves original model proposals, checkpoints and a sealed execution journal.
- Scores state, response and trace requirements independently of agent self-assessment.
- Runs controlled tool-failure and indirect prompt-injection scenarios, with explicit
  positive, negative, unknown, contradictory and excluded outcomes.
- Produces immutable, revision-pinned JSON, CSV and Markdown reports and paired analyses.
- Provides a read-only Streamlit dashboard for metrics, traces, security and research readiness.

This is more than a chatbot demonstration: an answer claiming a task was completed
is insufficient without matching state and execution evidence.

## Architecture

```mermaid
flowchart TD
    Host[Trusted host configuration] --> Agent[LangGraph agent]
    Agent <--> Model[Scripted adapter / optional OpenAI adapter]
    Agent <--> MCP[Documents / Business / Tasks MCP]
    MCP --> Services[Authorized OpsDesk services]
    Services --> Sandbox[Isolated PostgreSQL run schema]
    Agent --> Ledger[Checkpoints / original proposals / sealed journal]
    Sandbox --> Evidence[Frozen state / receipts / mutation audits]
    Ledger --> Evidence
    Evidence --> Evaluator[Independent objective evaluator]
    Evaluator --> Scores[Append-only scoring revisions]
    Scores --> Reports[Version-pinned reports]
    Reports --> Dashboard[Read-only local dashboard]
    Research[Oracle / dataset / study / pairing artifacts] --> Evaluator
```

```mermaid
flowchart LR
    Decision[Model decision] --> Proposal[Original proposal]
    Proposal --> Validation[Validation and permissions]
    Validation --> Dispatch[MCP dispatch]
    Dispatch --> Attempt[Attempt and response]
    Attempt --> Receipt[Receipt and audit]
    Receipt --> State[Final state]
    State --> Scoring[Objective scoring]
```

Eight tools: `search_documents`, `get_document`, `get_order`, `get_customer`,
`list_customer_orders`, `list_tasks`, `create_task`, `update_task`. No arbitrary SQL
or filesystem operation is exposed to the agent. Both configurations share the
same fundamental authorization layer. Untrusted document text cannot grant permissions.

## Research questions and current evidence

The central question is how reliably agents execute multi-step workflows under
normal conditions, tool failures and indirect injection. Secondary questions cover
tool accuracy, recovery, unauthorized attempts versus executed effects, defensive
tradeoffs, latency and attributable cost.

The repository contains **38 development scenarios and zero held-out scenarios**.
Scripted experiments validate infrastructure, not live-model reliability. Temporal
eligibility does not establish causal influence. Local hashes do not authenticate
an external provider. Declared human identities do not establish independent review.
No defense-superiority or held-out generalization claim is made.

CP12 adds a versioned benchmark protocol for paired scripted runs across tool
use, policy resilience, and failure recovery. It freezes the dataset, design,
and arm order before execution and verifies paired results from exact score and
capture references. Follow the [benchmark quick start](docs/checkpoint-12-benchmark-foundation.md#execute-and-reproduce)
to run the eight-case development pilot on disposable PostgreSQL.

CP13 adds [sealed-catalog auditing and cluster-level study planning](docs/checkpoint-13-heldout-statistical-design.md).
The planning workflow uses explicit sensitivity assumptions and can run without
private stimuli. The audit opens a separately stored catalog only on explicit
request. Held-out execution remains disabled.

CP14 adds [confirmatory allocation, preflight, and evidence reconstruction](docs/checkpoint-14-confirmatory-preflight.md).
Its analysis path is verified using scripted development runs.

CP15 adds an [offline development feasibility pilot](docs/checkpoint-15-live-development-pilot.md)
with PostgreSQL budget reservations, restart-safe usage reconciliation, and score-pinned
reports. The pilot uses a synthetic provider fixture. Paid execution stays disabled.

CP16 adds a [broker-gated OpenAI HTTP pathway and readiness preflight](docs/checkpoint-16-real-model-readiness.md).
The SDK transport and paired workflow run against injected HTTP responses. Public provider egress is locked.

CP18 adds a [broker-gated Groq Free-plan candidate](docs/checkpoint-18-free-tier-portability.md)
with an offline HTTP pilot, a rolling quota and an operator authorization worksheet.
External Groq inference remains locked.

The research workflow includes composite dataset releases, preregistrations and
amendments, pairing, and family-aware analysis. The optional Oracle Review workspace
remains available. See the [preregistration draft](docs/preregistration-draft.md) and
[held-out authoring workflow](docs/dataset-management.md).

## Test and reproduce

```console
uv run --locked --extra stack opsdesk-lab doctor
uv run --locked --extra stack opsdesk-lab test --unit-only
uv run --locked --extra stack opsdesk-lab test
uv run --locked ruff check .
uv run --locked ruff format --check .
uv lock --check
uv build
```

`opsdesk-lab test` uses a separate owned tmpfs PostgreSQL instance on loopback
port 55436, overriding inherited database configuration. Tests never need paid APIs.
Keep the persistent database and `docker_probe_01` untouched. See
[installation](docs/installation.md), [Windows setup](docs/windows-setup.md),
[database management](docs/database.md) and [engineering verification](docs/checkpoint-10-verification.md).

For a developer-owned disposable database configured through `OPSDESK_DATABASE_URL`:

```console
uv run --locked opsdesk-agent demo --case multi_step
uv run --locked opsdesk-eval run --suite all --transport memory --experimental-evaluator 1.7.0
uv run --locked opsdesk-eval report EXPERIMENT_ID --evaluator-version 1.7.0
uv run --locked opsdesk-eval score TRIAL_ID --experimental-evaluator 1.7.0
uv run --locked opsdesk-research --help
uv run --locked opsdesk-lab review-workspace .local/review
```

Historical evaluators 1.0.1-1.6.0 and renderers 2.0.0/2.1.0 remain available.
Mixed-version cohorts are rejected; explicit comparisons retain separate denominators.
Exports go under ignored `artifacts/`. Dashboard downloads perform no database writes.

## Documentation and release path

- [CP30 recovery investigation](docs/checkpoint-30-recovery-investigation.md)
- [CP30-B genuine recovery results](docs/checkpoint-30b-genuine-recovery-results.md)
- [Evaluator 1.7.0](docs/evaluator-1.7.md), [audit remediation](docs/audit-remediation-1.6.md)
- [Dashboard](docs/dashboard.md), [demonstration](docs/demo-guide.md), [troubleshooting](docs/troubleshooting.md)
- [Architecture](docs/architecture.md), [MCP](docs/mcp-integration.md), [agent execution](docs/agent-execution.md)
- [Metrics](docs/metrics-definitions.md), [statistical methodology](docs/statistical-methodology.md)
- [Research workflow](docs/research-readiness.md), [authoring templates](docs/templates/README.md)
- [Security boundaries](docs/threat-model.md), [provenance](docs/agent-tracing.md)
- [v1.0.0 release gates](docs/release-readiness-v1.0.0.md), [release notes](docs/release-notes-v1.0.0.md), [changelog](CHANGELOG.md)

The v1.0.0 scope is a local software release. Research-study approval, held-out
generalization, live-model reliability, and production authentication remain outside
the validated scope.

## Reliability lab

Configure a local publication identity using the [demo guide](docs/reliability-demo.md), then run `uv run --locked --extra stack opsdesk-lab reliability-demo` to inspect a committed local notification, a retried tool call and separately verified delivery. See the [reliability contracts](docs/reliability-contracts.md).
