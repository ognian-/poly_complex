# Work 868 — Categorical metrics form a literal witness 2-fibre

Status: complete. Date: 2026-09-02.

The executable localization fixture is
[apoly/categorical_metric_two_fibre.py](apoly/categorical_metric_two_fibre.py),
with canonical evidence in
[evidence/categorical-metric-two-fibre-v1.json](evidence/categorical-metric-two-fibre-v1.json).

## The Theory 56 frontier becomes concrete

Let `R=k[[t]]`, `K=k((t))`, and

\[
L:\operatorname{Perf}(R)\longrightarrow\operatorname{Perf}(K).
\]

A metric witness on `X=K` is a framed lift `(W,alpha)` with `L(W)`
isomorphic to `K`.  Rank-one lattices `t^nR` give a vertical integer line,
but the full 2-fibre is strictly richer:

\[
W_{n,q}=t^nR\oplus k^q
\]

also localizes to `K` for every `q>=0`.

Derived reduction gives

\[
W_{n,q}\otimes_R^L k
\simeq(q+1)k\oplus qk[1].
\]

Consequently every witness has the same base central charge, while

\[
\boxed{m_q=2q+1,
\qquad E_{\rm ph}=4q(q+1).}
\]

Only `q=0` is one-phase in this fixture.  The semantic base therefore forgets
an unbounded family of metric/derived loss receipts.

## What has and has not been earned

This realizes Theory 56's witness layer as an actual isomorphism-groupoid
2-fibre with vertical rescaling.  It does not yet give a global
Grothendieck fibration.  Multiplication by `t^-2` on `K` does not lift between
the fixed witnesses `R -> R`; it lifts only after changing the target lattice
to `t^-2R`, and the construction supplies no canonical choice.

Thus the frontier advances from analogy to a local categorical model while
retaining the missing cartesian-transport problem explicitly.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m categorical_metric_two_fibre
```

All 13 checks pass. Archive SHA-256:
`eefc1553a8d80ff0ecca5df8dcb5e83ae436202babd282689f304f68dd602d57`.
Report digest:
`ecc122cfd8daa87b6ea8145efbd10564909ccb4d066cc1a5f8a2b066ccbcbc0b`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
