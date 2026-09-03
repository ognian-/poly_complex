# Work 983 — singular presentations reveal a canonical quotient residual

Status: complete. Date: 2026-09-03.

The exact rational implementation is
[apoly/singular_residual_gram.py](apoly/singular_residual_gram.py), with frozen
panels in
[evidence/singular-residual-Gram-v1.json](evidence/singular-residual-Gram-v1.json).

## Result

The residual-Gram identity survives redundant and singular conditioning
presentations, but not by pretending that the singular block is invertible.
Replace the columns of \(Z\) by any basis \(W\) of their image and put

\[
R_Z=I-W(W^TW)^{-1}W^T.
\]

Then \(R_Z\), \(X^TR_ZX\), and the resulting form on
\(\mathbb Q^m/\operatorname{im}Z\) are independent of \(W\). The form is the
ordinary Schur complement along the compressed block \(W^TW\), even when the
raw block \(Z^TZ\) has no inverse. Its kernel consists exactly of coefficient
vectors \(c\) for which \(Xc\) lies in the conditioned subspace.

Five exact panels include duplicate, zero, and rank-one redundant columns.
All tested invertible basis changes preserve both the projector and residual
Gram form. The theorem is deliberately scoped to finite-dimensional rational
spaces with a declared positive Euclidean pairing; the module and
bad-coefficient boundary is the next Work.
