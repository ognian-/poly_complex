# Work 543 — Principal redundant filler matrices through (d_4)

Status: complete. Date: 2026-08-31.

Let (R=\mathbb Z[z,z^{-1}]), let (p\ne0), and use the identity basis
(S_1=A-B, S_2=B-C).  Three (3)-cells attach through

\[
P_p=p\begin{bmatrix}1&0&1\\0&1&1\end{bmatrix}:
R^3\longrightarrow R^2.
\]

The cellular boundary is not (P_p) itself: it is

\[
d_3=B P_p,qquad
B=\begin{bmatrix}1&0\\-1&1\\0&-1\end{bmatrix},
\]

where (B) embeds the identity basis in the face module.  This factorization
fixes the row, column, and sign convention.

Because (R) is a domain and (p\ne0),

\[
\ker P_p=R(-1,-1,1),\qquad
\operatorname{coker}P_p\cong(R/(p))^2.
\]

An actual (4)-cell is attached by

\[
d_4(1)=(-1,-1,1).
\]

The products (d_1d_2,d_2d_3,d_3d_4) vanish exactly.  Before the (4)-cell,
(H_3=R(-1,-1,1)); afterward (H_4=H_3=0), while

\[
H_2(\widetilde X)=\pi _2(X)\cong(R/(p))^2.
\]

The resulting exact presentation is

\[
0\to R\to R^3\to R^2\to(R/(p))^2\to0.
\]

The maximal minors are (p^2,p^2,-p^2), hence

\[
\operatorname{Fitt}_0=(p^2),\qquad
\operatorname{Fitt}_1=(p),\qquad
\operatorname{Supp}=V(p).
\]

Four nonzero Laurent probes certify the symbolic convention.  Killing
cellular (H_3) is not promoted here to a statement about (pi _3), and
the unit-case asphericity argument remains a separate gate.

> **Freeze evidence, not ontology.**
