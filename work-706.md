# Work 706 — Exact cyclic amplituhedron source–image atlas

Status: complete. Date: 2026-09-02.

This Work constructs the campaign's amplituhedron fixtures independently of
any reflective query.  The executable atlas is
[apoly/cyclic_amplituhedron_atlas.py](apoly/cyclic_amplituhedron_atlas.py),
with archive
[evidence/cyclic-amplituhedron-atlas-v1.json](evidence/cyclic-amplituhedron-atlas-v1.json).

## The \(k=1\) source and image

For integers \(t_i=i\), let

\[
Z_i=(1,t_i,t_i^2,\ldots,t_i^m).
\]

Every ordered maximal minor of the resulting \(n\times(m+1)\) matrix is a
positive Vandermonde determinant.  The map from the positive projective
simplex sends barycentric source coordinates to the convex hull of the
moment-curve points, the \(k=1\) amplituhedron.

Seven exact rows were frozen:

| \(m\) | \(n\) | source dimension | image \(f\)-vector | fiber dimension |
|---:|---:|---:|---|---:|
| 1 | 3 | 2 | \((1,2,1)\) | 1 |
| 2 | 4 | 3 | \((1,4,4,1)\) | 1 |
| 2 | 5 | 4 | \((1,5,5,1)\) | 2 |
| 2 | 6 | 5 | \((1,6,6,1)\) | 3 |
| 2 | 7 | 6 | \((1,7,7,1)\) | 4 |
| 3 | 5 | 4 | \((1,5,9,6,1)\) | 1 |
| 4 | 6 | 5 | \((1,6,15,18,9,1)\) | 1 |

The four minimal cases \(n=m+2\) have one-dimensional source fibers.
Their primitive circuit vectors are

\[
\begin{array}{c|c}
m&\ker Z^{\mathsf T}\\\hline
1&(1,-2,1)\\
2&(1,-3,3,-1)\\
3&(1,-4,6,-4,1)\\
4&(1,-5,10,-10,5,-1).
\end{array}
\]

The alternating binomial pattern is recorded as literal evidence only; its
general explanation is reserved for the circuit/Hodge stage.

The \(m=1,n=3\) row already gives an instructive fold: the middle source
vertex maps inside the interval, so the three source vertices have only two
extreme image vertices.  Even in the simplest amplituhedron, source
incidence and image-boundary incidence are not interchangeable.

## A genuine positive-Grassmannian fiber

The bounded \(\mathcal A_{5,2,2}\) fixture uses

\[
Z_{i\bullet}=(1,i,i^2,i^3),
\qquad i=0,\ldots,4,
\]

whose five ordered \(4\times4\) minors are positive, and

\[
C=
\begin{pmatrix}
1&1&1&1&1\\
0&1&2&3&4
\end{pmatrix},
\]

whose ten ordered Plücker coordinates are positive.  The target

\[
Y=CZ
=
\begin{pmatrix}
5&10&30&100\\
10&30&100&354
\end{pmatrix}
\]

has rank two and positive Plücker coordinates in the declared chart.

The full source Grassmannian has dimension six, the target has dimension
four, and the generic lift fiber has dimension two.  The ambient map has the
exact circuit

\[
(1,-4,6,-4,1)Z=0.
\]

Thus this is not a polygon relabelled as a Grassmannian example: it is a
genuine two-dimensional family of positive \(2\)-plane lifts of one target
\(2\)-plane.  Work 709 will compute its positivity region exactly.

## Boundaries retained

- The atlas does not classify \(m=2\) amplituhedra.
- Target positivity is asserted only in the displayed chart.
- A source fiber is not yet assigned a canonical form.
- The alternating circuit has not yet been promoted to a general theorem.
- No candidate search has been run.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import cyclic_amplituhedron_atlas as m; print(m.self_check())'

Frozen report digest:

    a2ace85fee7b56b5d7092aad666479e5e89de25990b78bc9b2c1059069c0fbc2

> **Freeze evidence, not ontology.**
