# Work 864 — Metric Hessians expose tree and Fitting strata

Status: complete. Date: 2026-09-02.

The executable factor/valuation study is
[apoly/laplacian_fitting_tropical_bridge.py](apoly/laplacian_fitting_tropical_bridge.py),
with canonical evidence in
[evidence/laplacian-fitting-tropical-bridge-v1.json](evidence/laplacian-fitting-tropical-bridge-v1.json).

## Matrix-Tree factor observer

For every connected labelled graph on four vertices, the reduced determinant
of the Work 863 weighted Hessian equals its weighted spanning-tree sum.  All
38 graphs pass.  On the triangle the symbolic minor is

\[
\boxed{w_{01}w_{12}+w_{12}w_{20}+w_{20}w_{01}.}
\]

Thus metric geometry produces a canonical polynomial observer whose factors
and degeneration support belong to the factorization line.  In the paper's
strictly positive ramp chart this minor cannot vanish; formal factor support
lives on an extension or boundary of that chart.

## Tropical Fitting bridge and strict losses

Over a DVR, products of non-Archimedean singular values are controlled by
valuations of determinantal ideals.  The matrices

\[
\operatorname{diag}(t,t^3),
\qquad
\operatorname{diag}(t^2,t^2)
\]

have the same determinant valuation `4` and the same `Fitt_0`, but different
`Fitt_1`, singular profiles, and cokernel modules.  A determinant is not the
full residual presentation.

Over `k[[t]][x]`, `(x,t)` and `(x+1,t)` have the same Gauss `t`-valuation but
different support, while `(x,t)` and `(x^2,t)` have the same reduced support
and tropical value but different thickness.  Hence

\[
\boxed{
H\;>\;\text{all Fitting levels}\;>\;\det H\;>\;\text{valuation shadows}.}
\]

The arrows are observer losses, not equivalences.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m laplacian_fitting_tropical_bridge
```

All 13 checks pass. Archive SHA-256:
`599db752cdfb7862b1aee96bc2a0f5ea242f4b05d02e7fa53869233576b88913`.
Report digest:
`a8632c3d03b9073cfd0f24b28290b843ad91d17fa1c1eaef16952db8c01bcbec`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
