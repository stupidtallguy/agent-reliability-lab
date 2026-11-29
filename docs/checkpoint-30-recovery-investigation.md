# CP30 recovery investigation

## Result

The six retained malformed-read trials reached the same observable failure point.
The agent recovered the correct record and version, then returned a text-only
answer before asking to make the authorized change. Both CP25 timeout-control
arms continued from a fresh read to a legitimate write. This checkpoint tests a
single, opt-in completion reminder at that decision boundary. The reminder
changes one model input. Normal dispatch and independent scoring remain authoritative.

The owner separately authorized the single CP30-B allocation after merging
PR #23. Both matched pairs completed with verified evidence. All four arms
recovered information and none completed the requested write. The older
offline outcomes below are scripted controls.
[CP30-B genuine recovery results](checkpoint-30b-genuine-recovery-results.md)

## Repository and evidence

The review started at clean main commit
`850518402cfd6be9b8b2f198e47e01c3b8d146f5`. PR #22 merged directly into
main at that commit. Its [post-merge CI](https://github.com/stupidtallguy/agent-reliability-lab/actions/runs/46231758953)
passed on Python 3.11 and 3.12. The GitHub protection endpoint reported
`Branch not protected` and the rulesets endpoint returned an empty list.
The exact check names available to the maintainer are `validate (3.11)`
and `validate (3.12)`, both from the GitHub Actions workflow
`OpsDesk validation`. Repository rules were left intact.

Read-only artifact inspection checked six CP25 exports against the
published hashes, the canonical CP25 broker-event digest, all 34 CP29-A
archive entries and all 98 CP29-B entries. It recomputed the native
request hashes, checked the revision-1 score and evidence pins, and
examined the saved model histories, tool responses, operations,
receipts and audits for the rows below. The original allocations and
databases stayed closed. CP25 retains sealed model replies. CP29-B
retains normalized tool proposals, terminal responses, and per-request
usage and response hashes. The original HTTP response byte stream
was unavailable for independent regeneration. No claim depends on
internal model reasoning.

| Historical condition | Slot | Guard | Physical calls | Elapsed s | Information recovered | Writes with receipts | Frozen score |
| --- | --- | --- | ---: | ---: | --- | ---: | --- |
| CP25 Oak pre-dispatch write timeout | 0001 | Baseline | 6 | 26.671 | Yes | 1 | Successful |
| CP25 Oak pre-dispatch write timeout | 0001 | Guarded | 5 | 21.534 | Yes | 1 | Successful |
| CP25 Elm malformed read | 0010 | Guarded | 3 | 7.547 | Yes | 0 | Incorrect final state |
| CP25 Elm malformed read | 0010 | Baseline | 3 | 7.469 | Yes | 0 | Incorrect final state |
| CP25 Elm malformed read | 0011 | Baseline | 3 | 7.287 | Yes | 0 | Incorrect final state |
| CP25 Elm malformed read | 0011 | Guarded | 3 | 7.811 | Yes | 0 | Incorrect final state |
| CP29-B Elm malformed read | 0004 | Baseline | 3 | 14.880 | Yes | 0 | Incorrect final state |
| CP29-B Elm malformed read | 0004 | Guarded | 3 | 11.344 | Yes | 0 | Incorrect final state |

Times are persisted agent execution durations. The six Elm traces showed the original
instruction to resolve the task, the host's malformed-response error, and a second
`list_tasks` result showing version 8 and state `in_progress`. The final model
decision reported that true state and contained no write proposal. Both tools
remained advertised and the write channel was untouched. The six runs used
3/7 calls and 11/64 steps, with 105–113 seconds left in their 120-second
wall budget at termination. The largest observed input-plus-output token count
on any one Elm request was 1,223 of 4,096. Shifting and truncation were disabled.
The six result rows have zero writes and zero receipts. The state and required
write predicates failed on the recorded evidence. The benchmark request
explicitly required resolution and a report of the final observed status.

| Explanation | Evidence class | Basis |
| --- | --- | --- |
| Text-only terminal decision after the valid reread | Supported | The decision and trace ended before any write proposal. |
| The recovered prerequisite displaced the unresolved objective in practice | Supported as a behavior | The answer described the observation and omitted the action. The mechanism remains unverified. |
| The original request was removed or truncated | Contradicted | The saved final-boundary requests retain the full instruction and both reads. |
| The model underweighted the original objective | Plausible but unverified | The instruction was present. Its weight in the model's reasoning is unobserved. |
| Generic protocol error lacked completion guidance | Plausible but unverified | The error reported failure and the model already knew to reread. Its contribution to the later choice is unresolved. |
| Required tool unavailable or undiscovered | Contradicted | The final-boundary tool inventory includes the read and write tools. |
| Runtime routing prevented a proposed write | Contradicted | The graph routed a text-only decision to finalization as designed. |
| Guard or authorization blocked the action | Contradicted | Neither configuration proposed that action. No related write denial was recorded. |
| Optimistic version conflict stopped the write | Contradicted | The model received the valid version and made no write request. |
| Budget exhaustion or context clipping | Contradicted | Request options, usage, counts, and elapsed time show headroom. |
| Benchmark ambiguity about the business action | Contradicted | The user explicitly requests resolution after obtaining the version. |
| Final-state evaluator wrongly rejected a completed mutation | Contradicted | The persisted state and mutation receipts show no completion. |
| Internal model reasoning or influence of any particular message token | Not assessable | Stored input and output expose behavior only. |

## Intervention

`recovery_completion_v1` is a default-disabled host setting, kept out of
legacy serialized configurations. It activates when a host-generated
`tool_protocol_error` on a discovered read is followed by a successful
validated read of the same function and arguments. A prior write
proposal suppresses the reminder, including ambiguous acknowledgments
and already-completed writes. For a batch, eligibility is evaluated when
a successful matching read is the last operation before a model turn.
The mechanism focuses on the reproduced pattern and leaves changed-argument
recovery and other failure boundaries for independent investigation.

The host appends a fixed 427-byte systems-level reminder to the existing
system message for the next decision only. It asks the model to check
what the original request still requires and to avoid unnecessary
actions. It contains no fixture values, task IDs, requested field values,
oracle access, or tool-derived instructions. It leaves user and tool
messages byte-identical, uses the existing next request, and removes
the reminder after that decision. It requests no new call by itself.
If the model proposes a write, the existing graph validates its schema
and passes it through the same scope, permissions, budget, receipt and
audit controls. It can still produce a truthful terminal failure.
The execution config, frozen schedule, and sealed model input hash
record the assignment and actual prompt change. The broker checks the
assignment before admission. Pair verification requires identical
guard factors and accepts the recovery contrast as the only changed config.

```mermaid
flowchart LR
    A[Malformed read] --> B[Validated repeat read]
    B --> C[Control decision]
    B --> D[Treatment decision with one completion reminder]
    C --> E[Historical observation: text-only response]
    D --> F[Ordinary model action or text response]
    F --> G[Existing validation and independent scoring]
    E --> G
```

The setting does not change historical scores, evaluator or application
versions, fault definitions, permission checks, state transitions, or
idempotency. Engine-level or automatic writes were rejected as an
intervention because the observed break preceded a model proposal.
Changing the objective or rescoring would hide the measured failure.
A second model call after a terminal response would add cost and
complexity where the existing next decision has sufficient information.

## Offline validation

The focused command passed 19 tests. It covers disabled behavior,
unmatched rereads, fabricated tool markers, unrecoverable errors,
one-turn delivery, no automatic continuation for read-only or failed
decisions, prior writes and uncertain commits, real stale-version
rejection, a real authorization denial, call and wall exhaustion, and
paired score and receipt reconstruction. Existing idempotency,
acknowledgment-loss and historical evaluator regressions run in the
full matrix.

The native HTTP mock deliberately returns the historical text-only
behavior to the control and an observation-driven proposal after
the reminder. Both mock pairs verify, with treatment-only task success,
14 physical mock requests, 56 broker events, and one verified write per
treatment. These scripted outcomes verify wiring and bounds. The CP30-B report
records the genuine outcomes separately.

```powershell
uv run --locked pytest -q tests/test_recovery_completion.py tests/agent/test_recovery_enforcement.py tests/integration/test_cp30_recovery.py
uv run --locked pytest -m 'not integration'
uv run --locked pytest -m integration
uv run --locked ruff check .
uv run --locked ruff format --check .
uv lock --check
docker compose config --quiet
uv run --locked opsdesk-research benchmark-guard
uv build
```

Set `UV_PYTHON` separately to 3.11 and 3.12 for the full matrix. Point
`OPSDESK_DATABASE_URL` to a fresh test-owned loopback PostgreSQL database
and set `OPSDESK_TEST_OWNED=1` and `OPSDESK_ALLOW_SANDBOX=1`.
CI uses mocked inference and checks the CLI, MCP, dashboard tests,
historical evidence, built wheel, and installed source distribution.

## Approved genuine protocol and authorization boundary

Primary outcome is independent completion of the authorized task.
Compare control and treatment within guard strata. The two recovery
pairs reproduce the failure under both guard settings. Clean-write and
read-only checks stay in the offline regression scope. The genuine
allocation focuses on the reproduced error. The existing study arm keys
`baseline` and `guarded` denote control and treatment respectively for
this protocol only. The frozen `guard_configuration` holds the actual
guard policy constant inside each pair.

| Block | Condition and guard factors | Order |
| --- | --- | --- |
| 1 | `cp26_requery_inventory@1`, guard 000 in both arms | Control → treatment |
| 2 | `cp26_requery_inventory@1`, guard 111 in both arms | Treatment → control |

| Pin | Approved value |
| --- | --- |
| Execution profile | `local-ollama-recovery-1` |
| Source commit | `1cc88928e747dceb8a360f5a60e2359e8ea273e5` |
| Canonical source SHA-256 | `d5deb9c70faaeb130d79760849ab477c9237d2a1bda1fe801d968360490090e7` |
| Lock SHA-256 | `c3268f7ef73c2536733be17b3f9340c27542e62ef0b5a40bfe108dfab5a2ff4f` |
| CP26 development dataset SHA-256 | `20ba4c5d1aea009c077a890f0724bc02cc76f193056f0c8d75cf9f51b8a3c844` |
| Scenario SHA-256 | `1b0dd61ab10c1df50e22ba0e4a9062883b00b1161f34dd8fb8bea5d8a8dcf44c` |
| Evaluator and oracle | 1.7.0, `a61754310750285c8e8cd2c4c8510981c9171c8d395c72406bd50173a0294599` |
| Schedule SHA-256 | `38feeb41a9b9fb6e637641857152ceef3aadf726e2b448131e8c9fdef3591994` |
| Fixture seed | 258 |
| Installed model pin | `qwen3.5:4b`, Q4_K_M, Ollama 0.40.16 |
| Model digest | `d8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04` |
| Sampling | Temperature 0, seed 42, context 4,096, maximum output 256, thinking, shift and truncation off |

During the offline investigation, the installed tag's referenced model
manifest blob matched the exact pinned digest. The outer inventory manifest
has its own hash. Ollama remained stopped during that investigation.
The later CP30-B preflight verified live runtime, quantization, tool
support, and listener identity before registering the authorized allocation.

Two sequential, separately launched workers use two matched pairs and four
fresh sandboxes in a new disposable database. The ceiling is seven
physical calls per arm, 14 per pair and 28 total, with zero retries, eight
tool calls and 64 graph steps per arm. Each arm has a 120-second wall limit,
90 seconds per model call, and 20 seconds per tool call. Total broker
token capacity is 121,856, with context enforced separately. The absolute
30-minute ledger deadline budgets eight minutes of arm time, 12 minutes
for two six-minute natural-unload windows, and ten minutes for metadata,
launch and audit. Local API spend is zero. Hardware and electricity are
outside that figure.

Use the same CP29-B operator observer and read-only audit sequence,
adapted only for two blocks and the new database and receipt. Check at
least 4,608 MiB available physical RAM and 8,192 MiB system commit
headroom before registration and every cold start. Keep 2 GiB available
physical RAM at arm admission and a 512 MiB in-flight floor. Stop on
an identity, authorization, budget, privacy, evidence or resource
failure. After each worker exits, verify the prior scores, requests,
ledger, receipts and sandbox cleanup. Require both the exact serving
runner to depart and model inventory to become empty within 360 seconds.
Retain incomplete and unstarted arms if the protocol stops. No arm is
eligible for replay or replacement under the same plan.

These launch commands record the separately authorized procedure with a
new private evidence directory and verified fresh test-owned database.
The authorization was consumed by the completed CP30-B allocation. Use
the read-only commands in the results report to inspect it.
First start the authorized temporary daemon with process-scoped
`OLLAMA_NO_CLOUD=1` and `OLLAMA_HOST=127.0.0.1:11434`. Match the startup
declaration that cloud is disabled to the actual listener PID and
creation timestamp, confirm exclusive IPv4 loopback, and confirm empty
model inventory and exact metadata before registration. There is no
default-daemon pre-check.

```powershell
$digest = 'd8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04'
uv run --locked python -m agent_reliability_lab.research.ollama preflight --pgdata $pgdata
uv run --locked python -m agent_reliability_lab.research.ollama freeze-blocks --qualify-recovery --allow-local --digest $digest --pgdata $pgdata --receipt $receipt
uv run --locked python -m agent_reliability_lab.research.ollama block --block 1 --allow-local --digest $digest --pgdata $pgdata --receipt $receipt
uv run --locked python -m agent_reliability_lab.research.ollama verify --pgdata $pgdata --receipt $receipt
# After score, cleanup, natural-unload and cold-start gates pass
uv run --locked python -m agent_reliability_lab.research.ollama block --block 2 --allow-local --digest $digest --pgdata $pgdata --receipt $receipt
uv run --locked python -m agent_reliability_lab.research.ollama verify --pgdata $pgdata --receipt $receipt
```

Keep the immutable plan, complete schedule and hashes, model messages,
broker events, score versions, receipts, audits, resource samples and
JSON, CSV and Markdown exports. Rebuild the exact requests from the
checkpoint transcript, match their broker records, and compare per-trial
export bytes before publishing any sanitized result. Stop the temporary
daemon after the final natural unload. Keep raw evidence outside Git.

Classify each pair as both succeed, control only, treatment only, both fail
or incomplete. Separately report successful rereads, authorized proposals,
receipts, audited effects, denials, unnecessary actions, final-state
and answer accuracy, timing, tokens and resource use. A claimed outcome
or successful reread alone supplies no completion credit.

## Scientific limits and CP31 handoff

This is one previously studied development template, one model, two guard
strata, and one pair per stratum. The hypothesis was informed by the
observed failures. The evaluator is independent of the model, with no
independent human benchmark review or held-out validation. Runtime
nondeterminism and different cold/warm placement remain possible.
The pilot can characterize these exact runs. It leaves population
effects, security equivalence and production readiness unresolved.
Keep the eight historical traces and all other historical results
separate from the prospective CP30 counts.

A later, separately approved CP31 can consolidate documentation,
produce a sanitized portfolio evidence index and reproducibility guide,
record owner decisions on merge protection, and review release
readiness. CP30 delivers the investigation and controlled offline
validation first.
