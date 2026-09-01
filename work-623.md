# Work 623 — Finite-cover metric realization theorem

Status: complete. Date: 2026-09-01.

The campaign now supports one scoped theorem with eighteen parts.

## Finite cyclic realization

For every Theory-42 space \(X_A\) and \(m\ge1\), the connected cyclic cover
has \(m(4d+4)\) cells and integral boundary matrices obtained by

\[
q\longmapsto Q_m=T_m-I_m.
\]

Its homology is

\[
\boxed{
H_0=H_1=\mathbb Z,\quad
H_2=\operatorname{coker}(mNA),\quad
H_3=\ker(mNA),\quad H_4=0.}
\]

The two finite middle groups have equal order, while rational Betti numbers
are \((1,1,0,0,0)\).

## Declared Hodge geometry

With orthonormal lifted cells,

\[
\Delta_k=D_{k+1}D_{k+1}^{\mathsf T}+D_k^{\mathsf T}D_k,
\]

so the nullities are \((1,1,0,0,0)\) and

\[
\operatorname{tr}\Delta_k
=\lVert D_k\rVert_F^2+\lVert D_{k+1}\rVert_F^2.
\]

Over \(\mathbb C\), Fourier transform decomposes this into the blocks
\(q=\zeta-1\), \(\zeta^m=1\). Positive Gram changes preserve nullity but
change nonzero spectra.

Deck reversal is orthogonally isometric. Normalizing it to the displayed
\(-A\) presentation is not: for \(m>1\),

\[
\operatorname{tr}\Delta(A)-\operatorname{tr}\Delta(-A)
=4Nm(0,0,\operatorname{tr}(GA),
\operatorname{tr}(GA)+\operatorname{tr}A,\operatorname{tr}A).
\]

Lift shears and nonorthogonal similarities can also distort unit spectra.
Transporting the Gram through an explicit chain isomorphism restores
isometry. Path reversal \(A\mapsto J_dAJ_d\), however, is an exact
orthogonal symmetry in every rank.

## Observer intersections

For canonical rank-one actions,

\[
\operatorname{tr}\Delta_4
=m(N^4+2+N^2a^2+2Na)
\]

is strict in \(a\). Together with known local signed equivalence this gives
a gauge-fixed witness of the CRT sign cocycle. It is not a coordinate-free
metric descent invariant.

The selected \(\mathbb F_3\) pair proves that finite-cover torsion and every
unit trace can collide across different orientation-free types before the
second Hodge moment separates. The Gamma-nonreflection pair proves the
opposite loss pattern: full Gamma action collides while unit traces separate.

Cauchy–Binet gives the exact factorization bridge

\[
e_j(DD^{\mathsf T})
=\sum_{|I|=|J|=j}\det(D_{I,J})^2,
\]

but explicit examples prove that neither Hodge nor Fitting data reflects the
other. Graph, support-dual, Euclidean/simplex, operation, proof, jet, fold,
and object-per-dimension metrics therefore remain separately typed.

## The lift boundary

For the three-skeleton \(Y_A\),

\[
0\to\Gamma(M_A)\to\pi_3(\widetilde Y_A)
\to H_3(\widetilde Y_A)\to0.
\]

Hence the ordered raw four-cell choices form a
\(\Gamma(M_A)^d\)-torsor. Every observer depending only on cellular
boundaries and a lift-independent Gram is constant on it. The Hopf-cell
control proves that identical chains and Hodge data can hide a different cup
square.

The first honest reopening is consequently the attaching-lift orbit and its
cup/Hopf, Whitehead, next-Postnikov, or \(\pi_4\) shadow. No such shadow is
yet promoted for the \(X_A\) family, and no distinct-lift homotopy
classification is claimed.

Eighteen forbidden extensions record these and the other exact boundaries.

> **Freeze evidence, not ontology.**
