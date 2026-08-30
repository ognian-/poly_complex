# Work 401 — Equivariant Homological Fold

Status: complete. Date: 2026-08-30.

The strong deformation retract is now functorial for the local Moser groupoid.
For a coordinate-flow chain map

```text
F_(a,b):C_a -> C_b,
```

define

```text
Fold(F_(a,b)) = p_b F_(a,b) i_a.
```

Because the transferred differential is zero, the SDR identities prove at all
orders

```text
Fold(id)=id,
Fold(F_(b,c)) Fold(F_(a,b))=Fold(F_(a,c)).
```

The representative square is not strict.  Its explicit 2-cell is

```text
F_(a,b)i_a-i_b Fold(F_(a,b))
  = D_b h_b F_(a,b)i_a.
```

On the kernel of `p_b`, the same `h_b` contracts the information forgotten by
the fold.  Four parameter objects, four composition triangles, three inverse
pairs, both contraction gauges, and all twelve basis/gauge homotopies satisfy
the equations exactly.

This is a precise new bridge to the fold lineage, but not an ontology merger.
The E6 construction is a **homological fold**: a chain retraction with section
and contractible kernel.  A witnessed operation fold is an occurrence-rich
surjection with joint-display data.  A typed operation-fold chain map with an
acyclic kernel and chosen contraction can induce an SDR fold; conversely, this
SDR does not reconstruct occurrences or co-realizability witnesses.

The 110 unequal coefficients of two analytic Moser gauges induce the same
minimal map.  Thus the fold extracts the invariant transport while retaining
their discrepancy as a nonzero chain-homotopy witness.

```text
report  Coh_poly/work401-equivariant-homological-fold/v1
digest  0fa548d6bcc42ca0e21d83045ce7bfedfde1a165c0357ff1c16318320ea875d2
source  14098068e91f34835937407200d401506456583ef52a071b7182c01e47e7a6d7
```

> **Freeze evidence, not ontology.**
