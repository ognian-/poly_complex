# Work 425 — The proof and bar models meet by a biresolution

Status: complete. Date: 2026-08-30.

The tempting direct comparison between the proof-occurrence model `P` and
the normalized-bar equation model `B` is destructive: a composite through
their common six-dimensional quotient forgets both named contractible
kernels.  The first literal intersection is instead their componentwise
tensor product over

```text
H_E6 = span{1,y,y^2,x,xy,xy^2}.
```

The two source resolutions and their common refinement have ranks

```text
P:                 30 -> 36 -> H_E6,
B:                 15 -> 21 -> H_E6,
P tensor_H_E6 B:   75 -> 195 -> 126 -> H_E6.
```

Exact rational elimination gives boundary ranks `(120,75)` and homology
ranks `(6,0,0)`.  More strongly, explicit quotient, section, and two
homotopies satisfy all SDR equations in degrees zero, one, and two.  The
75 degree-two generators are oriented squares: each records the coherence
between one proof adapter and one first-layer bar filler.

There are also explicit nondestructive SDR projections from the common
refinement back to each source:

```text
P tensor_H_E6 B  <=>  P,
P tensor_H_E6 B  <=>  B.
```

Every chain-map, section, projection-section, and homotopy equation holds
entrywise.  Thus the comparison does not identify unlike witnesses; it
places them on perpendicular axes and fills their commutator squares.

Here `B` is still the finite equation-resolution macro extracted from the
first normalized-bar perturbation layer.  Its 15 edges point to the actual
bar fillers of Works 420–421, but this work does not claim a completed
curved cyclic resolution or a matrix-factorization Chern-character map.

```text
report  Coh_poly/work425-e6-proof-bar-biresolution/v1
digest  5a2171f392fd94f74ae50ceee9af13581c52cae416de3d5c7b791bda3c593da9
```

> **Freeze evidence, not ontology.**
