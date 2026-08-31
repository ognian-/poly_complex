# Work 571 — Exact delayed-jet pair theorem

Status: complete. Date: 2026-08-31.

The tournament's candidate is now an exact Laurent-module theorem.  For

\[
B_{p,m}=R/(p,q^m),
\]

the classes \(1,q,\ldots,q^{m-1}\) identify the underlying group with
\((\mathbb Z/p)^m\), and multiplication by \(q\) is one nilpotent Jordan
block of length \(m\).  Consequently, for a partition \(\lambda\),

\[
j_\lambda(k)
=\dim_{\mathbb F_p}\left(B_\lambda/q^kB_\lambda\right)
=\sum_i\min(\lambda_i,k).
\]

For \(M,N\) selected in Work 570, both underlying groups are

\[
(\mathbb Z/2)^6\oplus(\mathbb Z/3)^6,
\]

and both reduced supports are

\[
V(6,q)=V(2,q)\cup V(3,q).
\]

Their fixed-prime derived towers agree through order one, and their entire
unlabelled dimension-and-transition towers agree through every frozen order.
At \(k=3\), however,

\[
\begin{array}{c|cc}
&p=2&p=3\\ \hline
j_M(3)&5&6\\
j_N(3)&6&5.
\end{array}
\]

The \(p\)-primary subgroup is characteristic in the underlying abelian group,
and an \(R\)-linear map must commute with \(q\).  These reciprocal dimensions
therefore prove

\[
\boxed{M\not\cong_R N.}
\]

There is a second exact witness.  Localizing at \((p,q)\), a two-block sector
of type \((a,b)\) has

\[
\operatorname{Ann}=(p,q^{\max(a,b)}),
\qquad
\operatorname{Fitt}_1=(p,q^{\min(a,b)}).
\]

Thus \((4,2)\) and \((3,3)\) have both different annihilator depth and
different first Fitting depth, even though their total length and lower jets
agree.  Eighteen exact checks independently compare the partition formula
with explicit nilpotent matrices.

No classification beyond this block category and no statement about
\(\Gamma(M)\) or \(\Gamma(N)\) is made here.

> **Freeze evidence, not ontology.**
