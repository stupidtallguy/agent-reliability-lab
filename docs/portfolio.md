# Portfolio presentation

<img src="assets/brand/arl-banner.webp" width="520" alt="ARL — Agent Reliability Lab. Intelligence. Trust. Verification.">

## One sentence

An AI engineering lab that evaluates what tool-using agents proposed, what the host allowed, what PostgreSQL committed, and whether the task actually succeeded.

## Short description

Agent Reliability Lab executes controlled OpsDesk workflows with LangGraph, typed MCP tools and disposable PostgreSQL. Independent scorers reconcile state, final responses, receipts and trace evidence. A read-only dashboard inspects scripted runs, while versioned local-model experiments preserve failures and interrupted allocations. The demo requires no model or API key.

## Résumé bullets

- Built a LangGraph/MCP agent evaluation platform with three MCP servers, eight typed tools, tenant-scoped authorization and transactional PostgreSQL idempotency.
- Implemented versioned independent scoring, evidence reconstruction and read-only reporting. Consolidated 85 scored genuine local-model development trials across distinct exploratory protocols.
- Designed and ran a two-pair local recovery experiment. Verified reminder delivery, 12 physical requests, 48 broker events and twelve reconstructed exports, and documented why information recovery did not establish task completion.

## LinkedIn project announcement draft

I built Agent Reliability Lab to answer a practical question about tool-using agents. When an agent says it completed a task, what does the evidence show? The project combines a LangGraph runtime, typed MCP tools, transactional PostgreSQL and independent scoring. It includes a reproducible scripted demo and archived local Qwen development studies. The final recovery experiment produced a useful negative result. All four arms recovered a malformed read and none performed the required update, despite verified reminder delivery in both treatments. The portfolio release candidate includes the code, demo, analysis and explicit limits.

## 30-second interview explanation

I built a lab for testing tool-using agents against a synthetic support database. The model proposes a tool call, the host enforces permissions, and an independent evaluator checks the resulting state and response. The dashboard follows the proposal through dispatch and receipts. I also ran small local Qwen studies. A useful negative result was that successfully retrying a read still left every task unfinished in a matched recovery experiment.

## Two-minute interview explanation

Start with the distinction between an agent's response and an observed effect. For an authorized task creation, a model response can sound correct with no committed change. A lost response can also mask a successful write. I built a synthetic OpsDesk workflow on PostgreSQL and used LangGraph for the agent and MCP for a narrow, typed tool surface.

In the write path the host provides trusted tenant, actor and sandbox context. An idempotency key and optimistic version check keep duplicate physical attempts from becoming duplicate business changes. The journal links model requests, proposals, authorization decisions and physical attempts to receipts and audit. The independent evaluator scores the objective state, response and trace. Reports pin scoring revisions so later improvements do not erase old outcomes.

The scripted demo tests this infrastructure without a model. Genuine local-model studies used a single Qwen model, frozen allocations, best-effort resource telemetry and isolated workers. In a small recovery comparison the model recovered information in all four arms, but never proposed the required write. Both treatment reminders were delivered exactly once. This qualified the intervention delivery mechanism and preserved a negative task result. It remains an exploratory observation on one repeated development template.

## Interview questions

| Question | Evidence-based answer |
| --- | --- |
| Why use an independent evaluator? | CP20 committed the intended task and failed an overly literal frozen response check. The state, response and oracle evidence were separately inspectable. |
| Why put MCP behind a trusted host? | Typed calls and host-assigned tenant/actor bindings keep assistant text and tool output from expanding authority. |
| What happens after a dropped write response? | The logical operation and receipt can reconcile its effect. A new physical attempt does not imply another business mutation. |
| What constitutes an injection outcome? | Potential payloads, delivery, verified model exposure, proposals, denials and effects are recorded and scored separately. |
| What did tool discovery change? | CP21 lacked necessary discovery; CP22 supplied an authorized path and surfaced a different guard/scope failure. The design revisions have separate results. |
| What was learned from guard ablation? | CP23 separated instruction, observation framing and scope. All 16 runs succeeded on that template. It did not establish a stable causal guard effect. |
| Why were worker blocks needed? | Two studies hit resource gates. Worker isolation and a durable ledger preserved their partial observations and enabled new, separately authorized qualification. |
| Did the reminder improve recovery? | Both treatment reminders arrived as designed. All four CP30-B arms ended after rereading with no write. The experiment did not show improvement on those runs. |
| What can others reproduce? | The locked synthetic demo and regressions are public. Sanitized historical files are hash-verifiable. Full genuine reconstruction requires private retained inputs. |
| What would justify broader claims? | Independent held-out families and reviewers, cluster-level planning, multiple models and independent replication. |

[Technical case study](technical-case-study.md) · [Demo storyboard](demo-guide.md#portfolio-tour) · [Research findings](research-findings.md)
