# Work 728 — Positive adjoint presentations and the secondary fold

Status: complete. Date: 2026-09-02.

The continuous positive coefficient space is richer than the associahedron,
and the associahedron is its exact linear fold image.  This distinction is
constructed by
[apoly/positive_adjoint_certificate_polytope.py](apoly/positive_adjoint_certificate_polytope.py)
and frozen in
[evidence/positive-adjoint-certificate-polytope-v1.json](evidence/positive-adjoint-certificate-polytope-v1.json).

## The positive presentation polytope

For an \(n\)-gon put \(r=n-3\), and introduce one nonnegative coefficient
\(\alpha_J\) for every \(r\)-subset \(J\) of walls.  Define

\[
\mathcal P_A=
\left\{\alpha\ge0:
\sum_{|J|=r}\alpha_J\prod_{j\in J}h_j=A\right\},
\tag{728.1}
\]

where \(A\) is the canonical adjoint.

On moment polygons through \(n=8\), and on a nonsymmetric hexagon, this is a
bounded rational polytope.  The coefficient map has

\[
\binom n3\ \text{columns},\qquad
\operatorname{rank}=\binom{n-1}{2},
\]

and hence

\[
\boxed{\dim\mathcal P_A=\binom{n-1}{3}.}
\tag{728.2}
\]

Exact vertex enumeration gives \(2,5,14,42,132\) vertices for
\(n=4,\ldots,8\).  Every vertex is precisely one dual-triangulation
presentation from Work 724, and every such presentation is a vertex.  Each
has the minimal support of \(n-2\) triangle terms.

This vertex classification is frozen as evidence through \(n=8\), not yet
promoted to every convex polygon.

## Why this is not itself the secondary polytope

Starting at the pentagon, the dimensions disagree:

\[
\dim\mathcal P_A=\binom{n-1}{3},
\qquad
\dim\Sigma(P)=n-3.
\tag{728.3}
\]

For example, the five pentagon presentations form a \(4\)-simplex in
coefficient space, not a pentagon.  Its ten coefficient-polytope edges
include five pairs that are not flips.

Choose an interior point \(q\) and normalize every dual ray by

\[
\widehat w_i=\frac{w_i}{h_i(q)},
\qquad
\widehat w_i\cdot(1,q)=1.
\]

The GKZ map is the linear incidence sum

\[
\boxed{
(\pi_{\mathrm{sec}}\alpha)_i
=\sum_{I\ni i}
\frac{\alpha_{I^c}}{\prod_{j\in I}h_j(q)}.}
\tag{728.4}
\]

The convex hull of the images has dimension \(n-3\), the standard
associahedral \(f\)-vectors, and an edge exactly when the two
triangulations differ by a flip.  This holds through the octagon and for
the nonsymmetric control.

Thus:

\[
\boxed{
\mathcal P_A
\xrightarrow{\ \pi_{\mathrm{sec}}\ }
\Sigma(P)\cong K_{n-1}}
\tag{728.5}
\]

is a genuine fold from positive algebraic presentations to
proof-relevant secondary geometry.

## The residual is real

The map is injective on triangulation vertices but not on their convex
hull.  For the pentagon the executable evidence gives two distinct positive
coefficient points, both solving (728.1), with exactly the same GKZ image.
The generic dimension loss is already two there and grows to thirty in the
octagon fixture.

The secondary polytope therefore remembers which extreme presentations are
connected by local flips, while the residual fiber remembers continuous
mixtures and nonlocal coefficient directions that the flip geometry
forgets.

## Three different certificate geometries

The comparison now has three exact regimes:

- in \(\mathcal A_{5,2,2}\), four inactive-wall certificate fibers are
  segments and two are points;
- in \(\mathcal A_{6,3,2}\), all sixteen inactive-wall certificates are
  unique points because the physical walls form an affine basis; and
- for polygon adjoints, \(\mathcal P_A\) is high dimensional and its
  secondary image organizes the extremal triangulation presentations.

“Positive certificate fiber” is therefore a reusable construction, not one
fixed polytope type.  Its dimension is governed by the selected presentation
map and target, not by amplituhedron or associahedron vocabulary alone.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import positive_adjoint_certificate_polytope as m; print(m.self_check())'

Frozen report digest:

    2e79c11a3dd0e4d03099c36bbcdc3abe06e763242381dccf3ebdd41e2fe33074

> **Freeze evidence, not ontology.**
