# Work 902 — Presentation change has a Gram metric receipt

Status: complete. Date: 2026-09-03.

The finite exact probe is
[apoly/kahler_presentation_metric_descent.py](apoly/kahler_presentation_metric_descent.py),
with canonical evidence in
[evidence/kahler-presentation-metric-descent-v1.json](evidence/kahler-presentation-metric-descent-v1.json).

## Parallel-arrow frames

For parallel arrow operators `A=(A_i)` and a symmetric arrow metric `W`, set

\[
 \mu_W(A)=\sum_{ij}W_{ij}(A_i^*A_j,\;A_iA_j^*).
\]

If `B=UA`, direct expansion gives

\[
 \boxed{\mu_{U^{-T}U^{-1}}(B)=\mu_I(A).}
\]

Consequently the canonical metric is invariant under unitary arrow-frame
changes.  General invertible changes carry the explicit Gram residual
`U^*U-I`; transporting the metric removes it.  All 6,144 finite rational
matrix panels verify the law exactly.  Invertible changes of a relation
generator list preserve its row span in all 96 panels.

## Rank-skipping Tietze moves

Adjoining an arrow forced to zero contributes zero to the moment relation.
Duplicating an arrow by the relation `b=a`, however, doubles its canonical
quadratic contribution.  This is not declared a counterexample to
Conjecture 5.8: the rectangular incidence `T=(1,1)^T` has Gram matrix `2`,
and weight `diag(1/2,1/2)` restores the source moment exactly.  Rank-skipping
presentation changes therefore obey the same metric-receipt law as square
frame changes.

This proves an elementary finite presentation sector and supplies a sharper
reduction of the global problem: presentation independence must descend the
arrow metric, star structure, universal seminorm, and completion across a
presentation groupoid.  It is not established by BGP reflection, and the
full Conjecture 5.8 remains open.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m kahler_presentation_metric_descent
```

No historical Work was replayed.

> **Freeze evidence, not ontology.**
