# Work 963 — metric loss becomes an additive conditional-covariance residual

Status: complete. Date: 2026-09-03.

The exact construction is
[apoly/conditional_covariance_residual.py](apoly/conditional_covariance_residual.py),
with frozen evidence in
[evidence/conditional-covariance-residual-v1.json](evidence/conditional-covariance-residual-v1.json).

## Theorem

Let a finite positive weighted feature family `X` be observed through a
deterministic fold `q:X -> Y`.  Its covariance metric has the exact split

\[
\boxed{
\operatorname{Cov}(X)=
\operatorname{Cov}(\mathbb E[X\mid Y])+
\mathbb E[\operatorname{Cov}(X\mid Y)].}
\]

The first term is the effective metric visible after the fold.  The second is
a positive-semidefinite vertical residual.  Together they reconstruct the
source covariance exactly.

For a nested tower `X -> Y -> Z`, the direct vertical residual composes:

\[
R_{X/Z}=R_{X/Y}+R_{\mathbb E[X\mid Y]/Z}.
\]

This is the metric counterpart of nested residual transfer.  It is not merely
a rank report: it is an equality of rational matrices with a positive
residual at every stage.

## Associahedral realization

The test family consists of the 42 heptagon triangulations, their exact GKZ
vectors on the parabola, and positive harmonic-Catalan root-fan weights.  The
fine observer remembers root-fan degree and the coarse observer remembers
whether that degree is at least two.  One-step and staged decompositions agree
exactly, all six metric pieces are positive semidefinite, and the total
rank-four GKZ metric loses rank under the coarse observer while its vertical
residual remains nonzero.

Positivity and nesting are load-bearing.  Signed weights produce a negative
variance, and a nonnested observer supplies no composable residual tower.
Metric reconstruction still does not construct a semantic arrow between two
presentations.

This closes the metric-residual frontier for finite positive deterministic
observer folds.  Extension to sheaves, singular smooth quotients, or
oscillatory weights remains a separate problem.

> **Freeze evidence, not ontology.**
