# Work 262 — A Bounded Taylor–ETP Higher Proof Cell

Status: complete.

Date: 2026-08-28.

## 1. The missing constructor can be supplied honestly

The frozen ETP inventory has declared `rewrite:2` correction cells and a
supplied `rewrite:3` coherence cell, but no general `rewrite:4` constructor.
This work does not rewrite that result.  It adds one explicitly bounded Taylor
sector.

Each prime-weighted Taylor face becomes an admitted `rewrite:3` proof cell
only because it retains:

- its literal factor-address trace;
- polynomial coefficients and orientation;
- an exact signature adapter;
- a named declaration;
- the verified three-term syzygy boundary.

The four child cells are then bound by

```text
declared-taylor-volume-0123/v1
role = rewrite:4
boundary = (-x3,+x2,-x1,+x0)
```

and their polynomial boundaries cancel exactly.  The volume cell is therefore
an admitted higher proof in this Taylor–ETP sector.

## 2. Admission is not endpoint equality

Five attacks are rejected:

- equal endpoints without a trace;
- a missing declaration;
- the unweighted shell, whose factor residual has six nonzero entries;
- a corrupted child digest;
- denial of the exact fully declared cell.

Thus Work 197's missing-constructor result remains true for its inventory,
while the new constructor shows exactly how that boundary can be reopened.

## 3. Consequence

ETP gained a genuine higher proof constructor, but only through a typed
factor adapter and only for the four-generator coordinate-prime Taylor
sector.  This is stronger than a formal cellular volume and narrower than
generic ETP higher completeness.

```text
report identifier  Coh_poly/work262-taylor-etp-higher-proof/v1
report digest      44e99f4f1dcfd31a4bd00a14d3fb658f3c584e177a5a8517385223b6906ba020
source sha256      1bf441ea10411add8810a261920e6a7f79933340ff2721987f5fe8464f77078b
```

> **Freeze evidence, not ontology.**
