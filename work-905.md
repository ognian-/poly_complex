# Work 905 — Hessian-minor polynomials control local phase, not slicing

Status: complete. Date: 2026-09-03.

The exact and numerical probe is
[apoly/phase_slicing_obligation_probe.py](apoly/phase_slicing_obligation_probe.py),
with canonical evidence in
[evidence/phase-slicing-obligation-probe-v1.json](evidence/phase-slicing-obligation-probe-v1.json).

## Metric, polynomial, factorization, and phase meet

For the exact Lagrangian graph `graph(epsilon df)` with Hessian eigenvalues
`lambda_j`, its local phase is

\[
\theta_\varepsilon
=\arg\det(I+i\varepsilon\operatorname{Hess}f)
=\sum_j\arctan(\varepsilon\lambda_j).
\]

The determinant is the exact polynomial

\[
\boxed{\det(I+i\varepsilon H)
=\sum_k(i\varepsilon)^k e_k(\lambda),}
\]

whose coefficients are sums of principal Hessian minors.  Thus the metric
Hessian, original polynomial complex, and factorization/minor observers all
feed the same phase adapter.  All 4,680 rational determinant panels agree.

Since `|atan(epsilon lambda)| <= epsilon |lambda|`, a compact family with
uniform trace-norm bound `M` has phase amplitude at most `2 epsilon M`.
All 750 sampled graph panels and 620 target-width witnesses satisfy this
bound; choosing `epsilon <= delta/(2M)` makes the local phase as narrow as
requested.

## The slicing defect remains six-dimensional

This closes only the narrow-phase obligation in this exact-graph family.
It does not establish the categorical central-charge ray, shift covariance,
phase-ordered Hom vanishing, Harder–Narasimhan filtrations, local finiteness,
or support control.  Those six missing obligations form the present `H_0`
of the source slicing interface.  A finite semisimple category is included
as an independent consistency control satisfying the familiar axioms, not
as a transfer theorem.

Consequently this is a strong cross-lineage mechanism and a bounded input to
Conjecture 3.4, not a proof of that conjecture.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m phase_slicing_obligation_probe
```

No historical Work was replayed.

> **Freeze evidence, not ontology.**
