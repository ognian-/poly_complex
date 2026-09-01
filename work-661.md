# Work 661 — Weighted correspondences and their exact quotient

Status: complete. Date: 2026-09-01.

For finite sets \(X,Y\), a weighted correspondence

\[
X\xleftarrow{p}S\xrightarrow{q}Y,
\qquad w:S\to R
\]

linearizes to

\[
(L_Sf)(y)=\sum_{s:q(s)=y}w(s)f(p(s)),
\]

or equivalently to the matrix

\[
(L_S)_{y,x}
=\sum_{s:p(s)=x,\ q(s)=y}w(s).
\tag{61.1}
\]

Every finite \(R\)-matrix has a normal representative: one witness of weight
\(M_{y,x}\) for each nonzero entry. Thus linearization is full.

It is not faithful. Parallel witnesses of weights \(2\) and \(-1\) have the
same image as one witness of weight \(1\), while witnesses of weights \(1\)
and \(-1\) give a nonempty span that linearizes to zero. The exact statement
is therefore

\[
\boxed{
\frac{\{\text{finite weighted spans}\}}
{\text{equal fibrewise total weights}}
\cong
\operatorname{Mat}_R.}
\tag{61.2}
\]

The quotient has a canonical reduced matrix representative, but the original
witness geometry retains provenance that the operator forgets.

Unweighted spans recover only nonnegative integral matrices by multiplicity.
Signed, complex, oscillatory, or quadratic phases genuinely require weights.
This is the first obstruction to identifying bare spans with all transfer
operators.

## Convolution as a restricted correspondence sector

For a finite abelian residual group, the convolution matrix satisfies

\[
M_{y,x}=k(y-x).
\]

Hence convolution is precisely the translation-invariant square sector of
weighted correspondence linearization. The universal matrix construction is
larger; residual symmetry cuts it down to the commutant found in Work 658.

The bounded certificate covers 36 source/target shapes, 225 matrix units, 125
general integral matrices, 25 explicit failures of faithfulness, and all 54
bounded abelian group types. It checks 118,595 convolution matrix
coefficients.

This finite result is the decategorified counterpart of the span-to-linear-
operator construction in
[Baez–Hoffnung–Walker](https://arxiv.org/abs/0908.4305), while retaining the
project's explicit coefficient and quotient boundary.

The executable certificate is
[`apoly/weighted_correspondence_linearization.py`](apoly/weighted_correspondence_linearization.py),
with evidence in
[`evidence/weighted-correspondence-linearization-v1.json`](evidence/weighted-correspondence-linearization-v1.json).

> **Freeze evidence, not ontology.**
