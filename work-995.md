# Work 995 — coercivity survives refinement only in the right metric

Status: complete. Date: 2026-09-03.

The exact bounds and finite panels are in
[apoly/kahler_uniform_coercivity_boundary.py](apoly/kahler_uniform_coercivity_boundary.py),
with evidence in
[evidence/Kahler-uniform-coercivity-boundary-v1.json](evidence/Kahler-uniform-coercivity-boundary-v1.json).

## Restricted source theorem

For a connected rank-one quiver with exponential ramps, the Kähler
potential on the common-rescaling quotient is coercive and has a unique
critical point when `θ` lies in the relative interior of the positive
incidence cone.  In the constructed panels

\[
\theta=B^Ty,\qquad y_e>0,
\]

so this condition is explicit.  This gives a genuine source sector whose
existence proof is finite-dimensional and does not use spherical
completeness.  It is a restricted positive case of the direction behind
Question 6.24, not an answer for arbitrary representations.

## Sharp refinement boundary

For one edge of coarse conductance `q` subdivided into `s` pieces, Work 994
gives fine conductance `sq`.  In the raw coordinate metric the first nonzero
Hessian eigenvalue is

\[
\lambda_1(s)=2sq\left(1-\cos\frac{\pi}{s+1}\right)=O(s^{-1}).
\]

Thus a uniform Euclidean gap is impossible.  Across 42 panels, extending to
128 subdivisions, the decay is explicit.

This loss is metric-dependent.  Give each materialized vertex cell volume
`1/s`.  The generalized gap becomes `s λ₁(s)` and satisfies

\[
s\lambda_1(s)\ge q.
\]

The continuous gradient semigroup therefore contracts the mean-zero sector
at a uniform rate, while the endpoint Schur fold retains the constant gap
`2q`.  The high-frequency eigenvalue still grows, so fixed-step discrete
iteration needs folding or multiscale preconditioning.

This also records that Work 863 had already found the abstract nonlinear
incidence Hessian.  Work 993's gain was to identify that same law inside the
paper's native rank-one potential and type its source hypotheses.

> **Freeze evidence, not ontology.**
