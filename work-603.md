# Work 603 — The CRT fold-synchronization theorem

Status: complete. Date: 2026-09-01.

Write

\[
N=\prod_{i=1}^r Q_i
\]

as a product of pairwise-coprime maximal prime powers. For matrices
\(A,B\in M_d(\mathbb Z/N)\), define the local sign set

\[
S_i(A,B)=
\{\varepsilon\in\{+1,-1\}:B_i\sim\varepsilon A_i
\text{ over }\mathbb Z/Q_i\}.
\]

Then the orientation-free classification has the exact local-to-global
form

\[
\boxed{
M_A\simeq_{\mathrm{or}}M_B
\quad\Longleftrightarrow\quad
\bigcap_i S_i(A,B)\ne\varnothing.}
\tag{CRT-1}
\]

The forward implication reduces one global sign and conjugator on every CRT
component. Conversely, a common sign and local conjugators assemble
entrywise by CRT to one \(U\in GL_d(\mathbb Z/N)\).

This isolates the discovered obstruction. Every \(S_i\) can be nonempty
while their intersection is empty. In the rigid case
\(S_i=\{\varepsilon_i\}\), the sign vector modulo the constant global sign
is

\[
[\varepsilon]\in
\widetilde H^0(\{Q_1,\ldots,Q_r\};\mathbb Z/2).
\tag{CRT-2}
\]

The class vanishes exactly when the locally chosen folds synchronize. It is
an intrinsic descent defect of the global deck orientation, not another
scalar invariant of the coefficient module.

For rank-one unit actions, a component \(Q_i>2\) forces its sign; a
\(Q_i=2\) component is flexible because \(+1=-1\). If there are \(s\)
active components, the local sign patterns modulo global reversal contain

\[
2^{s-1}-1
\tag{CRT-3}
\]

nonzero defect classes. This gives arbitrarily large families.

At \(N=12=4\cdot3\), the two Work 602 winners represent the same unique
nonzero class in (CRT-2):

\[
(+,-)\sim(-,+)\pmod{\text{global sign}}.
\]

The theorem is valid in every rank. Thirty-five scalar-matrix controls
through rank five and 199 modulus controls pass, including the exact
\(2^{s-1}-1\) count.

If the sign intersection is empty, no finite realizations \(X_A,X_B\) can
be homotopy equivalent, for any choices of spherical four-cell lifts: a
homotopy equivalence would induce the forbidden semilinear isomorphism on
\(\pi_2\). The local statement concerns CRT component modules and their
Postnikov \(2\)-types; it is not promoted as a localization theorem for the
complete finite CW spaces.

> **Freeze evidence, not ontology.**
