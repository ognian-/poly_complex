# Derived behavior flag theorem

Status: proved over fields. Date: 2026-09-05.

Let (U,X) be finite-dimensional vector spaces over a field and let

\[
L=\begin{pmatrix}D&B^*\\B&A\end{pmatrix}
\]

be symmetric. Put

\[
S=\ker([B\ A]:U\oplus X\longrightarrow X^*)
\]

and define witness evaluation

\[
p:S\longrightarrow U\oplus U^*,\qquad
p(u,x)=(u,Du+B^*x).
\]

Its image is the boundary relation (mathcal R). Let

\[
H=\ker A\cap\ker B^*,
\qquad M=B^*\ker A.
\]

## Theorem

The native derived behavior is the polarized flag

\[
E_L=[U\oplus X\xrightarrow{[B\ A]}X^*],
\qquad
S\xrightarrow{p}\mathcal R\xrightarrow{q}U,
\tag{1}
\]

where (q) is potential projection. It has exact sequences

\[
0\longrightarrow H\longrightarrow S\xrightarrow{p}
\mathcal R\longrightarrow0,
\tag{2}
\]

and

\[
0\longrightarrow M\longrightarrow\mathcal R
\xrightarrow{q}U\longrightarrow M^*\longrightarrow0.
\tag{3}
\]

Moreover

\[
H^0(E_L)=S,
\qquad H^1(E_L)\cong H^*.
\tag{4}
\]

Thus (H) is an equation/witness defect while (M) is a polarized boundary
defect. They are not two unnamed dimensions in a common homological degree.
The incidence of the two exact sequences is part of the carrier.

The determinant functor gives

\[
\det S\cong\det H\otimes\det\mathcal R,
\qquad
\det\mathcal R\otimes\det M^*
\cong\det M\otimes\det U.
\tag{5}
\]

Consequently

\[
\det S\otimes\det M^*
\cong\det H\otimes\det M\otimes\det U.
\tag{6}
\]

These are line isomorphisms; choosing ordered bases turns them into scalars
and introduces the corresponding determinant and Koszul signs.

## Proof

The transpose kernel of ([B\ A]) consists of those (h\in X) satisfying
(Ah=0) and (B^*h=0), hence is (H). Perfect field duality identifies the
cokernel of the Euler map with (H^*), proving (4).

If (p(u,x)=0), then (u=0), (Ax=0), and (B^*x=0). Thus
(\ker p=H); its image is (mathcal R) by definition, proving (2).

The kernel of (q) consists of relation elements with zero potential. Their
currents are exactly (B^*\ker A=M). Theory 76 gives

\[
\operatorname{im}q=\operatorname{Dom}\mathcal R=M^\perp.
\]

The pairing map (U/M^\perp\to M^*) is an isomorphism, proving (3).
Applying the determinant functor to (2) and to the four-term exact complex
(3) proves (5)--(6).

## Minimality boundary

The regular and visible signed fixtures have identical abstract Euler
homology dimensions but distinct (M). The visible and mixed fixtures have
identical boundary-projection homology dimensions but distinct (H).
Therefore neither of the two obvious unfiltered complexes is a sufficient
receiver. This does **not** prove that no artificially enlarged single chain
complex could encode the flag; it proves that its polarization and incidence
cannot be discarded. “One chain complex cannot see both” in Work 1318 is
shorthand for this scoped candidate comparison.

Over a general ring, annihilator duality and determinant lines require finite
projective or perfect complexes. Torsion and nonsaturated images are retained
for the nonfield gate rather than erased here.

> **Freeze evidence, not ontology.**
