# Sanitized historical development evidence

This package summarizes 12 genuine scored trials from two distinct completed studies. Start with their [public evidence index](../evidence-index.md).

| File | Contents |
| --- | --- |
| [observations.json](observations.json) | Frozen public protocol fields, selected verified outcomes, ordered operation statuses and summarized resource telemetry |
| [trial-outcomes.csv](trial-outcomes.csv) | Equivalent tabular trial outcomes, without nested operation sequences |
| [SHA256SUMS.txt](SHA256SUMS.txt) | SHA-256 of the two sanitized files as committed, with LF line endings |

Trial rows were selected from the retained archives after matching the published archive hashes. Within-block positions and cold/warm labels follow the original execution tables. Numeric wall time is rounded to milliseconds. System RAM and commit figures use the rounded values in the checkpoint reports and are not per-process totals. Empty CSV cells and JSON `null` denote measurements outside the applicable comparison. Zero denotes a recorded count of zero. For CP30-B, the repository's internal `baseline` / `guarded` slot keys are represented as recovery control / treatment. The guard stratum is a separate field.

The two source archive hashes below are different from the checksums of the derived public files.

| Original private projection | Published SHA-256 |
| --- | --- |
| [CP29-B verified trials](../checkpoint-29b-cross-template-replication.md) | `e166f3e7ca996c895b69f335a9fa693dfdf5c05e9b5f3ec0a62fc6007b37e0f9` |
| [CP30-B verified trials](../checkpoint-30b-genuine-recovery-results.md) | `525ad9226b7cbc3ba348191c93c840b20034806f37b4decdd4bec3faa0f973f9` |

Check the downloaded files from a repository checkout, without a model, database or credential.

```powershell
Push-Location docs/evidence
Get-Content SHA256SUMS.txt | ForEach-Object {
    $expected, $file = $_ -split '  ', 2
    if ((Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash -ne $expected) {
        throw "Digest mismatch in $file"
    }
    "$file OK"
}
Pop-Location
```

```sh
(cd docs/evidence && sha256sum -c SHA256SUMS.txt)
```

This verifies public bytes against the committed manifest. The package omits raw prompts, tool arguments and responses, private identifiers, database snapshots and original response bodies. It does not independently prove provider execution, reproduce historical native inference, or enable rescoring. A custodian can use the original checkpoint verification procedures on private retained artifacts. [Reproduction guide](../reproducibility.md)
