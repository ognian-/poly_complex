# Work 427 — Equivariance requires contractible stabilization

Status: complete. Date: 2026-08-30.

The Work 426 comparison is exact but not yet a tensor product
`H_E6 tensor R`: only the three basis classes `(y^2,xy,xy^2)` carry a Connes
leaf.  This asymmetry matters.  A direct coordinatewise lift of Coxeter
monodromy has 330 nonzero images whose target cells do not exist.  Shared
homology alone does not make a resolution equivariant.

The smallest uniform repair adds one contractible Connes leaf to each of the
other three bar fibers.  The ranks change by the acyclic vector

```text
(54,135,111,30),
```

and the stabilized resolution is

```text
180 -> 726 -> 972 -> 432 -> H_E6.
```

Its boundary ranks are `(426,546,180)` and its homology remains
`(6,0,0,0)`.  Explicit projection, section, and signed homotopy maps give an
SDR back to the original Work 426 complex with zero failures in every
degree.  The added cells are scaffolding, not new semantic classes.

The uniform complex now factors literally as

```text
H_E6 tensor R_(proof,bar,analytic).
```

Consequently the order-twelve Coxeter matrix `M` and the non-scalar Work 414
polarization

```text
D = G_res^(-1) C_E6
```

lift coordinatewise through degrees zero to three.  All differential and
contracting-homotopy commutators vanish, `MD=DM`, and both the residue and
intersection forms are `M`-invariant.

Upstairs, the pulled-back forms on the 432 zero-cells each have rank six and
radical rank 426.  The radical is exactly the augmentation kernel; every
boundary lies in it because `q d_1=0`.  On homology the determinants recover
`432` and `3`, and the identity

```text
C_E6 = G_res D
```

descends unchanged.  Thus pairing is attached intrinsically to the semantic
quotient while the resolution carries equivariant witness history.

Every one of the 180 stabilized proof/bar/analytic cubes also admits a
four-dimensional Coxeter transport prism, with zero top-boundary failures.

Finally, the standard HKR normalization is compatible with this descent:
the top projection factor `1/2!` and the doubled top section are reciprocal,
so they repair Connes/de Rham naturality without rescaling the homological
pairing.  This still does not construct the MF negative-cyclic pairing.

```text
report  Coh_poly/work427-e6-triresolution-polarization/v1
digest  d938e6762793c2c9ae85eb53e9deb4694299b739a2b78daa3f2d3d5312323ded
```

> **Freeze evidence, not ontology.**
