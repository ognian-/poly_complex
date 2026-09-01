# Work 682 — Orbital compression and metric-derived objects

Status: complete. Date: 2026-09-01.

The full labelled metric kernel of Work 673 has acquired a genuine
non-tautological compression in the presence of declared symmetry.

Let a finite group \(H\) act isometrically on a finite metric space
\((X,d)\).  Invariance is exactly

\[
d(hx,hy)=d(x,y).
\]

Hence \(d\) factors uniquely through the diagonal orbit set:

\[
\boxed{
d(x,y)=\kappa([x,y]),\qquad
\kappa:H\backslash(X\times X)\longrightarrow\mathbb R_{\geq0}.}
\tag{682.1}
\]

The action and orbital table reconstruct every labelled distance.  Conversely
an orbital table defines an invariant metric precisely when its reconstructed
kernel satisfies the metric axioms.  Thus (682.1) is the metric specialization
of Theory 46's orbital Hom theorem, with positivity, symmetry, separation,
and triangle inequalities cutting out the metric cone inside the orbital
module.

The action is essential data.  Equality of fibre sizes, a guessed cyclic
ordering, or an unlabelled distance multiset does not create an isometric
action.

## Exact finite metric compression

The candidate-free panel takes all complete undirected Cayley weight kernels
on \(C_n\), for \(3\le n\le10\), with weights in \(\{1,2,3\}\), applies
shortest-path closure, and retains the dihedral action.  Its 480 literal
weight assignments realize 275 distinct invariant metrics.

Their full matrices contain 21,011 entries.  The labelled dihedral orbital
tables contain 1,416 coordinates and reconstruct every matrix exactly.  By
contrast:

- diameter has 24 observer fibres, 14 of which contain distinct metrics;
- the unlabelled pair-distance profile has 110 fibres, 59 of which split;
  and
- the orbital table has 275 fibres and zero collisions.

On \(C_5\), the two orbital tables

\[
(0,1,2),\qquad(0,2,1)
\]

produce distinct labelled metrics with the same multiset of ten pair
distances.  The orbital labels retain which relation carries which distance.

The hostile control puts the ordinary line metric on four cyclically labelled
points.  Pairs \((0,1)\) and \((0,3)\) belong to the same declared cyclic
distance class but have distances one and three.  Orbital compression is
therefore rejected: the rotation is not an isometry.

## A metric permutation complex

Let \(C_\bullet\) be a finite \(H\)-equivariant chain complex and give every
degree an invariant positive Gram form \(G_n\).  For

\[
d_n:C_n\longrightarrow C_{n-1},
\]

define its metric adjoint

\[
d_n^\dagger=G_n^{-1}d_n^{\mathsf T}G_{n-1}.
\tag{682.2}
\]

Equivariance of \(d_n\) and invariance of the two metrics imply equivariance
of \(d_n^\dagger\).  The degreewise Hodge operators are

\[
\boxed{
\Delta_n=d_{n+1}d_{n+1}^\dagger+d_n^\dagger d_n.}
\tag{682.3}
\]

Equivalently, on the total graded object,

\[
\mathcal D=d+d^\dagger,qquad \mathcal D^2=\Delta.
\tag{682.4}
\]

Every metric, incidence map, adjoint, and Hodge block is therefore an orbital
kernel in the appropriate same- or cross-degree orbital module.  Harmonic
residuals are the graded kernels

\[
\mathcal H_n=\ker\Delta_n.
\tag{682.5}
\]

This puts Work 677's harmonic object into a literal cellular degree.

The exact laboratory consists of 324 rotational polygon complexes:

\[
C_2\xrightarrow{k(1,\ldots,1)^{\mathsf T}}
C_1\xrightarrow{\partial}C_0,
\]

for polygon orders three through eight, metrics

\[
G_0=I+aL,\qquad G_1=I+bL,\qquad G_2=(c),
\]

and all \(a,b\in\{0,1,2\}\), \(c\in\{1,2\}\), and
\(k\in\{0,1,2\}\).  Every chain square, positivity check, equivariance
square, adjoint involution, Hodge self-adjointness identity, and Dirac-square
identity is exact.  Orbital coordinates reconstruct all 3,240 tested source
and derived matrices.  They reduce 68,688 literal matrix entries to 11,988
relation coordinates.

## Incidence creates the derived metric information

Two triangle controls have identical \(G_0,G_1,G_2\) and identical lower
boundary \(d_1\), but differ by \(d_2=0\) versus the actual face boundary.
Their harmonic dimensions are

\[
(1,1,1)\qquad\text{and}\qquad(1,0,0).
\tag{682.6}
\]

Attaching the face kills both the edge cycle and the free two-cell harmonic
class.  Degreewise metrics do not see this; adjacent-dimensional incidence
does.

A second control compares coefficients \(k=1\) and \(k=2\).  They have the
same attachment support and the same harmonic dimensions, but their
degree-two Hodge operators are \((3)\) and \((12)\).  Support and homology
therefore do not reconstruct metric strength; incidence coefficients remain
part of the typed object.

The resulting object-per-dimension rule is structural rather than
ontological:

\[
\begin{array}{c|c}
\text{degree }n & (C_n,H\text{-action},G_n,\mathcal H_n)\\
\text{adjacent degrees} & d_n\text{ and }d_n^\dagger\\
\text{same degree, derived} & \Delta_n\\
\text{all degrees} & \mathcal D^2=\Delta.
\end{array}
\]

Dimension locates the data and its variance; it does not decree one universal
semantic operation for every complex.  Work 681's group-valued face holonomy
also remains outside this linear package until a representation on the metric
fibres is explicitly supplied.

The executable construction is
[`apoly/orbital_derived_metrics.py`](apoly/orbital_derived_metrics.py), with
evidence in
[`evidence/orbital-derived-metrics-v1.json`](evidence/orbital-derived-metrics-v1.json).

> **Freeze evidence, not ontology.**
