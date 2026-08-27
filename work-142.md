# Work 142 — typed carrier-metric controls

Status: complete. Eighth work of the witnessed operation-fold geometry
campaign.

Date: 2026-08-26

Artifacts:

- `apoly/carrier_metric_controls.py` — exact finite metric records for the
  Work-55 polygon, the selected Work-134 carrier, and a regular-tetrahedron
  baseline;
- `apoly/carrier_metric_controls_review.py` — independent reconstruction and
  layer-confusion attacks;
- `env-lean/EnvLean/CarrierMetricControls.lean` — generic separation and
  exact Gram/deficit lemmas;
- `experiments/exp157_carrier_metric_controls.py` — frozen release gate; and
- this log.

## 1. Metric data is typed by its construction

This work does not assign one metric to “the complex.”  It separates:

1. the Euclidean metric of an underlying realized region;
2. the marked triangulation and its primal edges and faces;
3. the combinatorial dual graph;
4. an intrinsic path through face barycenters;
5. the ambient chord between the same barycenters;
6. the flip graph of triangulations;
7. the GKZ-vector embedding of that flip graph;
8. operation-state distance; and
9. decorations carried by an otherwise unchanged carrier.

The central control is therefore a distinction theorem rather than a
unification claim:

\[
\text{common region}
\ne \text{marked triangulation}
\ne \text{dual graph}
\ne \text{operation graph}
\ne \text{chosen Euclidean realization}.
\tag{142.1}
\]

Maps between these layers are retained only where they are literal.  A
noninjective projection receives no inverse distortion.  A common-region
identity can be an isometry while failing to be a marked cellular map, and an
unchanged carrier can fail to preserve its decoration.

## 2. Exact Work-55 polygon geometry

The frozen rational hexagon has area (9), doubled area (18), and perimeter

\[
4+2\sqrt2+2\sqrt5.
\tag{142.2}
\]

Its cyclic boundary squared edge lengths are

\[
(4,2,5,4,5,2),
\tag{142.3}
\]

and the nine possible internal diagonals have squared lengths

\[
\begin{array}{c|ccccccccc}
ij&02&03&04&13&14&15&24&25&35\\
\hline
\lVert v_i-v_j\rVert^2&10&13&9&9&13&10&13&16&13.
\end{array}
\tag{142.4}
\]

All 14 triangulations are replayed.  Their sorted doubled-triangle-area
profiles have census

\[
\begin{array}{c|c}
(2,4,4,8)&4\\
(2,3,4,9)&2\\
(2,4,5,7)&2\\
(2,3,6,7)&2\\
(3,4,5,6)&2\\
(3,3,6,6)&2.
\end{array}
\tag{142.5}
\]

The realized boundary turning angles are

\[
\frac\pi4,\frac\pi4,
\operatorname{atan2}(3,1),
\operatorname{atan2}(2,1),
\operatorname{atan2}(2,1),
\operatorname{atan2}(3,1),
\tag{142.6}
\]

in vertex order, and sum to (2\pi).  This carrier-turn record is independent
of the chosen diagonal set.

A separate equilateral-triangle convention uses only incidence counts.  Its
ordered profiles occur as

\[
\begin{array}{c|c}
(1,1,2,2,2,4)&6\\
(1,1,2,2,3,3)&6\\
(1,1,1,3,3,3)&2.
\end{array}
\tag{142.7}
\]

Every flip changes the ordered equilateral deficit vector, although every
vector still has total deficit (2\pi).  These are combinatorial
piecewise-regular metrics, not measurements of the fixed rational polygon.

## 3. Dual-face and flip metrics do not collapse

Twelve triangulations have path-shaped dual trees and two have star-shaped
dual trees.  A path dual has pair-distance census

\[
d_1^3,d_2^2,d_3^1,
\]

whereas a star has (d_1^3,d_2^3).  In the realized polygon, adjacent face
barycenters instead have squared-length aggregate

