# Work 964 — the conditional metric residual has an exact Schur realization

Status: complete. Date: 2026-09-03.

The bridge is
[apoly/schur_gkz_residual_bridge.py](apoly/schur_gkz_residual_bridge.py),
with frozen evidence in
[evidence/Schur-GKZ-residual-bridge-v1.json](evidence/Schur-GKZ-residual-bridge-v1.json).

## The bridge

Let `X` be the weighted GKZ feature matrix and let `Z` be the one-hot matrix
of an observer partition.  In the weighted joint Gram matrix of `(X,Z)`, the
Theory 47 coupling is

\[
A=(Z^TWZ)^{-1}Z^TWX.
\]

Its rows are exactly the conditional feature means.  Eliminating the
indicator block gives

\[
\boxed{
X^TWX-X^TWZ(Z^TWZ)^{-1}Z^TWX
=\mathbb E[\operatorname{Cov}(X\mid Z)].}
\]

Thus Work 963's vertical conditional-covariance residual is exactly a Schur
complement in a weighted regression presentation.  The identity holds for
both the five-class root-degree observer and its two-class quotient on all 42
heptagon triangulations.

## The crucial role reversal

The Schur-effective matrix is the **vertical** object in the conditional
observer split.  The conditional-effective object is instead the covariance
of the group means.  They add to total covariance but are generally unequal.
Consequently conditional covariance and Schur elimination are connected by a
native adapter, not identified by terminology.

Nested observers give nested indicator subspaces.  The difference between
the coarse and fine Schur residuals is positive semidefinite and equals the
middle residual from Work 963 exactly.  This imports Theory 47's completed
square, coupling, gauge, and staged-elimination machinery into the GKZ chart.

Positive nonempty observer fibres make `Z^TWZ` invertible.  Duplicating an
indicator leaves the observer unchanged but makes this presentation
singular, forcing the quotient/gauge treatment rather than an unchecked
inverse.  The metric adapter still does not reconstruct microstate semantics.

> **Freeze evidence, not ontology.**
