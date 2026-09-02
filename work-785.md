# Work 785 — Recoverable witnesses versus invariant residual classes

Status: complete. Date: 2026-09-02.

[apoly/cross_category_residual_completion.py](apoly/cross_category_residual_completion.py)
tests residual completion in eight coefficient settings. Evidence is frozen in
[evidence/cross-category-residual-completion-v1.json](evidence/cross-category-residual-completion-v1.json).

## The two-stage residual principle

Across the tested categories, the safe common pattern is not a universal
difference operation. It is a comparison lens

\[
(p,q)\longmapsto (p,r_{p,q})\longmapsto [r_{p,q}],
\]

with two deliberately distinct stages:

1. a based, typed witness `r` sufficient to reconstruct `q` from `p`; and
2. an invariant quotient `[r]` suitable for comparison across gauges,
   presentations, or trivializations.

The first is recoverable but choice-dependent. The second is intrinsic in the
declared sense but generally loses reconstruction data.

For groups, `r=qp⁻¹` and `q=rp`; changing frame conjugates `r`. For sheet
permutations, the labelled witness reconstructs the alternative while cycle
type forgets labels. For relations and monomial ideals, ordered added/removed
sets reconstruct the target presentation. For additive Čech data, a base
section plus overlap differences reconstructs the local sections while the
cycle sum is the obstruction class. Metric defects recover the target metric
from `TᵀGT`; chain curvature is retained without being falsely advertised as
a repair.

## Why both layers are necessary

The 1,073 exact comparison lenses all satisfy their reconstruction and zero
laws. Three explicit collisions show that coarse invariant summaries cannot
serve as witnesses:

- identity and a nontrivial Jordan block have the same trace and determinant;
- distinct labelled permutations have the same cycle type; and
- distinct relations have the same cardinality.

The emerging architecture is therefore a witness fibration over an invariant
residual class, not one flat residual field. This is likely the right data
shape for reflective search: rank by stable classes, then hand the full
witness to independent reconstruction.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import cross_category_residual_completion as m; print(m.self_check())'
```

All 16 checks pass. Archive SHA-256:
`ae8db97cb2c1f3e2b29fa922bcea1c34fefd76d1796e9ec91a5120c64cc91d45`.
Report digest:
`b7dfd129a3584da812cbd4b38dc11dc62f231388cd7661ef20a8565faa2165ed`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
