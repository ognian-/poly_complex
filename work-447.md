# Work 447 — Coordinate order is homotopy, not equality

Status: complete. Date: 2026-08-30.

Let `j_x` and `j_y` be the corrected factorial-HKR sections constructed from
the two coordinate orders.  Their difference

```text
Delta=j_x-j_y
```

is a chain map into `ker(q)`.  Work446 therefore supplies the internal filler

```text
S=H_q Delta,

D S+S d=Delta.
```

The proof uses both facts that `q Delta=0` and `D Delta=Delta d`; HKR
vanishing alone would not have been enough.

A weighted reconstruction checks the homotopy and kernel equations on 144
form/weight pairs through weight two.  All close.  On the original input
`xy`, the sections agree through weight one and differ at weight two by the
same 26 bar terms reported in Work441.  The first filler has eight terms.
Its bare Hochschild boundary is not the whole difference: the
`S(df wedge+u d)` contribution is essential.  Including it closes exactly.

Thus coordinate order remains visible in literal representatives but
disappears in the derived comparison.  The section is not declared
canonical as a chain map; its homotopy class is order-independent relative
to the constructed contraction.

```text
report  Coh_poly/work447-coordinate-order-homotopy/v1
digest  9f94455e980a036b4e5590b18aa47720920fba67e25c2f1185cc638145037792
```

> **Freeze evidence, not ontology.**
