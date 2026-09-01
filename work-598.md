# Work 598 — Exact composite-modulus resolution

Status: complete. Date: 2026-09-01.

Let \(N\ge2\), \(d\ge1\), \(A\in M_d(\mathbb Z/N)\), and choose any
integer lift of \(A\). Over

\[
R=\mathbb Z[z,z^{-1}],\qquad q=z-1,
\]

put

\[
P_A=[N^2I_d\mid qI_d-NA],\qquad
S_A=\begin{bmatrix}-(qI_d-NA)\\N^2I_d\end{bmatrix}.
\]

Then

\[
\boxed{
0\longrightarrow R^d\xrightarrow{S_A}R^{2d}
\xrightarrow{P_A}R^d\longrightarrow M_A\longrightarrow0
}
\]

is exact, where

\[
M_A=(\mathbb Z/N^2)^d,\qquad q=N A.
\]

The proof does not use primality. If

\[
N^2u+(qI_d-NA)v=0,
\]

reduction modulo \(N\) gives \(q\bar v=0\). Multiplication by the monic
Laurent polynomial \(q=z-1\) is injective over every coefficient ring, even
one with zero divisors, so \(v=Nv_1\). Cancel \(N\), repeat the argument,
and obtain

\[
v=N^2w,\qquad u=-(qI_d-NA)w.
\]

Thus \(\ker P_A=\operatorname{im}S_A\). The lower \(N^2I_d\) block makes
\(S_A\) injective because \(R\) is torsion-free over \(\mathbb Z\).

The construction depends only on \(A\bmod N\). If \(A'=A+NB\), then

\[
D_B=\begin{bmatrix}I&-B\\0&I\end{bmatrix}
\]

satisfies

\[
P_{A'}=P_AD_B,\qquad D_BS_{A'}=S_A.
\]

Hence different integer lifts give explicitly isomorphic free resolutions.
Also \(z=I+NA\) is invertible modulo \(N^2\), with inverse \(I-NA\).

There is an exact classification at the module level:

\[
\boxed{M_A\cong_RM_B
\quad\Longleftrightarrow\quad
A\sim B\text{ in }M_d(\mathbb Z/N).}
\]

Indeed an \(R\)-module isomorphism reduces modulo \(N\) to an invertible
\(U\) satisfying \(UA=BU\). Conversely such a \(U\) lifts to an invertible
matrix modulo \(N^2\) which intertwines \(I+NA\) and \(I+NB\).

Sixteen rank/modulus matrix controls, seven bounded monic-regularity
censuses, and complete \(2\times2\) similarity censuses over
\(N=2,3,4,6\) pass. The latter have respectively \(6,12,28,72\)
similarity classes.

No cellular realization or full homotopy classification is inferred in this
work; those remain separate gates.

> **Freeze evidence, not ontology.**
