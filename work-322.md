# Work 322 — AD Folds and Ramification Geometry

Status: complete. Date: 2026-08-29.

Forward and reverse AD now share one provenance-bearing occurrence fold:

```text
D(sum_k a_k t^k)
 = sum_k sum_(j=1)^k a_k t^(k-1).
```

Forward mode multiplies the input tangent by the folded derivative; reverse
mode sends every occurrence cotangent back and sums them.  Twenty-eight
tokens reconstruct all six derivatives.  Their cancellations at critical
points recover the derivative orders frozen in Work 314.

For a local branch `x-b=a s^e+...`, the pullback flat metric has leading form

```text
e^2 |a|^2 r^(2e-2) (dr^2+r^2 dtheta^2).
```

With radial distance `rho~|a|r^e`, a small circle has length
`2*pi*e*rho`: the completed local model has cone angle `2*pi*e`, normalized
excess `e-1`, and curvature charge `1-e`.  The inverse derivative has pole
exponent `(e-1)/e`, while its relative condition tends to `1/e`.

Across all finite and infinity branches, summed normalized cone excess equals
the discriminant/projective order, permutation defect, and `rank(P-I)` via an
explicit adapter.  Magnitude is not topology: rescaling `a` by seven scales
the metric by 49 but leaves angle, cycle type, and incidence rank unchanged.
The object-per-dimension placement is now concrete—values in dimension zero,
tangent/cotangent transport in one, metric/cycle geometry in two, and the
global branch budget in three—without identifying those carriers.

```text
report  Coh_poly/work322-ramification-ad-metric/v1
digest  e698096c4e859fc339ab63736ac1d88fa9385754b0bd21efbe1315bda8caeeaf
source  45f06ae5d5f81d09cadf249a69a4f7321e72f39e836ceee7ea39f6ff06b03ef7
```

**Freeze evidence, not ontology.**
