# v1.1.0 release CI lock investigation

The failing main commit `dfe44d28ca4127fce1ab3d9e5623903df085e8b1` and the
passing PR #26 head `465df32a1d8bf92b82f6d80773b39ef8a0353782` share tree
`12a05917385c73507ae9e37e48c99deab7cf8095`. The failing run used the same
PostgreSQL 18.6 service and two-version workflow as the passing PR.
[Failed run](https://github.com/stupidtallguy/agent-reliability-lab/actions/runs/46482539698)
· [Passing PR run](https://github.com/stupidtallguy/agent-reliability-lab/actions/runs/46444867298)

Python 3.11 passed 784 unit and 583 PostgreSQL tests. Python 3.12 passed 784
unit tests, then passed 582 PostgreSQL tests and failed one after 868.92
seconds of integration testing. Its downstream demo, Compose and packaging
steps were skipped. The failure was at `tests/integration/test_reliability.py:538`
on the reviewed tree, inside the loop that submits deliberately corrupted
metrics. The call reached `reliability/revisions.py:423` (`freeze`) and line
156 (`_lock_sources`), where PostgreSQL rejected the table lock on
`opsdesk_control.sandboxes` with SQLSTATE `55P03`.
[Complete failed job log](https://github.com/stupidtallguy/agent-reliability-lab/actions/runs/46482539698/job/142073408903)

The PostgreSQL service log records backend 4821 as the **requester** at
18:29:40.598 UTC on 30 November 2026. Its statement is the sorted multi-table
`LOCK TABLE … IN SHARE MODE NOWAIT`. The service log records no lock-holder
snapshot and no maintenance entry that establishes ownership at that time.
The nearby conflicts on agent events and the reliability outbox correspond
to tests that intentionally hold conflicting locks. The failed NOWAIT
request never had a durable waiting entry to query retrospectively.

## Reproduction and hypotheses

On fresh Windows PostgreSQL 18.3, the original test passed by itself on
Python 3.12. A controlled repeat held `SHARE UPDATE EXCLUSIVE` on
`opsdesk_control.sandboxes` in a separate connection for the first corrupted
revision. An independent observer saw a client backend, idle in that
transaction, holding a granted `ShareUpdateExclusiveLock`. The same test,
call site, relation and SQLSTATE then failed. The controlled lock holder
was created by the probe. The historical CI lock holder remains unknown.

| Hypothesis | Assessment |
| --- | --- |
| Conflicting relation lock during publication | Supported by the hosted traceback, service log and controlled reproduction. |
| Autovacuum or autoanalyze | Plausible but unverified. Their lock mode can create this conflict. The hosted logs do not establish worker activity on this relation. |
| A prior open or idle-in-transaction client | Plausible but unverified. The controlled client demonstrates the mechanism. No hosted backend transaction snapshots remain. |
| Incomplete sandbox cleanup | Plausible but unverified. The flow scopes cleanup to a transaction and checks the incarnation. No retained log ties a cleanup operation to the conflict. |
| MCP or background worker | Plausible but unverified. Agent execution scopes its MCP sessions and closes the provider. No hosted worker was identified as the holder. |
| SQLAlchemy pool leak | Plausible but unverified. Scope exits roll back connections and the integration fixture disposes the pool. Pool events were not captured in the failed run. |
| Concurrent publication, evidence write, or earlier test interference | Plausible but unverified. The fixture shares a real database across the sequential integration session. No concurrent holder was identified. |
| Hosted resource pressure or test order as the trigger | Not assessable from the retained data. Timing can change overlap. |
| Python 3.12-specific behavior | Not assessable from the single failure. Both versions previously passed on the same source tree. |
| Publication locking defect | No defect demonstrated in the lock protocol. Fail-fast source locking rejected the conflicting transaction as intended. The test assumed immediate acquisition while trying to exercise metric validation. |

## Correction

The metric test uses the same bounded publication wrapper as the scripted
demo so transient lock contention does not substitute for its metric
assertions. The controlled retry test covers both the agent events table
and sandbox registry and verifies that the failed attempt published no report. The
direct `freeze` contention test on the outbox still requires SQLSTATE
`55P03` and checks that invalid live evidence cannot be published afterward.

Each attempt enters `freeze` through a new `engine.begin()` scope. A failed
attempt rolls back its transaction and releases its transaction locks. The
existing wrapper retries only `55P03`, with seven attempts and at most
3.15 seconds of cumulative backoff. An exhausted lock or any other
operational error propagates. Each new transaction reacquires the same
locks and rechecks ancestry, live evidence, metrics and attestation
before the atomic append. The requested lock mode, NOWAIT, advisory locks,
database configuration, runtime behavior and historical report contracts
are unchanged. This corrects the test assumption under demonstrated
contention and leaves the historical holder uncertain.
