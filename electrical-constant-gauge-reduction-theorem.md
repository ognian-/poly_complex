# Electrical constant-gauge reduction theorem

Status: proved over fields. Date: 2026-09-05.

Let \(L\) be a symmetric graph Laplacian, possibly signed and singular, and
let \(R_B(L)\subset T^*k^B\) be its pivot-free boundary relation. Since

\[
L\mathbf1=0=\mathbf1^TL,
\]

every boundary relation contains the constant-potential zero-current line

\[
\ell=\langle(\mathbf1,0)\rangle
\tag{1}
\]

and every admitted current obeys

\[
\mathbf1^Tj=0.
\tag{2}
\]

Thus \(R_B\) lies in \(\ell^\omega\) and contains its characteristic line.
It has the canonical symplectic quotient

\[
\overline R_B=R_B/\ell
\subset \ell^\omega/\ell,
\tag{3}
\]

which is Lagrangian of dimension \(|B|-1\).

Choose a reference port \(b_*\). The quotient has integral coordinates

\[
q_i=u_i-u_{b_*},\qquad p_i=j_i\quad(i\ne b_*),
\tag{4}
\]

because current balance forces

\[
u^Tj=\sum_{i\ne b_*}(u_i-u_{b_*})j_i=\sum_iq_ip_i.
\tag{5}
\]

Changing the reference port is a symplectic coordinate change, not a change
of the quotient relation.

On an ordinary connected response chart, setting \(u_{b_*}=0\) identifies
the reduced relation with the graph of the grounded principal response
matrix. At a signed pole it may instead be vertical or partially defined.
The quotient remains valid in either case.

This theorem refines the Work 1276 graph \([I\mid\Lambda]\): that graph is an
unreduced Lagrangian carrying a distinguished constant line, while (3) is its
intrinsic electrical gauge quotient. It does not assert that this elementary
chart is the complete cactus/electroid compactification.

Global constant gauge, visible singular defect \(M\), and invisible interior
excess \(H\) are three distinct axes.

> **Freeze evidence, not ontology.**
