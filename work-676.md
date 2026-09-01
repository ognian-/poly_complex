# Work 676 — Nested Schur folds and metric gauge

Status: complete. Date: 2026-09-01.

Work 675's residual metric fold composes.  For

\[
C=H\oplus M\oplus V
\]

with positive Gram matrix \(G\), eliminating \(V\) and then \(M\) gives the
same effective form on \(H\) as eliminating \(M\oplus V\) at once:

\[
\operatorname{Schur}_M(\operatorname{Schur}_V G)
=\operatorname{Schur}_{M\oplus V}G.
\tag{676.1}
\]

This is not only a scalar equality.  Write the first coupling as

\[
A_V=(A_{VH}\;A_{VM})
\]

and the second as \(A_M\).  The direct coupling into \(M\oplus V\) is

\[
\boxed{
A_{M\oplus V}=
\begin{pmatrix}
A_M\\ A_{VH}-A_{VM}A_M
\end{pmatrix}.}
\tag{676.2}
\]

The lower term records how the optimal middle lift changes the subsequent
vertical lift.  Together with the two vertical forms, it reconstructs the
source by reversing the two Work-675 block factorizations.  Determinants
factor through the same tower.

## Coupling is a metric gauge field

Change the declared section by a graph \(S:H\to V\):

\[
(h,v)_{\mathrm{old}}=(h,v+Sh)_{\mathrm{new}}.
\]

Then

\[
G_{\mathrm{eff}}'=G_{\mathrm{eff}},\qquad
G_{VV}'=G_{VV},\qquad
A'=A+S.
\tag{676.3}
\]

Thus the effective and vertical metrics are invariant under section gauge,
while the coupling transforms affinely.  Choosing \(S=-A\) gives the
orthogonal gauge, in which the coupling vanishes and the horizontal block is
exactly \(G_{\mathrm{eff}}\).  This proves why coupling must not be called
intrinsic without its splitting or gauge law.

## Scoped base change

For fold-preserving block changes \(P=\operatorname{diag}(U,W)\),

\[
G_{\mathrm{eff}}'=U^{\mathsf T}G_{\mathrm{eff}}U,
\quad
G_{VV}'=W^{\mathsf T}G_{VV}W,
\quad
A'=W^{-1}AU.
\tag{676.4}
\]

The same formula holds for an injective retained pullback \(T:H'\hookrightarrow
H\), with \(A'=AT\).  Coordinate changes that mix vertical directions into
the retained quotient do not preserve the fold and explicitly fail the naïve
invariance test.  No arbitrary commutative base-change claim is made.

Exact rational reconstruction tests (676.1)–(676.4), orthogonalization,
determinant factorization, and hostile mixing on the full Work-675 corpus.

The executable construction is
[`apoly/nested_schur_metric_fold.py`](apoly/nested_schur_metric_fold.py), with
evidence in
[`evidence/nested-schur-metric-fold-v1.json`](evidence/nested-schur-metric-fold-v1.json).

> **Freeze evidence, not ontology.**
