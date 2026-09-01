# Work 696 — The associahedral near-Johnson conflict is an exact metric residual

Status: complete. Date: 2026-09-01.

The three-dimensional associahedron (K_5) has the combinatorics of a
triangular bipyramid with all five original vertices truncated: 14 vertices,
21 edges, three quadrilateral facets, and six pentagonal facets.  Its
near-miss among Johnson solids is not merely pictorial.  In the natural
(D_{3h})-symmetric truncation family, regular pentagons and square
truncation faces impose two incompatible exact equations on the same cut
ratio.

The executable certificate is
[`apoly/near_johnson_associahedron.py`](apoly/near_johnson_associahedron.py),
with archive
[`evidence/near-johnson-associahedron-v1.json`](evidence/near-johnson-associahedron-v1.json).

## Unit-resultant obstruction

Let (r=b/a) be the relevant ratio of the two symmetric truncation
fractions.  Planarity of each equatorial quadrilateral gives

\[
2r-3=0,
\]

whereas the diagonal law of a regular pentagon gives

\[
r^2-r-1=0.
\]

At (r=3/2), the second polynomial is (-1/4), and

\[
\boxed{\operatorname{Res}_r(r^2-r-1,,2r-3)=-1.}
\tag{696.1}
\]

Thus the two requirements have no common algebraic solution.  This is a
primitive integral certificate, not a floating-point discrepancy.

The scope matters: (696.1) excludes an exact Johnson realization only in the
(D_{3h})-symmetric base-truncated triangular-bipyramid family.  It is not a
global non-realizability theorem for every conceivable embedding of the
associahedral face lattice.

## Frozen near-realization residual

To retain the information lost when exact compatibility fails, the Work
freezes a nine-component dimensionless residual:

- two nonreference pentagon edge-square ratios;
- five pentagon diagonal-square ratios against
  (arphi^2=(3+\sqrt5)/2); and
- two planar-quadrilateral diagonal-square ratios against (2).

For the rational chart point

\[
a=\frac{190033}{500000},
\qquad
h=\frac{138081}{250000},
\]

the squared residual norm is an exact element of
(mathbb Q(\sqrt5)), enclosed by

\[
0.084217182172309901765928211672710591420410693\ldots,
\]

and the maximum absolute component is

\[
0.1680911276648303905281979628595326312938397539572\ldots.
\]

Twenty-five numerical starts converge to the same nearby basin, with
objective (0.08421718209177345).  That search is recorded only as a
visibility aid: neither global optimality nor a universal near-Johnson
threshold is claimed.

## Geometry and rigidity certificates

The rational coordinates use the physical Gram metric
(operatorname{diag}(1,3,1)).  Exact convex-hull computation certifies:

```text
dimension 3, vertices 14, edges 21, facets 9
facet histogram: 3 quadrilaterals + 6 pentagons
```

All nine declared facets are planar, and both the declared skeleton and the
convex-hull graph are isomorphic to the independently reconstructed (K_5)
flip graph.

The bar-and-joint skeleton has rigidity rank 21, no self-stresses, and 15
infinitesimal flexes modulo rigid motions.  Adding all within-face pair
constraints raises the rank to the maximal 36, leaves 21 stresses, and
removes the flexes.  Hence the near-Johnson discrepancy lives in face metric
compatibility, not in the bare graph:

\[
\boxed{
\text{associahedral incidence}
\;<\;
\text{planar-face realization}
\;<\;
\text{regular-face metric}.}
\tag{696.2}
\]

This gives a concrete example of the campaign's governing principle.  When
an exact metric condition fails, folding should preserve its typed residual
rather than discard the realization as a dead end.  Equation (696.1) is the
obstruction; the nine-vector is the retained geometry.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" sage -c \
  'import near_johnson_associahedron as m; m.self_check()'
```

Frozen report digest:

```text
14d66969abaa85e9ac61ace858df7dbf8449991135fdbc4f4f4dc53cf96873b6
```
