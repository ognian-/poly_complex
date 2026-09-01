# Work 694 — Associahedral products split into affine and metric gates

Status: complete. Date: 2026-09-01.

Every diagonal (d) of an (n)-gon splits it into polygons of sizes (p,q)
with (p+q=n+2).  The corresponding associahedral facet has the exact
combinatorial product

\[
F_d(K_{n-1})\cong K_{p-1}\times K_{q-1}.
\tag{694.1}

This Work asks two strictly stronger questions for each realization from Work
693:

1. Does the canonical labelled product map extend to an affine map from the
   selected lower-dimensional realizations onto the facet?
2. If it does, what is its metric distortion form?

The executable panel is
[`apoly/associahedral_facet_distortion.py`](apoly/associahedral_facet_distortion.py),
with archive
[`evidence/associahedral-facet-distortion-v1.json`](evidence/associahedral-facet-distortion-v1.json).

## The two-stage residual

Choose a deterministic affine basis of product vertices.  It defines the
unique affine interpolant (A_d x+b_d) matching that basis.  The remaining
vertex discrepancies form an **affine realization residual**

\[
r_v=y_v-(A_dx_v+b_d).
\tag{694.2}

Only when every (r_v=0) is there a global canonical affine attachment.  In
that sector, the tangent metric defect is

\[
\boxed{\Delta_d=A_d^{\mathsf T}G_{F_d}A_d
       -(G_{K_{p-1}}\oplus G_{K_{q-1}}).}
\tag{694.3}

For a nonzero affine residual, the basis interpolant is not called a global
map and no global metric defect is assigned to it.

## Exact bounded outcome

For (n=5,6,7), all diagonals and all three realization families give 84
comparisons:

```text
84 exact labelled combinatorial products
45 canonical affine products
39 nonzero affine realization residuals
15 exact isometries
25 exact conformal maps
54 chosen-ear comparisons
27 affine-exact chosen-ear maps.
```

The family profiles are:

| realization | facets | affine exact | nonaffine | isometric | nonzero metric defect |
|---|---:|---:|---:|---:|---:|
| GKZ | 28 | 15 | 13 | 6 | 9 |
| Loday | 28 | 15 | 13 | 9 | 6 |
| kinematic | 28 | 15 | 13 | 0 | 15 |

The identical affine counts do not mean identical defects.  Their metric-rank
profiles differ:

```text
GKZ:       rank 0^6, rank 1^3, rank 2^6
Loday:     rank 0^9, rank 1^6
kinematic: rank 1^5, rank 2^5, rank 3^5.
```

The nonaffine cases first appear at the hexagon: four per realization.  At
the heptagon there are nine per realization.  This is specifically failure
of the canonical labelled map between the selected standard factor
realizations and the selected facet realization.  It does not claim that no
unlabelled vertex permutation or differently normalized factor realization
could be affine.

## Chosen-ear consequence

Work 70's chosen-ear construction remains an exact cellular embedding and
preserves the polynomial flip defects.  Metric realization is stricter:
only 27 of the 54 realization-specific ear comparisons are affine exact.
Thus an ear may preserve:

- triangulations, flips, and face incidence;
- the declared polynomial potential differences; yet
- fail to preserve the selected affine or Euclidean realization.

The residual hierarchy now reads

\[
\boxed{
\text{combinatorial product}
\longrightarrow
(\text{affine map},r_{\rm aff})
\longrightarrow
(\Delta_{\rm metric}\text{ when }r_{\rm aff}=0).}
\tag{694.4}

This is the first concrete example in the campaign where the failure type
itself changes depending on the layer being observed.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" sage -c \
  'import associahedral_facet_distortion as m; m.self_check()'
```

Frozen report digest:

```text
328967e6060a2c5d61a3d6b7b1a65ed9a2cc10c7234f244bf4a7ef20ebb9ecfe
```
