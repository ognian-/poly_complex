# Work 530 — Fox and universal-cover identification

Status: complete. Date: 2026-08-31.

For the rooted presentation

\[
\langle x,z\mid A:x,\ B:x\rangle,
\]

the quotient group is `G=<z>=Z` and the group ring is
`R=Z[z,z^-1]`.  Evaluated Fox differentiation gives the same column for
both faces:

\[
d_2=
\begin{pmatrix}1&1\\0&0\end{pmatrix},
\qquad
d_1=\begin{pmatrix}0&z-1\end{pmatrix}.
\]

Hence

\[
H_2(\widetilde X)=\ker d_2
=R(1,-1)=R\Sigma,
\qquad H_1(\widetilde X)=0.
\]

Because the universal cover is simply connected, Hurewicz identifies this
module with `pi2(X)`.  This completes the topological identification that
Work 528 deliberately deferred.

Attaching the unit `Sigma` cell adds

\[
d_3=\binom{1}{-1}.
\]

It is injective over the Laurent domain and its image is all of `ker d2`.
Thus the filled cover has `H3=H2=H1=0`, while `pi1=<z>` is unchanged.

At deck level `k`, the two lifted faces meet the same lifted `x[k]` edge and
`Sigma_k=A_k-B_k` is a sphere.  Seven levels are frozen as a geometric
sentinel for the Laurent action.

Ordinary augmentation sees the corresponding change from
`(H2,H1,H0)=(1,1,1)` to `(H3,H2,H1,H0)=(0,0,1,1)`.

> **Freeze evidence, not ontology.**
