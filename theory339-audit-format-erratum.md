# Theory339 — typed audit format correction

Native proofs, module/test pins and all executed validation inputs are unchanged.
The old evidence auditor treated pre-source freeze hashes as current-file hashes.
The typed successor reconstructs all three changed historical byte snapshots
exactly and checks current pins separately. No original source packet is rewritten.

The initial new audit receipt `theory339-evidence-source-audit.json` also copied
the v2 checker digest beside the v3 checker path. Its current-source checks are
recoverable, but it is not the authoritative checker-identity receipt. Preserve
it as the disclosed format failure. The corrected, separately executed receipt
is `theory339-evidence-source-audit-v2.json`; its checker path and digest agree.
`theory339-content-audit-typed.json` supplements the ordinary executed content
audit with the historical reconstruction and corrected checker pin.

These late audit adapters/receipts are not retroactively claimed as inputs of
the already completed native/CLI validation capture. They have their own actual
execution and pins at the validated publication commit. No mathematical result,
runtime dependency, source authority or promotion boundary changed.
