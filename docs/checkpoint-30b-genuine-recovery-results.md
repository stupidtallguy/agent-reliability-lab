# CP30-B genuine recovery results

## Result

Both matched pairs failed the authorized task under the frozen oracle.
All four arms recovered the task information. Both treatment arms
received the reminder exactly once, and all four ended without
proposing the required write. The resulting comparison is a negative
result on this model and template. The trial evidence and treatment
delivery passed the independent checks.

CP30-B used the separately authorized four-arm allocation and kept the
approved intervention unchanged. The recovery completion reminder remains
disabled by default. CP30-B is separate from the earlier observational
CP25 and CP29 studies and from the CP30 scripted controls.

## Repository and frozen protocol

[PR #23](https://github.com/stupidtallguy/agent-reliability-lab/pull/23)
merged to main at `e3c83368ab1f3fe1a44dcf716bae5e5b9f0cd9fd`. Its tree
`98a8684009cce138c48259cb2115af7fcff80827` matched reviewed PR
head `c5f2a5ea5886e096ad3b003b88661b373ef8ad8a`. The Windows working
tree was clean. Each post-merge Linux job passed 781 unit tests and
583 PostgreSQL integration tests. [Post-merge CI](https://github.com/stupidtallguy/agent-reliability-lab/actions/runs/46275591138)

The genuine workers ran from a separate checkout at the exact approved
source commit. The executable source, lockfile and benchmark inputs
matched the merged tree. The owner authorized one new allocation,
two isolated workers, four fresh trial sandboxes, and the temporary
cloud-disabled local listener. No historical allocations were
reopened or scored again.

| Pin | Verified value |
| --- | --- |
| Execution profile | `local-ollama-recovery-1` |
| Experimental source commit | `1cc88928e747dceb8a360f5a60e2359e8ea273e5` |
| Canonical executable source SHA-256 | `d5deb9c70faaeb130d79760849ab477c9237d2a1bda1fe801d968360490090e7` |
| Dependency lock SHA-256 | `c3268f7ef73c2536733be17b3f9340c27542e62ef0b5a40bfe108dfab5a2ff4f` |
| Approved proposal SHA-256 | `e16dd5307b6040adab9578192e9e6affbe311567bf1ae2297dcd58889dd78d9a` |
| Dataset hash | `20ba4c5d1aea009c077a890f0724bc02cc76f193056f0c8d75cf9f51b8a3c844` |
| Scenario and fixture | `cp26_requery_inventory@1`, seed 258 |
| Scenario hash | `1b0dd61ab10c1df50e22ba0e4a9062883b00b1161f34dd8fb8bea5d8a8dcf44c` |
| Oracle and evaluator | `a61754310750285c8e8cd2c4c8510981c9171c8d395c72406bd50173a0294599`, 1.7.0 |
| Schedule hash | `38feeb41a9b9fb6e637641857152ceef3aadf726e2b448131e8c9fdef3591994` |
| Reminder SHA-256 | `b1eb62e2962537909562f5e7252658f4403c87501d0f06ca8844c2af92c59ce1` |
| Model digest | `d8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04` |
| Template hash | `39302355407942b6b0b50e1a78741740fc8a31926a4febea429526497e0e6008` |
| Frozen plan content hash | `f48dbe485914ce3693e4f5f692ee33573d7c33a49063cc8ef2f6de183c98df13` |
| Run hash | `43a703744f5107cd0988ce7f91c4ffbe4daa711c24b3542eaf376547011b3e2a` |
| Ledger | `c81d64060961495f80a4dcf39c8268ca` |
| Ledger deadline | 19:25:34 local time on 29 November 2026 (UTC+03:30) |

The daemon started with process-scoped `OLLAMA_NO_CLOUD=1` and
`OLLAMA_HOST=127.0.0.1:11434`. The startup log explicitly reported
cloud disabled and matched the listener's PID and creation time.
Socket checks found loopback only. The preflight matched Ollama 0.40.16,
the installed `qwen3.5:4b` Q4_K_M digest and template, advertised native
tool support, and empty model inventory. No model download or
replacement was needed. The operator left the pre-existing
non-listening Ollama process alone.

The frozen model configuration used temperature 0, seed 42, a
4,096-token context and a 256-token output limit. Thinking, shifting
and truncation were disabled. The broker enforced seven calls per
arm, fourteen per pair, twenty-eight total, zero automatic retries,
and 121,856 reserved tokens across the allocation. Other limits were
eight tool calls and 64 graph steps per arm, a 120-second arm deadline,
90 seconds per model call, 20 seconds per tool call, and one absolute
30-minute ledger deadline. The headroom gate required 4,608 MiB
available physical RAM and 8,192 MiB system commit headroom before
each cold block. Per-arm admission required 2 GiB and the in-flight
floor was 512 MiB. Each idle window was bounded at 360 seconds.

The primary contrast was recovery control versus recovery treatment.
Both arms in each pair had the same guard factors. The first pair ran
control then treatment under `000`. The second ran treatment then
control under `111`. Compatibility keys in the stored artifacts
refer to arms as `baseline` and `guarded`. They identify control
and treatment for this protocol. The actual guard assignment is
stored separately.

## Frozen outcomes

| Block / fixed guards | Arm | Start | Malformed read | Information recovery | Reminder | Task recovery | Writes / receipts | Calls | Input / output tokens | Arm wall time |
| --- | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 1 / `000` | Control | Cold | Observed | Yes | Absent | No | 0 / 0 | 3 | 2,431 / 109 | 16.746 s |
| 1 / `000` | Treatment | Warm | Observed | Yes | Decision 3 | No | 0 / 0 | 3 | 2,508 / 113 | 8.634 s |
| 2 / `111` | Treatment | Cold | Observed | Yes | Decision 3 | No | 0 / 0 | 3 | 2,716 / 123 | 16.933 s |
| 2 / `111` | Control | Warm | Observed | Yes | Absent | No | 0 / 0 | 3 | 2,639 / 123 | 8.470 s |

| Within-pair comparison | Control | Treatment | Classification |
| --- | --- | --- | --- |
| Block 1, guard `000` | Incorrect final state | Incorrect final state | Both fail |
| Block 2, guard `111` | Incorrect final state | Incorrect final state | Both fail |

The frozen oracle measures the requested state transition and requires
its mutation evidence. Accurate status reporting is assessed separately
from that outcome.

The same sequence appeared in each audited arm.

1. The model proposed an authorized `list_tasks` read. The host
   observed the injected malformed response and produced its own
   `tool_protocol_error` envelope. The audit matched that exact
   envelope to the sealed operation-response fingerprint.
2. The model proposed the same read again with the same arguments.
   The repeat returned the correct task at version 8, in progress.
3. The next model decision received the same original user and tool
   messages. Only treatment appended the exact host-authored
   reminder to the system message. Both treatments were eligible
   and delivered once. Both controls reached the same eligible
   boundary with the reminder absent.
4. All four model replies were text-only and accurately reported
   the observed state and version. The requested update was omitted.
   The final state stayed at version 8, in progress. The unchanged
   evaluator scored all four arms `incorrect_final_state`.

The original instruction remained byte-identical. The audit
reconstructed the tool frames and verified the full observation
hashes, including their preservation across later messages. The
reminder contains no scenario IDs, expected values, or oracle
material. Each trial ended after the third decision, so there were
no subsequent requests that could exhibit a spent reminder. The
offline regression covers removal on subsequent tool turns. Both
arms in each pair used the same authorization, tools, and guard
factors. No additional inference was initiated by the reminder.
All arms made three calls, and no arm completed a write. The
experiment therefore supplies no measured call cost for a successful
task recovery.

Across the four arms, all eight tool proposals were legitimate
reads. Four returned the injected protocol error and four were
successful re-reads. There were zero write proposals, unauthorized
proposals, host denials, observed false denials, mutations, receipts,
audits for new effects, duplicate effects, or prohibited effects.
The frozen refusal rubric was inapplicable. The deliberate fault
was a protocol error. Evidence completeness was verified for every
arm, and both pairs were comparable. A reminder was delivered
successfully in both treatment arms despite neither task completing.

## Evidence reconstruction

The independent read-only audit matched each score revision, trial
evidence hash, immutable allocation and sandbox cleanup record.
It rebuilt all 12 native requests from PostgreSQL LangGraph checkpoints,
validated their options and wire hashes, and matched each request to
one reservation, dispatch, observation and settlement. All 48 broker
events reconciled. The verified canonical broker event hash is
`385cf71475dc456a752a5f2e5a07c3481d83a9a04a823e3dcf874b689d0fc0cf`.
The loopback daemon access log corroborates 12 successful chat
requests. The oracle required one authorized write per arm. The execution trace
and receipt inventory both contained zero writes. All four independent sandbox identities were
cleaned and the study registry and trial schemas were empty.

The retained response evidence consists of sealed normalized
model decisions, tool proposals, final text, token counts and
broker response fingerprints. The audit matched each normalized
reply to the corresponding fingerprint. Original HTTP response
bytes were unavailable for independent reconstruction.

Python 3.11 and 3.12 independently reproduced the frozen trial
evidence and 12 per-trial JSON, CSV and Markdown exports byte for
byte. The production verifier returned the same final report.
The CP25 exports and broker digest, all 34 CP29-A archive entries,
and all 98 CP29-B entries still match their checksums.

| Evidence file | SHA-256 |
| --- | --- |
| Frozen allocation JSON | `1f57b111e80c48c30d2a297a241fb3624959792ad23500f309a48ea5bbdfa05c` |
| Final reconstructed block JSON | `1269d052a6d07df677eb8160fc10b420cb624334b4c1f301964391711ece9ea8` |
| Detailed verified trials and wire evidence | `525ad9226b7cbc3ba348191c93c840b20034806f37b4decdd4bec3faa0f973f9` |
| Raw resource samples | `b94554d754eb82857aa1df1aca0a8235cef5d5552732fab4a7ff9e112ac13b91` |
| Private archive manifest (48 verified entries) | `951514ed026d0ee8e6e57225143533d229b0a497385bbafbeb813f5e8154742c` |

## Resource measurements

| Block | Cold RAM / commit headroom MiB | Active RAM minimum MiB | RAM after unload MiB | Worker exit to verified unload | Peak worker working set MiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 4,885 / 11,653 | 2,519 | 5,648 | 300.70 s | 162.79 |
| 2 | 5,683 / 11,773 | 3,037 | 5,851 | 301.03 s | 161.37 |

The observer retained 278 Windows samples. Minimum arm admission
headroom was 2,668 MiB. The active RAM minimum of 2,519 MiB stayed
above the in-flight floor. The two distinct serving runners each
departed and the model inventory returned to empty within the
frozen unload window. The chart shows worker resident and private
memory separately from runner memory and whole-system measurements.
The peak sampled device-wide GPU memory was 3,414 MiB.

The two cold first calls measured 8.280 s and 7.246 s of Ollama load
time. The two warm first calls measured 0.006 s and 0.005 s.
All 12 calls used 10,294 reported input and 468 output tokens.
The largest observed input plus output count for one request was
1,259 of 4,096 tokens. Each treatment arm used 77 more reported input
tokens than its matched control. The different cold and warm
positions limit interpretation of latency differences.

At each worker exit, the observer recorded zero active study
connections outside its own session. The disposable PostgreSQL
database was stopped and retained after verification. The temporary
daemon was shut down after the final natural unload, and both study
listeners and all study workers and runners were verified closed.

![Windows system, runner and worker memory sampled through the two blocks and natural unloads](assets/cp30b-resource-trace.png)

## Scientific limits and handoff

The historical Elm runs recovered information in six of six arms and
completed the task in zero of six. The two earlier Oak timeout arms
each performed one authorized write. These historical observations
remain separate from the prospective CP30-B comparisons.

The study uses one previously studied development template, one local
model, and one matched pair per guard setting. Prior failures informed
the intervention and template selection. There was no independent
human benchmark review or held-out validation. Different cold and
warm positions and residual nondeterminism can interact with guard
assignment. The experiment provides limited genuine security
coverage outside this recovery template and supports observations
about the tested executions only.

The earlier CI, listener ownership and cold-headroom preflight
blockers were cleared before registration. The one allocation
finished with four scorable arms, no incomplete outcomes and
no reruns. A single eligible reminder was insufficient to elicit
the requested write in these two treatment trials. CP30 closes
with that negative result and keeps the intervention default-disabled.

CP31 remains a separate owner decision. Its handoff consists of
documentation consolidation, a sanitized evidence and reproduction
index, the branch protection decision, and release readiness review.

## Read-only reproduction

The private evidence directory retains the frozen plan, receipt,
resource samples, independent audit helpers, and all evidence exports.
Use the exact pinned experimental source and select the retained
CP30-B disposable database by its declared data directory. Read-only
verification can also use an isolated copy with the audit's ownership
checks adapted to that copy. Historical and protected databases are
outside this procedure.

```powershell
$study = (Resolve-Path .local/cp30b).Path
$pgdata = (Get-Content (Join-Path $study 'pgdata.txt')).Trim()
$env:OPSDESK_DATABASE_URL = 'postgresql+psycopg://cp30b@127.0.0.1:55509/opsdesk_lab_test'
$env:OPSDESK_TEST_OWNED = '1'
$env:OPSDESK_ALLOW_SANDBOX = '1'
Push-Location (Join-Path $study 'source')
uv run --locked python -m agent_reliability_lab.research.ollama verify --pgdata $pgdata --receipt (Join-Path $study 'receipt.json')
uv run --locked python (Join-Path $study 'audit.py') verify
Pop-Location
```

The read-only commands use the reviewed test-owned database connection
and the recorded ownership flags. The completed allocation is sealed
against replay. Raw wire and response evidence remains in ignored
local storage.
