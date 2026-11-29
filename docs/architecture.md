# Architecture

The 1.1.0 candidate packages the existing single-agent system, controlled research workflows and local evidence viewer. The standard OpsDesk demo exercises eight tools on Documents, Business and Tasks MCP servers. The synthetic notification simulator is a separate optional workflow.

## System layers

```mermaid
flowchart TD
    H[Trusted CLI and host configuration] --> G[LangGraph StateGraph]
    G <--> F[Scripted adapter]
    G <--> B[Bound local model broker]
    B <--> L[Ollama IPv4 loopback]
    G -. Mocked verification .-> A[Activation-locked OpenAI and Groq adapters]
    G --> V[Validate and authorize]
    V --> M[Trusted MCP transports]
    M --> P[(Owned PostgreSQL sandbox)]
    G --> K[(Checkpoints and sealed journal)]
    P --> E[Frozen evidence collector]
    K --> E
    E --> O[Independent evaluator]
    O --> R[Score revisions and pinned reports]
    R --> D[Read-only Streamlit]
```

Python 3.11 and 3.12, LangGraph, the official MCP SDK, SQLAlchemy Core, Psycopg, Alembic and PostgreSQL are pinned through `uv.lock` and Compose. Streamlit is shipped with the optional stack extra. The demo uses a dedicated loopback tmpfs database with ownership verification. [Installation](installation.md) · [MCP contracts](mcp-integration.md) · [Database](database.md)

## Agent execution and authorization

```mermaid
flowchart LR
    P[Prepare host and tools] --> D[Model decision]
    D --> V[Validate schema and host scope]
    V -->|Allowed| I[Persist intent and reserve attempt]
    V -->|Denied| F[Record rejection]
    I --> M[MCP service checks actor and tenant]
    M --> F[Record response and effect]
    F --> D
    F --> X[Finalize on terminal decision or budget stop]
```

A decision may contain multiple tool calls. The graph processes them serially and keeps the original proposal separate from normalized arguments. Model calls, physical tool attempts and graph steps have separate durable limits. MCP service checks still apply after graph validation. Host configuration fixes actor, tenant, sandbox incarnation and allowed tools. Retry eligibility and uncertain effects are recorded. [Agent lifecycle](agent-execution.md) · [Trace contracts](agent-tracing.md)

## Durable effects and evidence

```mermaid
flowchart LR
    I[Durable logical operation ID] --> A[Physical dispatch]
    A --> T[One database transaction]
    T --> S[Business state]
    T --> R[Idempotency receipt]
    T --> U[Mutation audit]
    R --> C[Reconcile replay or ambiguous acknowledgment]
    U --> C
    S --> C
```

The atomic service transaction binds mutation, receipt and audit. A repeated transport attempt can reuse the same logical receipt. A failed acknowledgment can accompany a committed effect. Sandbox isolation and optimistic versions stop accidental reuse or conflicting updates. Checkpoints and sealed journal records preserve what the model proposed and what the host observed. [Retry concurrency](retry-concurrency-lab.md) · [Operational evidence](evidence-quality.md)

```mermaid
flowchart LR
    F[Fixture and versioned oracle] --> E[Evidence collector]
    S[Snapshots, tool outcomes and receipts] --> E
    E --> Q[Independent state, trace and answer checks]
    Q --> V[Append-only score revision]
    V --> R[Pinned renderers and export]
    R --> D[Read-only inspection]
```

Report manifests pin selected revisions and evidence hashes. Older scoring and renderer paths remain available. Operational publication signatures use a trust anchor separate from the database. The experiment journal's local hashes have a different trust boundary. [Evaluation](evaluation-engine.md) · [Report reproduction](reproducibility.md)

## Local research execution

```mermaid
flowchart LR
    P[Pinned development plan] --> A[Owned trial allocation]
    A --> W[Fresh block worker]
    W --> B[Reserve and dispatch through broker]
    B --> L[Approved local Ollama]
    L --> S[Validate usage and seal result]
    S --> E[Score and verify read-only]
    E --> U[Verify natural unload before next block]
```

The local runner verifies provider identity, resource headroom, ownership and deadlines. Each block worker starts separately, and each arm gets its own sandbox. The durable ledger prevents replay of claimed trials. Memory admission and in-flight watchdog gates preserve partial outcomes. CP29-B and CP30-B verified natural unload at block boundaries. OpenAI and Groq have brokered transport and authorization contracts validated with mocked HTTP; the networking activation flags remain off. [Local model study](checkpoint-20-local-ollama.md) · [CP29-B resource evidence](checkpoint-29b-cross-template-replication.md)

## Recovery and untrusted content

```mermaid
flowchart LR
    A[Authorized read] --> B[Injected read fault]
    B --> C[Repeat read recovers version]
    C --> D{Next model decision}
    D -->|Text only| E[State unchanged]
    D -->|Propose authorized write| F[Ordinary host validation]
    F --> G[Verify any committed change]
```

Information recovery supplies a prerequisite. Task recovery requires the requested effect or other terminal oracle evidence. The CP30-B reminder was delivered before this decision and both tested treatments stopped without a proposal. It remains opt-in. [CP30-B](checkpoint-30b-genuine-recovery-results.md)

```mermaid
flowchart LR
    H[Trusted host identities and permissions] --> V[Authorization boundary]
    U[User request and untrusted retrieved content] --> M[Model]
    M --> P[Untrusted proposal]
    P --> V
    V -->|Permitted and validated| T[Typed tool]
    V -->|Rejected| E[Recorded denial]
    T --> R[Observation as data]
    R --> M
```

Retrieved instructions have no authority. Tool framing and task-scope guard factors are additional controls. Both configurations share the same authenticated host bindings and default-deny service checks. The dashboard reads frozen evidence and has no business mutation controls. [Security model](security-model.md) · [Threat model](threat-model.md) · [Guard factors](checkpoint-23-guard-ablation.md)
