# Work 343 — The Conductor–Different Adapter

Status: complete. Date: 2026-08-29.

Fourteen branch-point panels now compare source different lengths, their
finite pushforward, the discriminant coefficient, and the Artin conductor of
the local permutation representation. Every panel satisfies

```text
coeff_y(f_* R_f)
  = sum_(x|y) residue_degree(x/y) * delta_x
  = a_y(Ind 1)
  = rank - rank(inertia invariants) + Swan.
```

The panels include split tame fibers, single and multiple wild components,
unramified sheets, a residue-degree control, and wild twins. A cubic tame
branch and two quadratic tame branches already show that the coefficient is
not invertible to component structure; the wild twins additionally show that
ordinary invariant rank does not determine the coefficient.

```text
report  Coh_poly/work343-conductor-different-adapter/v1
digest  0e933db7d225058fa0d5db4f70f66c77c019012784cc7feae767645b4badde4e
source  3780e78d49b6398528363067b28b08cbedec8b45de67669dae465fdf48f1bb3e
```

> **Freeze evidence, not ontology.**
