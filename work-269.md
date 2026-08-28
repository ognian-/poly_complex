# Work 269 — Native Tetrahedral Coherence and Taylor Recurrence Theorem

Status: complete.

Date: 2026-08-28.

## 1. Promoted theorem

For finite free chain complexes over a commutative coefficient ring, the Hom
differential on a degree-`r` map is

```text
delta_r(f) = d f - (-1)^r f d.
```

Consequently,

```text
delta(Q) = dQ + Qd
delta(H) = dH - Hd
delta(K) = dK + Kd,
```

and `delta^2=0`.  The symbolic parity cancellation and nonzero-differential
fixtures in degrees one, two, and three all pass; reversing each required
parity leaves a nonzero residual.

For the admitted oriented cellular tetrahedron, four native faces have
`H=-f`, and the native volume has `K=-t` with

```text
dK = (1,-1,1,-1),
```

the alternating `H` shell.  Reversing only `K` leaves residual
`(2,-2,2,-2)`.  Without the volume the shell generates `H2=Z`; attaching it
with multiplicity `m` gives `Z/m` (with `m=0` interpreted as `Z`).  This is a
genuine four-chart/fourfold-core model, not a filler inferred from compatibility.

Rectangular coefficient maps preserve the graded equations.  The explicit
projection killing the coefficient vector `(0,1)` proves that arbitrary
reflection is false; the doubled attachment also yields the bounded mod-2
`(H2,H3)=(1,1)` signal and vanishes in the tested mod-3 case.

## 2. Native Taylor recurrence

Over `Z[x0,x1,x2,x3]`, the coordinate-prime Taylor/Koszul simplex has augmented
ranks `(1,4,6,4,1)` and three exact consecutive boundary products.  Its native
factor volume has weighted boundary

```text
-x3*f012 + x2*f013 - x1*f023 + x0*f123.
```

The unweighted shell fails before specialization.  Evaluation `xi=1` recovers
the cellular boundary matrices, but kills `x0-x1`; it preserves the recurrence
without identifying or reflecting factor semantics.

## 3. Guarded semantic and operational corollaries

The theorem includes only the bounded consequences actually constructed:

- one declared Taylor-backed ETP `rewrite:4` proof, not generic completeness;
- ordinary EML winding as an obstruction, with no intrinsic nonzero `H/K`;
- one supplied HDAG three-event, whose provenance is not reflected by forgetting;
- a `15*10^12`-cell virtual family stored by four schemas;
- boundary-isometric shell/fill controls defeating metric classification;
- legal spatial interchange, an explicit rewrite cube, and typed extraction
  before declared cost.

Thus object-per-dimension is a native cellular and factor realization through
degree three.  The safer global principle is still degree-of-coherence: other
carriers realize or obstruct the same boundary shape only through their own
admission data.

```text
theorem             Native Tetrahedral Coherence and Taylor Recurrence Theorem
report identifier   Coh_poly/work269-native-tetrahedral-coherence-theorem/v1
report digest       2d64fe9fca8c079b378f7361423f6dbb2f0df1bb2799b4cc64829b50a558af41
source sha256       028f14e763d07c252d16237e44f71c47c5eb9b58a960c9600c6d3f73c1a9897a
tournament score    42/42
```

> **Freeze evidence, not ontology.**
