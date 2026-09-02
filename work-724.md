# Work 724 — Exact dual-cone adjoint atlas

Status: complete. Date: 2026-09-02.

The campaign's first construction is exact and unexpectedly decisive.  The
executable atlas
[apoly/dual_cone_adjoint_atlas.py](apoly/dual_cone_adjoint_atlas.py)
implements the dual-cone formula from
[Canonical forms of polytopes from adjoints](https://arxiv.org/abs/2504.07272)
and compares it with independently triangulated primal canonical forms.
Its frozen evidence is
[evidence/dual-cone-adjoint-atlas-v1.json](evidence/dual-cone-adjoint-atlas-v1.json).

## The missing degree is a complement degree

Let (P\subset\mathbb P^d) have (f) physical walls
(h_i(X)=w_i\cdot X), and let (W) have rows (w_i).  For a simplicial
cell (I) of a triangulation of the dual cone, define

\[
A_T(X)=\sum_{I\in T}
 |\det W_I|\prod_{j\notin I}h_j(X).
\tag{724.1}
\]

Every (I) has (d+1) rows.  Consequently each complement has

\[
f-(d+1)=\dim\ker(W^{\mathsf T})=:r
\tag{724.2}
\]

members, and every term of (724.1) has degree (r).  The higher-corank
degree is therefore not produced by choosing one vector from the relation
space.  It is produced by multiplying the walls *complementary to a basis*
of the wall configuration.

This is the first important answer to Theory 49's opening:

\[
\boxed{
\text{adjoint degree}
=\text{wall-relation rank}
=\text{complement cardinality}.}
\tag{724.3}
\]

The equality of (724.1) across triangulations and its identification with
the canonical numerator are known adjoint theorems, not claimed here as new.
What is new to this project is the exact route by which their complement
structure repairs the failed one-circuit ansatz.

## Exact polygon evidence

For moment-curve polygons with (n=4,5,6,7,8), all

\[
2+5+14+42+132=195
\]

dual triangulations give one polynomial.  In every case it equals the
numerator obtained independently by summing primal triangle canonical
forms over a fan and clearing the physical wall product.  The degrees are
(1,2,3,4,5), exactly the relation ranks of the (n\times3) wall matrices.

A separate nonsymmetric pentagon reproduces the rank-two quadratic result.
Its adjoint vanishes at every intersection of nonincident supporting lines.
Indeed all six polygon fixtures annihilate every residual point.

For positive wall rescalings (h_i\mapsto s_i h_i), both numerator and
denominator scale by

\[
\prod_i s_i,
\]

so the canonical rational density is unchanged.  This makes the raw
normalization covariance explicit instead of silently primitive-normalizing
the wall data.

## A genuinely three-dimensional control

The atlas also constructs a simple three-polytope with (f)-vector

\[
(1,8,12,6,1).
\]

Its six wall rows have rank four and a two-dimensional relation space.  A
dual tetrahedralization gives a quadratic adjoint, an independent primal
tetrahedralization gives exactly the same canonical numerator, and the
quadratic vanishes identically on all three residual lines associated with
nonmeeting facet pairs.

Thus (724.3) is not a planar coincidence.  The evidence also avoids the
regular-cube degeneration, where the homogeneous quadratic can become a
constant in a special affine chart.

## Discovery boundary

Work 724 has not yet shown that (724.1) is intrinsically a function of the
Gale configuration, nor that its triangulation terms form a positive
certificate complex.  Determinants, wall products, relation-space basis
changes, and secondary cells are still separate observations.  Work 725
will test the exact compound-minor adapter rather than naming it in advance.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import dual_cone_adjoint_atlas as m; print(m.self_check())'

Frozen report digest:

    b4ac6036d1a6d408886682b828e5b6d8c21d47cbd84760677eebf1f9a7c76a60

> **Freeze evidence, not ontology.**
