# Work 532 — Coefficient specialization and resonance

Status: complete. Date: 2026-08-31.

Let a flat coefficient system send the residual loop `z` to an invertible
operator `T` on a finite-dimensional vector space.  A cell along
`p(z) Sigma` specializes to

\[
d_3=\binom{p(T)}{-p(T)}.
\]

The complete twisted homology is then

\[
\boxed{
H_3=\ker p(T),\quad
H_2=\operatorname{coker}p(T),\quad
H_1=\ker(T-I),\quad
H_0=\operatorname{coker}(T-I).}
\]

This turns polynomial factorization into a resonance classifier:

- `z-1` detects fixed directions;
- `z+1` detects sign directions;
- `z^2+1` detects quarter-rotation directions;
- `(z-1)^2` sees deeper generalized eigendirections than `z-1` alone.

In particular, a size-two Jordan block at eigenvalue one has a
one-dimensional kernel for `T-I` but a two-dimensional kernel for
`(T-I)^2`.  The complex therefore records multiplicity and nilpotent depth,
not only a list of eigenvalues.

Gauge covariance

\[
p(S^{-1}TS)=S^{-1}p(T)S

\]

and orientation covariance under `z->z^-1`, `T->T^-1` are exact in all
frozen cases.  Forgetting to involute the polynomial under orientation
reversal is detected by a rank-changing sentinel.

A singular `T` is still evaluated algebraically but remains a directed
action control.  It is not promoted to a flat local system.

> **Freeze evidence, not ontology.**
