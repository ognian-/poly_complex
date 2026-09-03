# Work 885 — Gram formulas base-change while kernels stratify

Status: complete. Date: 2026-09-03.

The executable residue-ring laboratory is
[apoly/gram_base_change_zero_divisors.py](apoly/gram_base_change_zero_divisors.py),
with evidence in
[evidence/Gram-base-change-zero-divisors-v1.json](evidence/Gram-base-change-zero-divisors-v1.json).

## Exact transport

For every tested specialization `Z -> Z/n`, both

\[
H=B^TWB
\quad\text{and}\quad
\det H^{(i)}=\sum_T\prod_{e\in T}w_e
\]

commute exactly with base change.  The constant vector remains in the
kernel because `B1=0` over every coefficient ring.

## Kernel ramification

Formula transport does not reflect nondegeneracy.  For the single-edge
incidence form over `Z/n`, exhaustive panels prove

\[
\boxed{|\ker(wB)|=n\gcd(n,w).}
\]

A unit weight leaves only the constant family; every nonzero zero divisor
enlarges it.  On the weighted triangle, connected support—and even three
unit weights—can have zero tree determinant after specialization.  The
equal-weight integral triangle has reduced determinant three, but modulo
three its kernel grows from the constant line to nine points.

Thus base change transports the metric formula covariantly while creating
new witness fibres on arithmetic strata.  Positivity is not a residue-ring
notion and is not silently carried across this adapter.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m gram_base_change_zero_divisors
```

All 16 checks pass across 135 edge and 3,024 triangle panels. Archive
SHA-256:
`2a53d36ba0984427148cd87bb051a1a452d1dba1f2fb3b7c41a52f5d206904bb`.
Report digest:
`ed136ceb6a9e3bd71fc239933cb3d27a8351d0d6f3844df0bbbb53a684c395c7`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
