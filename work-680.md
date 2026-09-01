# Work 680 — Factorization metric fibres

Status: complete. Date: 2026-09-01.

An integral factorization has now been placed inside the effective–residual
fold language without pretending that a Gram matrix classifies it.  Let

\[
D\in \mathbb Z^{2\times 3},\qquad G=DD^{\mathsf T},
\]

and let \(\Gamma=B_3\) be the signed permutation group of the three ambient
coordinates, acting on the right.  The Gram fold retains the real row metric
but forgets two different arithmetic layers:

\[
\boxed{
D\longmapsto
\bigl(G,\ [L_D]_{\Gamma},\ \text{marked row-frame object}\bigr),
\qquad L_D=\operatorname{row}_{\mathbb Z}(D).}
\tag{680.1}
\]

The first residual is the ambient orbit of the unmarked integral row lattice.
The second records how the chosen two rows mark that lattice.

## The intrinsic frame fibre

Fix \(G\) and an unmarked lattice orbit, and choose one factor \(D\).  Define

\[
A_G=\{U\in GL_2(\mathbb Z):UGU^{\mathsf T}=G\}
\]

and

\[
H_D=\{U\in A_G:[UD]_{\Gamma}=[D]_{\Gamma}\}.
\tag{680.2}
\]

Then the marked factor orbits above the same unmarked realization form the
homogeneous space

\[
\boxed{A_G/H_D.}
\tag{680.3}
\]

Indeed, if \(E\) has the same Gram and its row lattice agrees with that of
\(D\) after some \(P\in\Gamma\), then the two ordered row bases satisfy

\[
E=UDP
\]

for a unique \(U\in GL_2(\mathbb Z)\), and Gram equality forces
\(U\in A_G\).  Conversely every such left action preserves \(G\) and the
unmarked lattice orbit.  Orbit–stabilizer gives (680.3).

This identifies the right residual object.  It is generally a torsor-like
fibre, not another scalar invariant.  The pair \((G,[L_D]_{\Gamma})\) is
already conservative exactly when the ambiently induced stabilizer fills the
metric automorphism group:

\[
H_D=A_G.
\tag{680.4}
\]

In particular, when \(A_G=\{\pm I\}\), both automorphisms are induced by
ambient signed permutations and the frame fibre is a point.  This extends
Work 649's rigid result when the full lattice orbit is retained.  In its
primitive sector the signed primitive normal already determines that lattice,
so Work 649 is recovered as a smaller presentation.  No such normal-only
claim is made for nonprimitive lattices.

## What the frozen panel reveals

The Work 649 panel contains 15,024 full-rank matrices and 406 marked ambient
orbits.  Its observations are:

- Gram alone has 372 fibres, 34 of which split into two marked integral
  orbits;
- Gram plus Smith data, signed minor data, both summaries together, or the
  full unmarked lattice orbit all give 386 bounded fibres, with 20 still
  split;
- the equality of those four bounded partitions is recorded only as a panel
  coincidence, not promoted to a theorem;
- the homogeneous-space calculation gives 36 nontrivial full frame fibres;
  20 are visible inside the coordinate window and 16 have their other
  marking outside it; and
- every sampled fibre has index one or two, with all 386 orbit–stabilizer and
  transitivity checks exact.

The hidden control makes the truncation effect explicit:

\[
D=\begin{pmatrix}-1&-1&-1\\-1&2&2\end{pmatrix},\qquad
E=\begin{pmatrix}-1&-1&-1\\0&0&3\end{pmatrix},
\]

have the same Gram \((3,-3,9)\) and the same unmarked row-lattice orbit, and

\[
E\sim
\begin{pmatrix}-1&0\\2&1\end{pmatrix}D
\quad\text{up to an ambient signed permutation}.
\]

The second factor cannot occur in the \([-2,2]\) panel.  Thus bounded absence
would have hidden a genuine residual component; it cannot support an
impossibility claim.

## Relation to the quadratic fold

Work 675's positive quadratic package has an exact matrix coordinate
\((G_{\mathrm{eff}},G_{VV},A)\) after choosing a splitting.  The present
factorization fold has a different but compatible lesson: once integral
realizations and symmetries matter, the residual may naturally be a
groupoid/homogeneous fibre rather than a matrix.  The full marked factor is a
conservative baseline, not a compression theorem; equation (680.3) describes
where smaller conservative sectors can occur.

The executable construction is
[`apoly/factorization_metric_fibres.py`](apoly/factorization_metric_fibres.py),
with evidence in
[`evidence/factorization-metric-fibres-v1.json`](evidence/factorization-metric-fibres-v1.json).

> **Freeze evidence, not ontology.**
