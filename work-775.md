# Work 775 — Theory 52 publication

Status: complete. Date: 2026-09-02.

The campaign is published as
[theory-52.md](theory-52.md), with the operational selector
[smooth-weighted-chart-observer-atlas.md](smooth-weighted-chart-observer-atlas.md)
and machine-readable
[theorem-ledger-52.json](theorem-ledger-52.json). The publication checker is
[apoly/smooth_weighted_theorem.py](apoly/smooth_weighted_theorem.py), with
evidence in
[evidence/smooth-weighted-theorem-v1.json](evidence/smooth-weighted-theorem-v1.json).

## Published core

Theory 52 promotes two mutually supporting structures:

1. a residual-complete observer lattice linking discrete relations, generated
   plots, local sections, jets, metrics, rank ideals, topology, and transport;
2. typed path-groupoid representations as the common interface for Catalan
   parameter shift, smooth holonomy, root-sheet permutations, additive
   branch/discriminant winding, and representation-relative ETP filling.

The coefficient objects remain distinct. The publication retains the exact
counterexamples showing that exponentiation loses integral winding,
permutation defect is neither additive nor complete, flat transport need not
be isometric, a tangent kernel need not give global descent, and endpoint
equality need not give a flat filling.

The 50-record ledger contains 38 closed or scoped results and twelve live
reopenings. The latter include genuine diffeological sheaves, analytic
Catalan continuation, nonlinear covariant folds, ramification/monodromy,
local-system-enriched ETP, chart Hodge theory, differential/integral
object-per-dimension, factorization branch systems, amplituhedron transport,
unknown-corpus reflection, superoptimization, and a possible global
stratified relation stack.

## Integrated documentation

The Theory 52 result is also routed into:

- [smooth-weighted-relation-chart.md](smooth-weighted-relation-chart.md);
- [typed-complex.md](typed-complex.md);
- [operation-fold-geometry.md](operation-fold-geometry.md);
- [distortion-associahedral-atlas.md](distortion-associahedral-atlas.md); and
- [geometric-relation-chart.md](geometric-relation-chart.md).

The publication pins 59 source artifacts. All seventeen pre-publication
archives contribute 291 passing checks; the 23 Lean theorems remain
warning-free and proof-escape-free.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import smooth_weighted_theorem as m; print(m.self_check())'
```

All 35 checks pass. Archive SHA-256:
`b5f6ce2b3f1425c1885155845eed03cd8f2cb6549a0db96843850707977b6df1`.
Ledger SHA-256:
`97754af106654694c95eed9006b4019ed7df9c9a30793c3dea9693d4c4e8441c`.
Report digest:
`7c8b11722ad036f9c2ddfceb11a19db2dee267a76833fbae717c30e12d7514ce`.

> **Freeze evidence, not ontology.**
