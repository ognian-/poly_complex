# Work 244 — Intrinsic-H candidate screen

Status: complete.

Date: 2026-08-28.

## 1. The oriented triangle wins the cheap screen

Take vertices `v0,v1,v2`, oriented edges `e01,e12,e02`, and the supplied
face `f012`. Its cellular boundary is

```text
d(f012) = e01 + e12 - e02.
```

The correction pasted through presentation `v1` is `e01+e12`; the direct
correction is `e02`. Hence

```text
Qdirect - Qpaste = e02 - e01 - e12 = d(-f012).
```

Thus `H=-f012` is nonzero, has the right degree, and comes from the carrier's
own oriented cell rather than a coherence thickening or rank skip. The
experiment checks `d1*d2=0`; keeping `H` while reversing its required sign
leaves residual `(-2,-2,2)`. Removing the face leaves the same nonzero edge
cycle as an obstruction.

## 2. The other candidates remain open

Strict scalar tensor associativity gives equal values but only the zero
discrepancy, with no degree-two generator in the cheap fixture. It can be
reopened by supplying a genuine dg associator or syzygy.

The ETP inventory has a literal, admitted macro/expansion proof constructor,
so its proof cell is intrinsically meaningful. But that bounded constructor
does not bind three edge derivations into direct-versus-pasted form. It can be
reopened when such a proof boundary is supplied; endpoint equality alone is
still insufficient.

The frozen screen scores the candidates `6/3/4`. This selects the oriented
cellular carrier for construction without declaring the others impossible.

## 3. Consequence

For the first time in this lineage, the recurrence's secondary datum is not
merely accommodated by a carrier: the selected carrier's own face boundary
*is* the recurrence. This is evidence for object-per-dimension—vertices,
edges, and faces realize presentations, corrections, and comparisons here—
but only inside an explicitly admitted oriented cellular sector.

> **Freeze evidence, not ontology.**
