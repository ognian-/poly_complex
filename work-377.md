# Work 377 — Cayley Systems and the ICIS Boundary

Status: complete. Date: 2026-08-29.

Systems of equations now meet the vanishing line through an honest dual
multiplier object.  For eight transverse systems

```text
F = (x^a-1, y^b-1),
W_F = lambda_1 F_1 + lambda_2 F_2,
```

the full tensor Fourier map identifies the `ab`-dimensional coordinate
algebra with the `ab` solution chains.  The Cayley Hessian at each lifted
solution is the block matrix with determinant `det(dF)^2`, so every one is a
Morse critical point.  Six equation-basis changes verify exactly that
`F -> A F` and `lambda -> A^(-T) lambda` leave the potential invariant.  A
fixed scalarization of the equations does not have this naturality.

The comparison reveals more than a bridge.  Its Fourier modes split as

```text
1  +  (a-1)  +  (b-1)  +  (a-1)(b-1)  =  ab.
```

Removing only the trivial character gives reduced system homology.  The
Thom–Sebastiani join selects precisely the last, bivariately nontrivial
sector.  Thus system, reduced-system, and hypersurface vanishing objects are
related by a visible stratification, not identical ranks.

Three singular controls also locate the ICIS obstruction: when `dF` loses
rank, `ker(dF)^T` leaves positive-dimensional multiplier directions, so the
naive Cayley critical locus is not isolated.  No general singular-ICIS map or
unoriented Morse-label-to-thimble map is claimed.

```text
report  Coh_poly/work377-icis-cayley-system-boundary/v1
digest  fd108c3bbf3e4ca11e8c15f2fbf75b9d2187ae73c68fa2b7aaed3fc05730f4b0
source  244bdb23f80f3a8854b239f65be8ef77665dd4543a67ff55f39b811f7972676e
```

> **Freeze evidence, not ontology.**
