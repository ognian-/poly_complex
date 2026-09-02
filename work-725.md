# Work 725 — Gale and compound-minor lift of the adjoint

Status: complete. Date: 2026-09-02.

The higher-corank relation object is now explicit.  The executable proof
atlas is
[apoly/gale_compound_adjoint.py](apoly/gale_compound_adjoint.py),
with frozen evidence
[evidence/gale-compound-adjoint-v1.json](evidence/gale-compound-adjoint-v1.json).

## Complementary Plücker coordinates

Let \(W\in\mathbb Q^{n\times m}\) have full column rank and let
\(G\in\mathbb Q^{n\times r}\), \(r=n-m\), have columns spanning
\(\ker W^{\mathsf T}\).  For every \(m\)-subset \(I\), with complement
\(J=I^c\), exact computation confirms the determinant-line identity

\[
\boxed{
\det W_I
=\kappa\,\epsilon(I,J)\det G_J.}
\tag{725.1}
\]

Here \(\epsilon(I,J)\) is the shuffle sign and \(\kappa\ne0\) is independent
of \(I\).  This is not merely a finite pattern: the columns of \(W\) and
\(G\) are orthogonal complementary subspaces, so

\[
\bigwedge^m\operatorname{col}(W)
=\kappa *\bigwedge^r\operatorname{col}(G)
\]

in the one-dimensional determinant line.  Equation (725.1) is its
coordinate expansion.

Substituting (725.1) into Work 724's dual-cone formula gives

\[
\boxed{
\operatorname{Adj}_T(W,h)
=|\kappa|\sum_{I\in T}
 |\det G_{I^c}|\prod_{j\in I^c}h_j.}
\tag{725.2}
\]

This is the missing relation-space constructor.  A rank-\(r\) relation
space contributes its top exterior coordinates, and those coordinates pair
with degree-\(r\) complementary wall monomials.

## Exact scope

Equation (725.2) agrees with the direct adjoint for:

- moment polygons of relation ranks \(1,2,3,4,5\), across all 195 dual
  triangulations;
- a nonsymmetric rank-two pentagon, across all five triangulations; and
- the rank-two simple three-polytope of Work 724.

For a quadrilateral, the maximal Gale minors are the entries of one relation
vector, so (725.2) specializes exactly to Theory 49's signed circuit halves.
For a pentagon, the coefficients are \(2\times2\) minors of a two-column
Gale matrix.  The old linear-circuit ansatz was therefore one exterior
degree too low, not conceptually unrelated.

## Basis freedom and intrinsic normalization

A Gale basis is not canonical.  Under \(G\mapsto GB\),

\[
\det G_J\mapsto\det(B)\det G_J,
\qquad
\kappa\mapsto\frac{\kappa}{\det B},
\]

so (725.2) is unchanged.  Nontrivial basis changes, including orientation
reversal, pass on all seven fixtures.

The metric normalization has a useful exact form:

\[
\boxed{
\kappa^2\det(G^{\mathsf T}G)
=\det(W^{\mathsf T}W).}
\tag{725.3}
\]

Both sides are Cauchy–Binet norms of the complementary compound blades.
Moreover,

\[
W(W^{\mathsf T}W)^{-1}W^{\mathsf T}
+G(G^{\mathsf T}G)^{-1}G^{\mathsf T}=I_n.
\tag{725.4}
\]

Thus the adjoint normalization and the metric orthogonal splitting see the
same pair of determinant lines, while absolute canonical weights discard
their relative orientation.  This is a new, precise metric connection.

Positive wall rescaling \(W\mapsto DW\) transports \(G\mapsto D^{-1}G\).
The Gale coordinates inverse-scale on their selected rows, \(\kappa\) gains
\(\det D\), and the numerator and denominator gain the same total factor.
The canonical density remains invariant.

## What has and has not become intrinsic

The pair

\[
(\text{Gale determinant line},\text{wall-evaluation map})
\]

constructs the adjoint independently of a Gale basis.  A naked Gale
configuration does not: it does not retain the functions \(h_i(X)\), their
canonical normalization, or which bases form a triangulation of the dual
cone.  Work 726 will test whether the remaining choice is exactly secondary
geometry and whether its flips carry the expected Plücker fillers.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import gale_compound_adjoint as m; print(m.self_check())'

Frozen report digest:

    52f0bf31ba281d713044b16f37061666a4ad999c16ad9fb4205198068752a656

> **Freeze evidence, not ontology.**
