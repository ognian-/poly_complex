# Work 679 — Local Gram geometry and attachment defects

Status: complete. Date: 2026-09-01.

For a Euclidean simplex with base vertex \(0\), squared distances reconstruct
the edge Gram matrix:

\[
G_{ij}=\frac{d_{0i}^2+d_{0j}^2-d_{ij}^2}{2}.
\tag{679.1}
\]

Consequently one local metric object determines:

- edge lengths from the diagonal;
- angle signs and squared cosines
  \(G_{ij}^2/(G_{ii}G_{jj})\);
- squared volume \(\det G/(k!)^2\); and
- every face metric by restriction.

The Cayley–Menger determinant independently reconstructs the same volume on
the bounded integral corpus.  Schur splitting of tangent directions also
gives

\[
\det G=\det G_V\det G_{\mathrm{eff}},
\tag{679.2}
\]

so the residual quadratic fold factors local volume while recording the
angle/length correction discarded by the effective metric.

## Inexact attachment is a form, not a number

For an interface map \(J\), compare the metric pulled from a cell with the
declared interface metric:

\[
\Delta_J=J^{\mathsf T}G_{\mathrm{cell}}J-G_{\mathrm{interface}}.
\tag{679.3}
\]

Exact isometric attachment is \(\Delta_J=0\).  Otherwise the retained defect
is a symmetric form.  Under an interface coordinate change \(U\),

\[
\Delta_J\longmapsto U^{\mathsf T}\Delta_JU.
\tag{679.4}
\]

Rank and inertia therefore survive, while an arbitrary scalar norm does not:
the controls include equal-rank, equal-Frobenius-norm defects with different
inertia.  This is the first exact answer to “what remains when metric
attachment is not exact?” at the cell level.

## Subdivision geometry

The route orthoscheme in dimension \(q\) has

\[
G_q(i,j)=\min(i,j),\qquad \det G_q=1,
\]

and volume \(1/q!\).  The \(q!\) route simplices tile the unit cube with
total volume one, while the corresponding unit-chain refinement has energy
scale \(q!\).  Work 678's transferred metric is therefore the chain-energy
shadow of an exact local volume decomposition.

## Curvature requires incidence

The campaign now permits one carefully scoped curvature statement.  Glue
\(n\) equilateral triangles cyclically around one central vertex.  Every
local Gram matrix is identical, but the central cone defect is

\[
2\pi-n\frac{\pi}{3}=(6-n)\frac{\pi}{3}.
\tag{679.5}
\]

The controls contain positive, flat, and negative defects.  Thus local metric
data alone is not curvature: incidence determines how many angles meet.  No
higher-dimensional or observer-independent curvature is claimed.

The executable construction is
[`apoly/local_metric_geometry.py`](apoly/local_metric_geometry.py), with
evidence in
[`evidence/local-metric-geometry-v1.json`](evidence/local-metric-geometry-v1.json).

> **Freeze evidence, not ontology.**
