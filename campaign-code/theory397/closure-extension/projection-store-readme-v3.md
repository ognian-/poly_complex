# Theory398 projection storage repair

Use `transition_exact_closure_v3.py` for the next capture. This changes only
storage of the exact uncompressed operative coverage projection. The previous
transition, source manifest, closure implementation and all authority/evidence
artifacts remain unchanged.

The sole exception is
`captures-v1/theory398/operative-receiver-coverage-v1.json` beneath the exact
existing engineering directory. Its bytes must be strictly below 100,000,000.
All other capture outputs continue through the unchanged 1,000,000-byte store.
The new store rejects alternate paths, symlinks, changed existing content and
changed final pins; installation is atomic and immutable. Identical replay
returns the existing pin without rewriting the file.

The actual projection is **79,829,331 bytes**, ordinary JSON. Its 2,288 rows are
field-for-field equal to the corresponding original rows; all 5,307 historical
contexts and 5,211 active contexts are retained. The original 2,290-row coverage
and exact completed lifecycle remain pinned. No schema or reader changes and
no compression are introduced.

Seventeen bounded controls passed, including storage of those actual bytes in
an isolated temporary fixture, hostile sizes/paths/symlinks/immutable changes,
and changes during the final pin. The final receipt is
`projection-store-controls-v4.json`; `projection-store-controls-v3.json` is the
preliminary run before the final-pin check was added. Neither run executed an
actual campaign capture or wrote authority outputs.

After root review, commit and push the repair, then use the existing actual
clean capture procedure with the new entry point:

```sh
python3 -B campaign-code/theory397/closure-extension/transition_exact_closure_v3.py capture --campaign 398
```
