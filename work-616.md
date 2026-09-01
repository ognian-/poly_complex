# Work 616 — Orientation transport and metric distortion

Status: complete. Date: 2026-09-01.

Orientation reversal has split into two operations that were previously easy
to conflate.

First, reversal of the deck coordinate is genuinely isometric. On a
degree-\(m\) cyclic cover let

\[
J_me_j=e_{-j}.
\]

Then

\[
J_mQ_mJ_m=T_m^{-1}-I_m.
\]

Applying \(I_{c_k}\otimes J_m\) in every cellular degree orthogonally
conjugates all four boundary maps and all five unit Hodge Laplacians. Thirty
controls verify every chain and Hodge square exactly.

Second, rewriting the reversed module in the normalized coordinate \(-A\)
is algebraic, not a unit-cell metric isometry. For \(m>1\), with
\(G=B_d^{\mathsf T}B_d\), the difference between the standard unit trace
vectors for the literal lifts \(A\) and \(-A\) is

\[
\boxed{
(0,0,
4Nm\operatorname{tr}(GA),
4Nm(\operatorname{tr}(GA)+\operatorname{tr}A),
4Nm\operatorname{tr}A).}
\]

All thirty sign controls satisfy the formula, and every selected nonzero
fixture distorts. Hence orientation-free equivalence of the \(2\)-type does
not imply isospectrality of the two standard unit presentations.

Lift changes expose the same distinction constructively. If
\(A'=A+NB\), Work 598's shear

\[
D_B=\begin{pmatrix}I&-B\\0&I\end{pmatrix}
\]

is the degree-three component of an integral chain isomorphism
\(F:C(A')\to C(A)\). Sixteen exact controls show that the unit spectra
change. But declaring the source Gram matrix

\[
G'_k=F_k^{\mathsf T}F_k
\]

makes every Hodge square commute: the chain map becomes an isometry. The
transported degree-three metrics are genuinely nondiagonal.

There is an even sharper counterexample. Over \(\mathbb F_3\),

\[
A=\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
A'=\begin{pmatrix}0&1\\0&1\end{pmatrix}
\]

are conjugate by \(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\),
so they define the same marked module, yet their standard unit Hodge moments
already differ on the threefold cover.

The verdict is precise: deck reversal is isometric; presentation
normalization is not. A metric can be transported through a chosen
equivalence, but the standard cell-basis metric is not a homotopy or module
invariant.

> **Freeze evidence, not ontology.**
