# Explicit real Clifford cycles for the (n=14) choice row

Status: proved ABS receiver. Date: 2026-09-10.

Use real Clifford algebras (Cl_n=Cl_{0,n}), with generators squaring to
(-1).  For the first three terms,

\[
 Cl_0=\mathbb R,\qquad Cl_1=\mathbb C,\qquad Cl_2=\mathbb H.
\]

Let (M_n) be the Grothendieck group of finite (Cl_n)-modules.  Restriction
has multiplicity two in both low degrees:

\[
 M_1\longrightarrow M_0:\ 1\mapsto2,
 \qquad
 M_2\longrightarrow M_1:\ 1\mapsto2.                    \tag{RC.1}
\]

The ABS quotients therefore give

\[
 M_0/\operatorname{res}M_1\cong\mathbb Z/2\{\eta\},
 \qquad
 M_1/\operatorname{res}M_2\cong\mathbb Z/2\{\eta^2\}.   \tag{RC.2}
\]

These are explicit modules: the (eta) representative is one real line as
a (Cl_0)-module; the (eta^2) representative is the real plane with

\[
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad J^2=-1. \tag{RC.3}
\]

The corresponding compactly supported symbols are

\[
 c_1(x)=(x),\qquad
 c_2(x,y)=\begin{pmatrix}x&y\\y&-x\end{pmatrix},         \tag{RC.4}
\]

with determinants (x) and (-x^2-y^2).  They are invertible off the
origin and give real Fredholm representatives after the standard ABS bounded
transform.  Their exterior product is the (Cl_1) module in (RC.3), so the
second class is genuinely (eta^2), not a second unrelated copy of
(eta).

For one `n=14` choice fibre the ordered real receiver is

\[
 (\eta^2_{S^6},\eta_{S^7_a},\eta_{S^7_b})
 \in KO_2\oplus KO_1\oplus KO_1\cong(\mathbb Z/2)^3.      \tag{RC.5}
\]

Fourteen occurrence labels give its induced regular packet.  Rotation moves
the labels and leaves the three Clifford types fixed, so coinvariants retain
one copy of each type and positive cyclic group homology vanishes.  Complex
ification kills all three: (KU_1=0), and any map from the torsion group
(KO_2\cong\mathbb Z/2) to (KU_2\cong\mathbb Z) is zero.

> **Freeze evidence, not ontology.**
