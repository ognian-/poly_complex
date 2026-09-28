# Theory300 final-review dependency refresh

The first validation finished concurrently with finalization of the independent
search/publication review. Its hash therefore names the provisional review,
not the final accepted packet. Preserve its complete bytes in
`theory300-validation-before-final-review.json`, together with the initial
test receipt in `theory300-current-tests-before-final-review.json`.

The canonical validation is rerun after final review freeze. The validator now
explicitly requires accepted publication/default-configuration/manual checks.
Its changed source pin also requires a new current-test receipt. Existing CLI
receipts are reused only with identical command/configuration dependencies.
Mathematics, published atlas/grammar/coordinate deltas and source evidence are
unchanged. Their validation-path pins were explicitly deferred to closure.
No earlier evidence is erased or retrospectively relabelled as final review.