\[
1^{10},\quad(10/9)^{10},\quad(13/9)^{18},\quad(16/9)^4,
\tag{142.8}
\]

so their length distortion relative to unit dual edges ranges from (1) to
(4/3).

Successively richer fingerprints produce:

- two unweighted dual-tree classes;
- six weighted-dual classes;
- seven weighted-dual-plus-area classes; and
- 14 singletons after the selected face-monomial decoration is retained.

Thus an abstract dual tree is far from a complete presentation invariant.

The 14-vertex flip graph has 21 edges and unordered-pair distance census

\[
d_1^{21},d_2^{36},d_3^{30},d_4^4.
\tag{142.9}
\]

Fifteen edges join path duals and six join a path to a star.  Its GKZ edge
squared lengths have census

\[
40^2,86^4,98^4,144^1,146^2,154^2,160^2,170^2,182^2.
\tag{142.10}
\]

This embedding is presentation- and scale-dependent; it is not declared the
intrinsic flip metric.

All diagonal flips leave the underlying polygonal region fixed, hence the
common-region identity is an isometry.  That identity is not cellular between
the two marked triangulations because one diagonal is deleted and another is
inserted.

Two different collisions further refute a tempting ontology collapse:

- the only signature-preserving flips are ((7,12)) and ((8,13)), and both
  change the weighted dual; while
- the only weighted-dual-isometric flip is ((10,12)), and it changes the
  signature.

The five equal-signature pairs have flip distance and GKZ chord square

\[
(0,9):(3,568),\ (2,10):(2,364),\ (5,11):(2,442),\
(7,12):(1,86),\ (8,13):(1,86).
\tag{142.11}
\]

Restricting the presentation graph to signature-preserving flips leaves 12
components.  Equal signatures therefore neither determine flip distance nor
supply an operation path.

The realized reflection

\[
(0\ 1)(2\ 5)(3\ 4)
\]

exchanges triangulations 10 and 12.  It is an honest unmarked carrier
isometry, while a generic vertex decoration breaks the decorated isometry.

## 4. Work-134 relabelling: zero carrier distance, one operation step

The selected independent-review fixture is the dense (n=5,w=0)
`A/link-000` instance.  Its center is vertex 9, its incident sphere faces are
((0,14,18)), its link cycle is ((0,2,3)), and its collar edges are

\[
(0,2),(2,3),(3,0).
\]

The boundary sphere has (f=(8,18,12)).  Its face-dual graph has 12 vertices,
18 edges, and pair-distance census

\[
d_1^{18},d_2^{27},d_3^{19},d_4^2.
\tag{142.12}
\]

From one incident face the shell sizes are (1,3,4,2).

Under the declared unit-triangle surface convention, vertex degrees are

\[
6^1,5^3,4^3,3^1,
\]

and deficits are respectively

\[
0^1,(\pi/3)^3,(2\pi/3)^3,\pi^1,
\tag{142.13}
\]

with total (4\pi).

The canonical cone has full (f)-vector ((21,74,90,36)) and boundary
((20,54,36)).  Under the separately declared regular-tetrahedron convention,
the 54 boundary hinges have deficit (\pi-2\theta), where

\[
\theta=\arccos(1/3),
\]

and interior edge incidences have census

\[
3^{12},6^1,8^3,10^3,12^1.
\tag{142.14}
\]

The promoted zero-to-one relabelling changes one decoration and takes one v4
operation step.  It leaves the literal canonical carrier unchanged.  Hence

\[
d_{\mathrm{carrier}}=0,
\qquad
d_{\mathrm{operation}}=1.
\tag{142.15}
\]

This is a carrier isometry, not a decorated identity.  The collapsed carrier
projection has no inverse metric section.

If every simplex of the subdivided sphere is freshly assigned unit length,
the metric changes: the 12 face centers have deficit (\pi), while the old
vertices have deficits

\[
-2\pi,quad(-4\pi/3)^3,quad(-2\pi/3)^3,quad0.
\tag{142.16}
\]

