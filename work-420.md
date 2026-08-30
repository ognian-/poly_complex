# Work 420 — The First Normalized Curved-Bar Layer

Status: complete. Date: 2026-08-30.

The 36 symbolic Work-410 residuals were expanded along the two monomials of

```text
f_0=x^3+y^4.
```

For each of the six E6 top-form labels and each curvature monomial, Work 420
constructs the complete normalized monomial bar bases in the relevant
multidegree and solves

```text
b_2 h = b_0 i_HKR
```

by a deterministic exact rational splitting.  All twelve components are in
the boundary image.  The result contains

```text
72 expanded curvature residual terms,
428 explicit normalized filler terms,
2114 total pivot directions across the twelve multidegrees.
```

Every filler satisfies its Hochschild boundary exactly, and every bar slot
is nonunit.  The ordinary six antisymmetrizers are literal cycles and project
to the six expected top forms.  On the tested chains,

```text
b_2^2=0,
b_0^2=0,
b_2 b_0+b_0 b_2=0.
```

Two sign controls are decisive: omitting the cyclic Hochschild face makes all
six antisymmetrizers noncycles, while unsigned curvature insertion makes the
mixed anticommutator nonzero in 96 terms.

This constructs `-h b_0 i_HKR`, the first genuine curved-HKR correction.  It
does not call that finite layer the completed series: `b_0 h b_0 i_HKR`
remains the next residual, and Connes `B` has not yet been attached.

```text
report  Coh_poly/work420-e6-normalized-bar-splitting/v1
digest  895844d2144ac47d52c4e0cd10172aa56c179119473b3ab75ab1e8c608b315c6
```

> **Freeze evidence, not ontology.**
