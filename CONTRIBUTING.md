# Contributing

Use a focused branch and describe the affected contract, the evidence for the change and the verification results in the pull request. The [installation guide](docs/installation.md) covers the locked stack and disposable databases. Run the unit and integration checks before proposing changes. CI validates on Python 3.11 and 3.12.

```console
uv sync --locked --extra stack
uv lock --check
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked --extra stack opsdesk-lab test
uv run --locked --extra stack opsdesk-lab stop-tests
```

Use fictional inputs and offline model fixtures. Preserve evaluator versions, original research scores, report hashes and release tags. Version changes to experimental inputs or contracts prospectively. Keep credentials, held-out stimuli and local traces out of Git. Run the [scripted demo](docs/demo-guide.md) to exercise changes to product documentation or user flows. Report security issues using the [security policy](SECURITY.md).

The project software uses the [MIT License](LICENSE). Keep applicable notices
and document the provenance and terms of any third-party material you add.
Use official artwork in accordance with the [ARL brand-use policy](BRAND.md).

The maintainer reviews merge and release decisions. [Release checklist](docs/release-readiness-v1.1.0.md)
