# Work 906 — Blinded proof/Kähler corpus freezes the search boundary

Status: complete. Date: 2026-09-03.

The corpus builder is
[apoly/proof_kahler_reflection_corpus.py](apoly/proof_kahler_reflection_corpus.py).
It writes the anonymous corpus
[evidence/proof-kahler-reflection-corpus-v1.json](evidence/proof-kahler-reflection-corpus-v1.json)
and the separately sealed deck
[evidence/proof-kahler-reflection-attacks-v1.json](evidence/proof-kahler-reflection-attacks-v1.json).

## Discovery input

Nine fresh evidence archives are pinned but not replayed.  Eighty-four rows
in nine anonymous families retain types, guards, maps, two homological
degrees, metric residuals, exact coordinates, and source status.  Work
numbers, lineage names, paper vocabulary, conjecture names, and intended
cross-links are removed.

Fourteen productions are fixed before search.  They cover balanced defects,
path-to-endpoint homology, exact language sharing, transparent proof macros,
Gram pullbacks, rank skips, monotone coordinate lifts, logarithmic receipts,
branch-oriented signs, determinant-minor polynomials, obligation complements,
and strict observer collisions.

Twenty-four adversarial cases are sealed outside Work 907.  They test every
dangerous promotion boundary in Works 897–905, including zero Euler defects,
sample-only provenance, path deletion, self-certified macros, missing metric
receipts, lost endpoint centers, branch reversal, one-obligation slicing,
and finite evidence masquerading as a global conjecture.

Search can propose review requests and preserve all derivations.  It cannot
promote a theorem.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m proof_kahler_reflection_corpus
```

No historical Work was replayed.

> **Freeze evidence, not ontology.**
