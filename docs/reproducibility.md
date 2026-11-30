# Reproduction and evidence integrity

Use the [locked installation](installation.md), CPython 3.11 or 3.12 and the pinned PostgreSQL image. Each historical study has its own exact source, dependency, dataset and evaluator pins. Run historical tools from those pins when verifying old evidence.

## Run the public software demo

```console
uv sync --locked --extra stack
uv run --locked --extra stack opsdesk-lab demo
```

Open the dashboard address printed by the launcher. Use Ctrl+C to exit and `uv run --locked --extra stack opsdesk-lab stop-demo` to stop the owned temporary database after exporting what you need. The same fictional conditions and scripted model behavior run each time. Trial IDs, reports and timing are new. This workflow requires no model or API credentials. [Demo walkthrough](demo-guide.md)

## Exercise deterministic infrastructure controls

```console
uv lock --check
uv run --locked --extra stack opsdesk-research benchmark-guard
uv run --locked --extra stack opsdesk-lab test --unit-only
uv run --locked --extra stack opsdesk-lab test
uv run --locked --extra stack opsdesk-lab stop-tests
```

The launcher selects its own labeled disposable database. Do not target a persistent database for integration tests. CI independently tests the supported interpreters and uses offline provider mocks. Inspect its database setup and full commands in the [workflow](../.github/workflows/ci.yml).

## Inspect public historical findings

The [evidence index](evidence-index.md) links score tables, model and source fingerprints, and reported reconstruction results. [Verify the public CP29-B and CP30-B files](evidence/README.md) against their SHA-256 manifest without a runtime or database. Those files are a sanitized projection. New scripted runs and repeated exports contribute no genuine observations.

## Reconstruct privately retained genuine results

Use the checkpoint's read-only commands with authorized copies or a read-only role on its retained disposable store. Preserve ownership and incarnation markers. Score selection binds the scoring identity and revision, oracle, evidence, evaluator rules and renderer. Unknown and unstarted slots remain visible. `reporting.reproduce(store, report_id)` reads the frozen inputs without issuing scores or writing a report. Paths that assign a fresh export ID or generation time still verify substantive content via its seal. Original legacy manifests retain their original rendering contracts. [CP29-B](checkpoint-29b-cross-template-replication.md) · [CP30-B](checkpoint-30b-genuine-recovery-results.md)

Journal chains, request commitments, physical attempts, receipts, scores and versioned manifests detect inconsistent changes relative to trusted frozen evidence. Seals cannot independently authenticate a provider decision against a privileged database owner. Ed25519 publication verification uses a separately trusted key and the exact report content. It does not attest to the model or establish experimental validity. Redaction and bounded capture preserve normalized decisions and selected wire facts. Some historical original wire payloads are unavailable. Historical scorer checks use canonical LF hashing and retain older raw-byte identities. [Trust model](security-model.md)

## Conduct a newly authorized genuine study

A new study requires explicit local execution authorization, a separately registered plan and ledger, an exact model/runtime/source/dependency pin, and disposable sandboxes. Study blocks use resource floors, an exclusive local lock, run deadlines and independent read-only verification. A failed or interrupted original allocation stays frozen. Local inference settings such as temperature or seed do not guarantee identical outputs. This release candidate runs scripted and mock checks only. Held-out execution and the external benchmark provider transports remain locked. [Research readiness](research-readiness.md)