This is a new piecewise-regular convention, not an isometric realization of
the inherited carrier.

## 5. Coordinate-free regular-tetrahedron baseline

The unit regular tetrahedron is fixed without choosing external coordinates
by the centered Gram kernel

\[
G_{ii}=3/8,
\qquad
G_{ij}=-1/8\quad(i\ne j).
\tag{142.17}
\]

It has (f=(4,6,4,1)), every edge has squared length (1), every face has
squared area (3/16), and the volume has square (1/72).  Face angles are
(\pi/3), the internal dihedral angle is (\arccos(1/3)), and every surface
vertex has deficit (\pi).

Even here three natural dual distances differ.  Adjacent boundary faces have:

\[
\begin{array}{c|c}
\text{unit dual-graph edge}&1\\
\text{intrinsic two-half-barycenter path}&\sqrt3/3\\
\text{ambient face-centroid chord}&1/3.
\end{array}
\tag{142.18}
\]

Their squared geometric lengths are (1/3) and (1/9), respectively.  The
ambient chord cuts through the tetrahedron and is not the intrinsic boundary
path.

## 6. Formal surface

The Lean companion proves, without proof escapes:

- literal carrier equality induces an identity isometry for a
  decoration-independent metric;
- a changed decoration obstructs the decorated identity;
- a projection identifying distinct states has no left or two-sided inverse;
- two pullbacks from one common region are isometric;
- diagonal exchange obstructs marked cellularity of the identity;
- adjacent triangle barycenter differences are one third of the opposite
  vertex difference, hence squared distances scale by (1/9);
- the regular-tetrahedron Gram kernel gives unit edges, face-area square
  (3/16), and volume square (1/72);
- adding one incident regular cell subtracts one cell angle from the deficit;
  and
- intrinsic dual-path and ambient-chord squares remain separately typed and
  unequal in the baseline.

The finite Work-55 and Work-134 enumerations remain executable evidence, not
universal Lean theorems.

## 7. Frozen claims and nonclaims

Promoted only in the named scopes:

1. the exact Work-55 primal, dual, flip, GKZ, signature, and decoration
   inventories;
2. the exact selected Work-134 carrier, dual, incidence-deficit, and
   relabelling comparisons;
3. the coordinate-free unit regular-tetrahedron baseline; and
4. the generic separation lemmas listed above.

Not promoted:

- a canonical metric on an unmarked combinatorial complex;
- equality of common-region, marked-cell, dual, flip, GKZ, operation, or
  decoration metrics;
- an inverse distortion for a collapsed projection;
- Euclidean realization of every unit-simplex convention;
- a curvature-preservation theorem for relabelling or subdivision;
- CAT(0), Regge-field-equation, metric-completeness, or global rigidity
  claims; or
- a correlation between carrier curvature and semantic complexity.

## 8. Reproducibility

Run:

```bash
PYTHONDONTWRITEBYTECODE=1 python experiments/exp157_carrier_metric_controls.py
```

The frozen production, clean-room reviewer, and Lean source hashes are
respectively

```text
e949f5a7408b15251f2312ae719e4c1ae041f122ebe8accd058b37faa9cdb8d8
a51abe86eca4c7e5c93d011f872dbcb3ad75088e906a7ad87ca0d5872d9e3e36
6a1e131ad3eead35daff5da6ca807eb1bbc5a5a6ab12aca0b7fd9c636ce24e61
```

The production report digest is
`acf02a9a555fbc546301b6adb2336494569fad9896598c81261c82547f554b11`.
The clean reconstruction, public comparison, and combined-review digests are

```text
e4a563cb15f5b2023b29f4704c5f595edf65e934b6bba4a1b215cf3828c95590
84306db7f9fd546e2f3d2f7e5a4c83877f85f65ef5dd79b9481f70cc33bf4229
2814d475fa12d8a7f8a37076c44420edbe264fdb0220b6bdb3ad64090a2a54bd
```

The final release gate reports **71 passed, 0 failed; 27 attacks rejected**.
