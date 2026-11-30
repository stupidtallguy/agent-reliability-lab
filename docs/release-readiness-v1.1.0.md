# 1.1.0 release readiness

The candidate baseline is `c61c6ef8c936708f84b6d5741783c100bbbb480e`. Its
tree matches the reviewed CP30-B tree `5114f594df44292c8700b8825dfe06f5ec203cf8`.
That exact main revision passed [OpsDesk validation](https://github.com/stupidtallguy/agent-reliability-lab/actions/runs/46308314926).

PR #25 merged as `e34fe27a804635fcc712c2bd416e5df6ef412de4`, with tree
`77df13c936a3910903d5fd02f002c91b1d049b40` identical to the reviewed CP31 head.
The merged commit passed 784 unit and 583 PostgreSQL regression tests on
each supported Python version. [Post-merge CI](https://github.com/stupidtallguy/agent-reliability-lab/actions/runs/46357312462)

The final hardening changes add coverage for registry contention and installed
ARL image resources, bringing the release matrix to 785 unit and 584
PostgreSQL tests per interpreter. [Investigation](release-ci-lock-investigation-v1.1.0.md)
· [ARL asset catalog](assets/brand/README.md)

## Acceptance gates

| Gate | Verification |
| --- | --- |
| Product and first-run workflow | A fresh locked Windows checkout ran the scripted demo on a loopback tmpfs PostgreSQL instance. It produced 14 scored trials across seven matched cases, zero held-out trials and zero live model requests. The read-only dashboard showed seven workspaces. At 390 px, keyboard-selecting a workspace worked and the overview did not overflow horizontally. [Screenshots and walkthrough](demo-guide.md#portfolio-tour) |
| Compatibility | Package metadata and CLI report application 1.1.0. The only lockfile change is the local project's version. Evaluator 1.1.0, candidate 1.7.0 and renderer 2.2.0 preserve their behavior. No migration is required. |
| Research preservation | The [findings](research-findings.md) count 85 genuine scored development trials without combining their outcomes. CP29-B and CP30-B original projections matched published SHA-256 commitments. The [public files](evidence/README.md) have separate checksums. |
| Regression | Require full Windows and hosted Linux matrices for Python 3.11 and 3.12. The baseline was 781 unit tests and 583 PostgreSQL tests per interpreter. The candidate adds three dashboard provenance cases. The pull request records exact candidate results, skips and hosted CI identity. |
| Distribution | An initial source build included three ignored nested `.env.example` files. The source distribution now uses explicit public paths and CI verifies exclusion with a synthetic nested fixture. Require wheel and source builds, isolated installs outside the checkout on both versions and package hygiene checks. |
| External inference | Existing OpenAI/Groq activation locks and historical local execution controls stay in place. Checks use mock provider responses and a scripted demo. |

The candidate was not tested on macOS. Full genuine reconstruction requires
retained private inputs. [Evidence and reproducibility](reproducibility.md)

## Validation commands

```console
uv lock --check
uv sync --locked --extra stack
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked opsdesk-research benchmark-guard
uv run --locked pytest -m "not integration"
uv run --locked --extra stack opsdesk-lab test
uv run --locked --extra stack opsdesk-lab stop-tests
docker compose --env-file .env.example config --quiet
uv build
uv export --locked --extra stack --no-dev --no-emit-project --no-hashes --output-file .local/runtime.txt
```

Use `UV_PYTHON=3.11` and `UV_PYTHON=3.12` with separate locked environments.
For Compose syntax validation, use a nonsecret placeholder if Compose
requires `POSTGRES_PASSWORD`. Run installed package checks outside the
source tree with `python -I`. [Hosted commands](../.github/workflows/ci.yml)

## Governance

The repository is public and defaults to `main`. Review found no license file,
topics, main branch protection or rulesets. This candidate grants no license.
Select a license separately if intended. Confirm private vulnerability reporting
or provide a private channel. [Security reporting](../SECURITY.md)
· [Contribution guide](../CONTRIBUTING.md)

An owner-managed `main` rule can require a pull request, zero required
approvals and the successful GitHub Actions checks **validate (3.11)** and
**validate (3.12)**. Disallow force pushes and branch deletion. Keep any
necessary emergency bypass limited to the owner. Test the setup on an
ordinary PR. Strict up-to-date checks may require another CI run when main
changes. Required approvals would need a second reviewer.

Suggested description: “A reproducible lab for testing tool-using AI agents
with LangGraph, MCP, PostgreSQL and independent evaluation.” Suggested topics
are `ai-agents`, `agent-evaluation`, `langgraph`, `mcp`, `postgresql` and
`reproducible-research`. The owner can pin the repository and use the
[portfolio materials](portfolio.md) to present it.

## Owner publication sequence

1. Review the draft PR, exact-head CI, evidence, license question and distributions.
2. Merge the approved candidate. Check that the resulting main tree contains the
   reviewed source and application 1.1.0. Wait for both matrix jobs to pass on the
   new main commit.
3. Confirm original annotated tag `v1.0.0` still resolves to
   `f2fbfa75e8bb990671fa692998c5585c2cd5ebe4`. Verify that `v1.1.0` does not
   exist remotely. Tag the exact tested release commit and push that new tag.
4. Draft a GitHub release for `v1.1.0` with the
   [release notes](release-notes-v1.1.0.md). If attaching distributions, build
   from the verified tag and include their SHA-256 checksums. Review before
   publishing. No PyPI publication is needed.

```console
git fetch origin --tags
git rev-parse origin/main "origin/main^{tree}"
git rev-parse v1.0.0 "v1.0.0^{commit}"
git ls-remote --tags origin refs/tags/v1.1.0
git tag -a v1.1.0 VERIFIED_MAIN_SHA -m "Agent Reliability Lab 1.1.0"
git push origin refs/tags/v1.1.0
```

Substitute the exact tested commit for `VERIFIED_MAIN_SHA`. The candidate
branch does not create a tag or release.
