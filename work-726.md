# Work 726 — Secondary coherence of higher-corank adjoints

Status: complete. Date: 2026-09-02.

The global higher-corank relation has a surprisingly small local generator.
The executable atlas
[apoly/secondary_adjoint_coherence.py](apoly/secondary_adjoint_coherence.py)
and its frozen
[evidence/secondary-adjoint-coherence-v1.json](evidence/secondary-adjoint-coherence-v1.json)
extend the source-chain coherence of Work 712 to the adjoint itself.

## Every flip is a contextual rank-one circuit

Let \(a<b<c<d\) be the four walls involved in a flip, and write
\(\Delta_{ijk}=\det(w_i,w_j,w_k)\).  The two local dual
triangulations differ by

\[
\Delta_{abc}h_d+\Delta_{acd}h_b
-\Delta_{abd}h_c-\Delta_{bcd}h_a=0.
\tag{726.1}
\]

Equation (726.1) is the four-row cofactor syzygy evaluated on \(X\).  A
generic symbolic \(4\times3\) matrix proves it identically by Laplace
expansion.

Inside an \(n\)-gon, all walls outside the quadrilateral are spectators.
The global adjoint difference factors as

\[
\boxed{
A_{T'}-A_T
=\pm\left(\prod_{j\notin\{a,b,c,d\}}h_j\right)
 \left(
 \Delta_{abc}h_d+\Delta_{acd}h_b
 -\Delta_{abd}h_c-\Delta_{bcd}h_a
 \right).}
\tag{726.2}
\]

The spectator degree is \(n-4=r-1\).  Thus higher-corank coherence is not a
new irreducible high-degree identity: it is the corank-one wall circuit
lifted through a multiplicative context.

This gives a precise nested-fold law:

\[
\boxed{
\text{global rank-}r\text{ move}
=\text{spectator product of degree }r-1
\times\text{local rank-one fold}.}
\tag{726.3}
\]

## Exact secondary complex

For moment polygons through the octagon, the atlas checks all

\[
1+5+21+84+330=441
\]

flip edges among \(2,5,14,42,132\) triangulations.  A nonsymmetric pentagon
adds five independent controls.  Every one of the 446 adjoint differences
vanishes through the factorization (726.2).

The flip graph is the one-skeleton of the polygon's secondary associahedron:

- vertices carry positive adjoint decompositions;
- edges carry contextual circuit certificates;
- commuting squares cancel their signed tetrahedral proof shells; and
- overlap pentagons retain an oriented source \(4\)-simplex boundary.

The secondary dimension \(n-3\), the wall-relation rank, the adjoint degree,
and the regular degree of the flip graph now agree on every fixture.  These
are four manifestations of one rank, not four identified objects.

## Consequence for fold and factorization

Work 725 supplied a global determinant-line formula.  Work 726 supplies its
local rewrite presentation.  The relation between them is analogous to a
global section and transition data:

\[
\text{Gale top blade}
\longrightarrow
\text{positive triangulation presentations}
\longrightarrow
\text{rank-one transition certificates}.
\]

This also strengthens factorization.  Each triangulation is a positive sum
of weighted degree-\(r\) wall monomials, and a flip changes that
factorization by a certified contextual syzygy.

What is not yet proved is that *all continuous positive coefficient
presentations* form the secondary polytope.  The discrete triangulation
vertices and their higher coherence are exact; Work 728 will test the
continuous statement rather than infer it.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import secondary_adjoint_coherence as m; print(m.self_check())'

Frozen report digest:

    685aa04b2f76768b46176cfb4731f2382c470f689ce329d5057e5664b020ecb8

> **Freeze evidence, not ontology.**
