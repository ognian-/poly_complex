# Work 829 — Presentation stiffness is a Gram/Fitting shadow

Status: complete. Date: 2026-09-02.

[apoly/presentation_rank_metric_geometry.py](apoly/presentation_rank_metric_geometry.py)
joins exact residuals to rank-gap transport and phase-space metrics. Canonical
evidence is in
[evidence/presentation-rank-metric-geometry-v1.json](evidence/presentation-rank-metric-geometry-v1.json).

## The scalar Hessian becomes a relation Gram matrix

For an abelian relation matrix `A`, define

\[
E_A(\theta)=\sum_i|e^{i(A\theta)_i}-1|^2.
\]

At every exact character,

\[
\boxed{\operatorname{Hess}E_A=2A^\top A.}
\]

Its rank equals the relation rank, and Cauchy–Binet gives

\[
\det(A^\top A)=\sum_I\det(A_I)^2.
\]

All 728 integer panels verify the resulting Gram/minor identity. The old
scalar stiffness `2k^2` is the one-column instance. Metrics and factorization
are therefore related through squared maximal minors, though orientation and
other presentation data can still collide.

The Theory 54 gap-character law also lifts: multiplicative rank-gap weights
factor through every Fox path to the same total attachment gap. An affine
weight breaks the exact commutator cancellation in the control fixture.

Frobenius residual energy is preserved by orthogonal base change but changes
under a nonunitary conjugation. Near-zero energy remains nonexact. These are
metric observers of an algebraic zero locus, not new topological invariants.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m presentation_rank_metric_geometry
```

All 15 checks pass across 728 Gram/minor panels. Archive SHA-256:
`e53ec0f798226db5e2b19fb3ab83fcb7afef0a80920bad12ba2bee341f864170`.
Report digest:
`bb49ad88fcc4e7eb207b4141f8f75cb85bec443054bf1fea98f967f79891946e`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
