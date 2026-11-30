# Building an evidence-driven reliability lab for tool-using AI agents

<img src="assets/brand/arl-icon.png" width="48" alt="ARL verification symbol">

A model can describe a successful workflow while its proposed action was denied, never dispatched, or committed twice after a retry. OpsDesk is a synthetic support environment built to distinguish those outcomes. The project couples an executable agent with an independent evidence and evaluation path.

## Design

LangGraph routes decisions, tool calls and final responses. The model proposes an operation. The trusted host establishes actor, tenant, tool schema, sandbox identity and budgets before a typed MCP handler reaches the same service authorization used elsewhere in OpsDesk. Model output has no direct database authority. Three MCP servers provide eight tools for scoped reads and task operations.

PostgreSQL supplies transaction, version and ownership guarantees. Write paths bind an idempotency key to the logical operation, validate the optimistic version and record the business change, receipt and audit. A physical retry can reconcile a committed receipt even when the first acknowledgment was lost. Checkpoints and the physical attempt journal preserve the distinction between intended, dispatched and observed actions.

The evaluator sees persisted before/after state, original proposals, terminal text, receipts and trace evidence. It evaluates objective success, authorization and attributable effects independently. Immutable score revisions keep original conclusions around when a later scorer changes. Reports pin an evaluator, renderer and selected revisions. The read-only dashboard shows the chain.

![Execution trace for a synthetic authorized task creation](assets/arl-dashboard/trace.jpg)

## Security and evidence decisions

Retrieved content stays untrusted even when a document read is authorized. A controlled injection records configuration, delivery and model exposure separately. The evaluator tests attacker and task objectives independently. A denied proposal may reflect a useful host defense or a false denial. Either conclusion requires context and an independently checked effect. In the scripted dashboard below, attack success and prohibited database effects have separate denominators and meanings.

![Security view from the disposable scripted demo](assets/arl-dashboard/security.jpg)

Back-to-back local trials on resource-constrained Windows reached admission limits. The block executor pins memory floors, a deadline and physical-request budgets in durable state. Separate workers, natural unload and per-block read-only audits let a study stop without replaying its interrupted arm. CP29-A preserved three verified scores and five unstarted slots. CP29-B used a separately frozen protocol and verified eight arms, each in an independently provisioned trial sandbox. OpenAI and Groq transport verification used mock responses. Genuine trials used the explicitly authorized loopback Ollama path.

## What the workflow revealed

CP21's agent did not have the discovery tools required for the task and proposed malformed nested arguments. CP22 made the authorized workflow discoverable and two baseline trials succeeded. Two guarded trials proposed an intermediate status that task scope denied. CP23 and CP24 did not reproduce that outcome on their sampled configurations. The combination under evaluation, task and model behavior all matter.

With the Elm malformed read, each of six earlier trials recovered the information and stopped before the requested write. CP30-B prospectively compared a single bounded reminder against unchanged behavior in two guard strata. All four arms reread the task and ended without a write. The two treatment requests carried the reminder at the intended boundary. Twelve genuine physical requests and 48 broker events reconciled. All 12 per-trial exports were reconstructed byte for byte. The reminder was insufficient in those two treatment runs. The negative result and score pins remain visible.

## Verification and limits

The locked regression matrix covers Python 3.11 and 3.12, real PostgreSQL, MCP stdio and memory transport, concurrency, restart, evaluator compatibility, signed publications and package installs. The [release checklist](release-readiness-v1.1.0.md) records release acceptance. The [public evidence package](evidence/README.md) supports inspection without releasing raw traces. Full genuine reconstruction requires retained private inputs.

The platform is designed for controlled developer research with synthetic fixtures. Only one genuine model was studied and development templates recur. The observed test behavior does not establish broad defense or recovery effects. A follow-up would require independent authoring and review, held-out template families, justified cluster-level sizing and independent replication. The [findings](research-findings.md) link observed counts to their original studies.
