# Staged-fold Fitting and extension theorem

Status: proved for the displayed integral two-stage presentations.
Date: 2026-09-05.

Consider the full-rank presentation

\[
M(a,b,t)=\operatorname{coker}
\begin{pmatrix}a&t\\0&b\end{pmatrix},
\qquad a,b>0.
\tag{1}
\]

It is a marked extension

\[
0\longrightarrow \mathbb Z/a
\longrightarrow M(a,b,t)
\longrightarrow \mathbb Z/b
\longrightarrow0.
\tag{2}
\]

If the endpoint identifications are fixed, its extension class is
$-t\bmod \gcd(a,b)$ in
$\operatorname{Ext}^1(\mathbb Z/b,\mathbb Z/a)\cong
\mathbb Z/\gcd(a,b)$.  The Fitting ideals are

\[
\operatorname{Fitt}_0(M)=(ab),\qquad
\operatorname{Fitt}_1(M)=(\gcd(a,b,t)),\qquad
\operatorname{Fitt}_2(M)=(1).
\tag{3}
\]

Thus the top ideal records total torsion and is multiplicative across stages.
For a split direct sum, the full formula is

\[
\operatorname{Fitt}_k(M\oplus N)=
\sum_{i+j=k}\operatorname{Fitt}_i(M)\operatorname{Fitt}_j(N).
\tag{4}
\]

Lower ideals can detect coupling invisible to the determinant: for
$(a,b)=(2,2)$, $t=0$ gives Smith type $(2,2)$ while $t=1$ gives $(1,4)$.
Both have determinant $4$.

## Exact limit of the observer

Fitting data is not the marked history.  For $(a,b)=(5,5)$, couplings
$t=1$ and $t=2$ have the same Smith module and all the same Fitting ideals,
but represent different marked extension classes.  Hence a staged derived
fold should retain its exact-sequence filtration; determinant and Fitting
ideals are useful shadows of that filtration, not replacements for it.

> **Freeze evidence, not ontology.**
