# Work 417 — The Earned Adapter Cell Complex

Status: complete. Date: 2026-08-30.

The six cycles isolated in Work 416 now receive six oriented comparison
2-cells.  For every E6 basis class, a direct presentation-to-Brieskorn macro
is compared with its presentation-to-Jacobian-to-Brieskorn factorization.
With cellular orientation read from the Brieskorn root toward the chart, the
boundary is

```text
direct macro - (Brieskorn -> Jacobian) - (Jacobian -> presentation).
```

The resulting integral cellular resolution has ranks

```text
C2 -> C1 -> C0 -> H_E6
 6     36    36      6.
```

Its boundary ranks are `(6,30)`, its homology is `(6,0,0)`, and the kernel of
the augmentation to `H_E6` is acyclic.  Explicit homotopies satisfy the SDR
law in all three degrees.  This is not an ornamental polyhedron: deleting a
boundary term restores the Work-416 cycle defect.

The structural discovery is the factorization

```text
A_E6 = H_E6 tensor R_chart,
```

where the six-chart presentation resolution `R_chart` is contractible.  The
fold is its augmentation.  The semantic E6 object and its representations
are therefore separated without becoming unrelated: the arrangement of
charts is a resolution carrying explicit comparison history.

Over `Q(zeta_12)`, Coxeter monodromy and the Work-414 polarization lift to
every cell degree.  The differential, quotient, section, and both
contracting homotopies are equivariant; the lifted operators commute; and
monodromy has order twelve everywhere.  The exact integral-rectangle to
Fourier eigen-equation fixes the phases.

This earns one dimension-three coherence cell.  It has the shape

```text
filled comparison triangle x Coxeter transport interval,
```

and its boundary equation says that transporting a 2-cell boundary equals
the boundary of the transported 2-cell.  Together with homotopy naturality
and `Lift(MD)=Lift(M)Lift(D)=Lift(D)Lift(M)`, this is the checked prism law,
not an inferred filler.

The MF negative-cyclic, global rapid-decay, complex-EML, and direct
proof-resolution-to-analytic-resolution facets remain open.  Ordinary HKR
and local periods are not used to close them.

```text
report  Coh_poly/work417-e6-adapter-cell-complex/v1
digest  f23624b4b0276a9d4f22d34ec4665952059ea7b07b5567b8188d14f379583f86
```

> **Freeze evidence, not ontology.**
