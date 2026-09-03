# Work 944 — the Catalan/GKZ chart carries an exact toric Kähler metric residual

Status: complete. Date: 2026-09-03.

The executable construction is
[apoly/toric_kahler_metric_residual.py](apoly/toric_kahler_metric_residual.py),
with evidence in
[evidence/toric-Kahler-metric-residual-v1.json](evidence/toric-Kahler-metric-residual-v1.json).

## Result

Complexifying the GKZ log-partition parameters gives the finite potential

\[
K(z,\bar z)=\log\sum_T a_T e^{\langle z+\bar z,g_T\rangle}.
\]

Its Hermitian metric is exactly the GKZ covariance.  For the hexagon chart,
all three harmonic-Catalan weight choices have rank three, and the third
central-moment tensor is fully symmetric.  This gives a finite exact
potential-level closure certificate.

The metric adds new information to the fold.  Scalar projection collapses
the whole triangulation family to rank zero, while the retained metric
residual has rank three.  Changing the harmonic parameter changes that
metric by a nonzero exact rational tensor.  Conversely, a simultaneous
coordinate/feature transport is an exact isometry.

For independent state families, the product partition has a block-diagonal
metric and its rank is the sum of the factor ranks.  Thus factorization now
controls metric splitting, while phase and exact braid topology remain
separate observers: a unitary phase is invisible to this positive metric.

This is an ordinary finite toric Kähler chart.  It is not the categorical
Kähler structure or any of the paper's global conjectures.

> **Freeze evidence, not ontology.**
