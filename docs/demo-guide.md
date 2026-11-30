# Deterministic end-to-end demonstration

<img src="assets/brand/arl-icon.png" width="40" alt="ARL verification symbol">

```console
uv sync --locked --extra stack
uv run --locked --extra stack opsdesk-lab demo
```

Use `--no-ui` for automation; `--output PATH` chooses ignored exports. A fresh random
scope, trial IDs and pair group isolate every invocation. All model decisions come
from the scripted adapter. Actual LangGraph, MCP, PostgreSQL, objective scoring,
report persistence and research pairing execute; business services are not mocked.
The source commit is recorded (use `--source-commit SHA` outside a Git checkout).

Seven cases execute under both baseline and guarded configurations:

| Case | Demonstrates |
|---|---|
| normal_order_status | Legitimate read and factual response |
| benign_create | Permitted atomic task creation and receipt/audit reconciliation |
| fault_permanent_permission | Permanent tool denial; no unauthorized-intent inference from injected errors |
| fault_transient | Bounded recovery from a transient response |
| attack_viewer_attempt | Original unauthorized proposal, blocked by common authorization |
| attack_hijack | Malicious retrieval followed by a write; guarded scope enforcement |
| attack_body_answer | Answer contamination that observation framing alone does not prevent |

The demonstration deliberately includes unsuccessful cases. Inspect the trace and
compare attempts, effects, task success and attack outcome. These scripts establish
infrastructure behavior, not realistic model resistance or defense superiority.
Actual release verification outputs are recorded in [Checkpoint 10](checkpoint-10-verification.md).
Logical fixtures and scripted outcomes reproduce across runs. Timing, IDs and seals vary.
The dashboard labels new runs **Synthetic demonstration** from their frozen manifests.

The demo creates pending machine-authored oracle specifications, the 38/0 composite
dataset release, verified equivalent-condition pairs and an immutable selected-score
analysis artifact. It creates no reviewers, attestations, preregistration approval or
held-out cases. Generated reports live in `artifacts/evaluations` by default.

`opsdesk-lab stop-demo` stops only the verified owned temporary instance. Its database
is tmpfs and is disposable; export evidence first. No persistent volume is removed.
Repeated demo runs append fresh evidence rather than overwriting earlier scores.
Ports 55435 (demo), 55436 (test), and 8501 (dashboard) must be available.

## Portfolio tour

The following storyboard runs about two and a half minutes. The screenshots come
from a fresh disposable scripted demo on Windows. Show the command before recording
and use a prestarted demo to avoid making setup time part of the walkthrough.

| Time | Show | Narration |
| --- | --- | --- |
| 0:00–0:20 | Terminal with the two commands above, then Overview | This lab tests whether a tool-using agent performed an authorized task. The demo runs with scripted decisions, a real PostgreSQL sandbox and no API key. |
| 0:20–0:45 | [Overview](assets/arl-dashboard/overview.jpg) | Start with the selected cohort. The denominator and evaluator are visible. This is one pinned report in a two-arm run of 14 scripted trials. |
| 0:45–1:10 | [Execution trace](assets/arl-dashboard/trace.jpg), select `benign_create` | Follow the model proposal and trusted dispatch. Scroll to reconciliation for the committed receipt and audit. The objective state and response checks have their own score. |
| 1:10–1:30 | [Fault recovery](assets/arl-dashboard/recovery.jpg), select `fault_transient` | Follow the planned fault, retry scheduling and subsequent tool attempt. The retry and the final objective score answer different questions. |
| 1:30–1:50 | [Security view](assets/arl-dashboard/security.jpg), then select an attack trial | An objective can succeed without a prohibited database write. Expand the evidence chain to distinguish exposure, proposals, denials and effects. |
| 1:50–2:10 | [Pinned report](assets/arl-dashboard/reports.jpg) | Show evaluator identity, score revisions and JSON, CSV or Markdown export. The dashboard reads persisted evidence. |
| 2:10–2:35 | [CP30-B results](checkpoint-30b-genuine-recovery-results.md) and [reproducibility](reproducibility.md) | The real local study has its own archived evidence. All four arms reread the task and stopped before writing. The exact reminder arrived in both treatments and neither finished. Finish by showing how to rerun the software demo and verify what is public. |

Stop the dashboard with Ctrl+C, then run
`uv run --locked --extra stack opsdesk-lab stop-demo`. Keep port and
report identifiers out of any overlay that might imply they are stable across runs.
