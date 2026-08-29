# Work 372 — Twisted de Rham Object-per-Dimension Bicomplex

Status: complete. Date: 2026-08-29.

Ten homogeneous singularity fixtures now carry literal monomial-form models
of

```text
D_u = df wedge + u d.
```

Across 130 finite weight slices, the code computes both differentials and
checks coefficientwise

```text
d^2 = 0,
(df wedge)^2 = 0,
d(df wedge) + (df wedge)d = 0,
D_u^2 = 0.
```

Specialization at `u=0` recovers the `df`-Koszul carrier exactly. A nonclosed
one-form control `x dy` fails the mixed anticommutation law, showing that the
differential is earned from exactness rather than inferred from two indices.

This is the first genuine object-per-dimension bicomplex in the unified line:
form degree supplies actual incidence, while `u` retains the second filtered
direction. It does not thaw the unrelated ramification-depth K0 grading, whose
vertical differential remains absent. Nor does square-zero alone supply
vanishing cycles; the microlocal/categorical comparison is still required.

```text
report  Coh_poly/work372-twisted-de-rham-bicomplex/v1
digest  534f16d7326acdf72e62aadaa59be254b6dae3aece2adf98e2e939ffe5959916
source  d2b3f6460db5f0bade11303fc23a8e14d0e187c59ea38a02ea2366602be89699
```

> **Freeze evidence, not ontology.**
