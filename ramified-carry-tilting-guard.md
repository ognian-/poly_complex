# Ramified carry and tilting guard

Status: separating counterexample at Work 2374. Date: 2026-09-09.

The unramified length-four Witt digits over `F_2` and the Eisenstein
`pi`-digits share the same residue field and visible multiplicative residue of
`1`, but their first addition carry differs:

```text
unramified: 1+1 has depth 1,
Eisenstein: 1+1=pi^2 has depth 2.
```

Therefore multiplicative residue data and its inverse-limit compatibility do
not determine the additive carry law.  Ramification/untilt data is a genuine
typed input, not recoverable from the common shadow.  This blocks any inferred
perfectoid tilting theorem while leaving a precise port for one.

Evidence: [certificate](evidence/Ramified-carry-tilting-guard-v1.json).
