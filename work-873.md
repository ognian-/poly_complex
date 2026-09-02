# Work 873 — Anonymous curved-metric reflection corpus

Status: complete. Date: 2026-09-02.

The corpus builder is
[apoly/curved_metric_reflection_corpus.py](apoly/curved_metric_reflection_corpus.py).
It freezes a discovery corpus in
[evidence/curved-metric-reflection-corpus-v1.json](evidence/curved-metric-reflection-corpus-v1.json)
and a separately sealed attack deck in
[evidence/curved-metric-reflection-attacks-v1.json](evidence/curved-metric-reflection-attacks-v1.json).

## Discovery without ceremony

Sixteen fresh campaign archives are hash-pinned, but none is replayed.  They
yield 46 anonymous rows in seven table families.  Work numbers, lineage names,
paper terminology, theorem labels, and intended conclusions are removed.
Coefficient sorts, guards, domains, maps, and witness fields remain, because
removing them would make the experiment untyped rather than blinded.

Ten grammar productions are frozen before search.  They may propose
polynomial identities, recurrences, Gram factorizations, kernels, guarded
implications, observer collisions, correction receipts, gauge invariance,
staged composition, and strict information orders.

Eighteen attacks are sealed separately and explicitly hidden from Work 874.
They cover central and wrapped false zeros, indefinite metrics,
determinant/valuation collisions, zero outputs with nonzero witnesses,
reflection guards, Horn failure, sheet and jet collisions, nonunit pivots,
missing realizations, non-square-zero towers, regime leakage, missing
Maurer--Cartan data, and false Kähler promotion.

Search may only raise a review request with a predicted failure domain.  The
corpus cannot promote mathematics.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m curved_metric_reflection_corpus
```

All 15 corpus/deck checks pass. Corpus SHA-256:
`c151a8048bc665711596c41ea5c3c0743a76daeb0c44b3348bb901f028133ec1`.
Attack-deck SHA-256:
`0f3498ae09f9a079517a617bfa7b5b438c88bc35f59600f1a968cdfac7257a06`.
Report digest:
`22f49eaa1254ed2d5f85e7ec7810da56cc8e204bbc48a8107e4d5d6ae3ae84ca`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
