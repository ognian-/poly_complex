# Work 952 — the new frontier becomes an anonymous guarded reflection corpus

Status: complete. Date: 2026-09-03.

The corpus builder is
[apoly/braided_descent_reflection_corpus.py](apoly/braided_descent_reflection_corpus.py).
Its frozen outputs are
[evidence/braided-descent-reflection-corpus-v1.json](evidence/braided-descent-reflection-corpus-v1.json)
and
[evidence/braided-descent-reflection-attacks-v1.json](evidence/braided-descent-reflection-attacks-v1.json).

## Result

Seventeen frozen artifacts become 72 rows in nine balanced anonymous
families.  Each row retains six integer coordinates, opaque type and guard
codes, and twelve exact structural booleans.  Lineage names, paper nouns,
intended conclusions, and promotion labels are absent.  Counterexamples
remain visible as data rather than being filtered away.

Thirty-two attacks are sealed separately.  They cover incidence-from-count,
scalar-to-arrow, arity collapse, missing coherence, fake N-nilpotence,
metric/HN confusion, finite-to-completed promotion, split-to-nonsplit
promotion, missing `lim^1`, additive tilting, source-conjecture promotion,
and self-promotion by search score.  Work 953 is not allowed to read them;
they are released only to the independent Work 954 checker.

The corpus is an aid for making relations visible.  It contains no field
that can declare a theorem.

> **Freeze evidence, not ontology.**
