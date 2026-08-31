# Work 544 — Mixed arithmetic–monodromy Hilbert–Burch matrix

Status: complete. Date: 2026-08-31.

Put (q=z-1) in (R=\mathbb Z[z,z^{-1}]) and attach three (3)-cells by

\[
H=\begin{bmatrix}2&q&0\\0&2&q\end{bmatrix}.
\]

There is an exact coefficient syzygy

\[
s=(q^2,-2q,4)^T,
\qquad Hs=0.
\]

It generates the full kernel.  Indeed, from
(2a+qb=0), primality of (q) gives (a=qt) and then (b=-2t).
The second equation gives (qc=4t), hence (t=qu), and
((a,b,c)=u(q^2,-2q,4)).  This uses that the Laurent ring is a UFD and
that (q) divides neither (2) nor (4).

An actual (4)-cell realizes (s).  It is injective, and the exact chain
calculation gives cellular (H_4=H_3=0).  The remaining module is

\[
H_2(\widetilde X)=\pi _2(X)=\operatorname{coker}H.
\]

Its Fitting ideals expose the new phenomenon:

\[
\operatorname{Fitt}_1=(2,q),\qquad
\operatorname{Fitt}_0=(4,2q,q^2)=(2,q)^2.
\]

Thus its support is the single arithmetic–monodromy intersection

\[
V(2,z-1),\qquad R/(2,z-1)\cong\mathbb F_2.
\]

Although (2) and (q) have gcd (1), the ideal ((2,q)) is proper: the
ring is not Bézout.  Reducing modulo this ideal makes (H) zero and leaves
a two-dimensional residue cokernel, certifying nontriviality.  Orientation
reversal preserves the support because (z^{-1}-1=-z^{-1}(z-1)).

This resolves cellular (H_3), not (pi _3); the latter boundary is kept
explicit for the next topological work.

> **Freeze evidence, not ontology.**
