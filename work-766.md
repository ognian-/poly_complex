# Work 766 — Metric gradients and adjoint residuals

Status: complete. Date: 2026-09-02.

[apoly/metric_gradient_transport.py](apoly/metric_gradient_transport.py)
connects plotwise differentials to the established quotient-metric and Schur
calculus.  Evidence is frozen in
[evidence/metric-gradient-transport-v1.json](evidence/metric-gradient-transport-v1.json).

## Exact quotient-gradient law

For a surjective linear fold `q`, source metric `G`, and induced quotient metric

\[
Q=(qG^{-1}q^{\mathsf T})^{-1},
\]

all 120 panels satisfy

\[
q\,\operatorname{grad}_G(g\circ q)
=\operatorname{grad}_Q g.
\]

The metric-optimal horizontal section

\[
S=G^{-1}q^{\mathsf T}Q
\]

lifts the quotient gradient back to the source exactly.  The covector chain
rule remains metric-independent.

## Two distinct residuals

Using an arbitrary target metric `H` leaves the explicit mismatch

\[
(qG^{-1}q^{\mathsf T}-H^{-1}),dg.
\]

It is nonzero in 119 of the 120 sampled panels.  Changing the right inverse by
a kernel-valued term leaves a different vertical residual whose energy is

\[
R^{\mathsf T}GR-Q=A^{\mathsf T}K^{\mathsf T}GKA.
\]

All twelve section panels recover this identity.  Thus metric mismatch and
splitting gauge are separate residuals.  Twelve additional panels confirm
that the same differential produces different gradients under different
metrics.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import metric_gradient_transport as m; print(m.self_check())'
```

All 17 checks pass.  Archive SHA-256:
`819bad6d9a2ba92b44b42d7752c1e4fbfa1c31966dd1028ba041b0f4cafa9357`.
Report digest:
`4adb6ef59c2d9b88fe24cf0864eb87ba1fd9d53779bff3be85ef8a4aa44fcfe8`.

> **Freeze evidence, not ontology.**
