# Work 618 — Metric tournament and residual symmetry

Status: complete. Date: 2026-09-01.

The frozen census produced two discoveries.

First, the standard presentation has a real geometric symmetry. Let \(J_d\)
reverse the path-difference basis. Then every finite cyclic cover of
\(C(A)\) is orthogonally chain-isomorphic to that of \(C(J_dAJ_d)\) through

\[
\boxed{
(I,\operatorname{diag}(-I,I),-J_{d+1},
  \operatorname{diag}(J_d,J_d),J_d)\otimes I_m.}
\]

Seventy-five arbitrary-rank prime/composite/even controls verify all chain
and Hodge squares. In the bounded rank-two census, every collision of the
full four-moment signature is exactly one such path-reversal orbit: six
persistent pairs over \(\mathbb F_2\) and thirty-six over \(\mathbb F_3\).
This explains the data but is not promoted as a global completeness theorem.

Second, the property-only tournament sought a harder collision: two actions
that are not signed-similar, but have equal finite \(H_2/H_3\) torsion order
and equal Hodge trace vector for every frozen cover degree \(2\le m\le8\),
while some higher moment separates. Four pairs qualify. The lexicographically
first is

\[
A=\begin{pmatrix}0&1\\1&2\end{pmatrix},\qquad
B=\begin{pmatrix}1&0\\2&1\end{pmatrix}
\quad\text{over }\mathbb F_3.
\]

They have the same four contractions controlling all unit traces,

\[
(\lVert A\rVert_F^2,\operatorname{tr}A,
  \operatorname{tr}(GA),\operatorname{tr}(A^{\mathsf T}GA))
=(6,2,2,8),
\]

and the same tuple for \(B\), where
\(G=\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)\).
But

\[
\det A=2,\qquad\det B=1\pmod3,
\]

so they are not similar; their traces also exclude similarity after global
negation. On the twofold cover, degree two is the first separator:

\[
\operatorname{tr}(\Delta_2^2)(A)=199378,qquad
\operatorname{tr}(\Delta_2^2)(B)=195922.
\]

Thus torsion and all first spectral moments can collide across genuinely
different orientation-free \(2\)-types, while the second moment recovers a
missing interaction. This is a nontrivial observer hierarchy, not merely a
large-number fingerprint.

> **Freeze evidence, not ontology.**
