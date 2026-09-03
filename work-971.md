# Work 971 — associahedral paths become finite integrals and dynamics

Status: complete. Date: 2026-09-03.

The exact model is
[apoly/associahedral_path_integral_dynamics.py](apoly/associahedral_path_integral_dynamics.py),
with frozen evidence in
[evidence/associahedral-path-integral-dynamics-v1.json](evidence/associahedral-path-integral-dynamics-v1.json).

## Path-fold theorem

Use the associahedral pentagon `K_4` as the state space.  Composable rotations
are Segal paths; multiplying local weights and summing over an intermediate
presentation is exactly transfer-matrix composition.  Direct enumeration and
matrix powers agree for every path length through six in both positive and
cyclotomic sectors, and all tested decompositions `m+n` satisfy the gluing
law.

For the positive transfer `I+Adj(C5)`, normalization by three gives a Markov
operator.  Its square has every entry at least `1/9`, hence a uniform Doeblin
minorization of `5/9` and a two-step contraction bound of `4/9`.  This gives a
rigorous finite convergence mechanism to the uniform stable alternative.

## Braided sector

Give every forward pentagon edge phase `q` and every reverse edge `q^-1`,
where `q^2+q+1=0`.  The forward holonomy is `q^5=q^2`, so it cannot be gauged
away.  The 243 vertex gauges produce exactly 81 edge-phase charts, all with
the same closed path traces.

The positive and braided transfers have the same support and every nonzero
weight has unit norm, yet their path partitions differ; in the displayed
trivialization the constant-boundary braided partition cancels for every
positive length.  Metric support alone therefore cannot reconstruct phase
holonomy or oscillatory dynamics.

This is an exact finite path integral and a finite transfer system.  It does
not manufacture a continuum measure, and its cyclotomic operator is not a
stochastic process.

> **Freeze evidence, not ontology.**
