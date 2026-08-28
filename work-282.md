# Work 282 — A Lazy Differential-Constraint Family

Status: complete.

Date: 2026-08-28.

## 1. The selected spine scales symbolically

A `Map_N` schema binds the four regular constraints, Koszul carrier,
cellular specialization, cochain DGA, guards, and Stokes pairing independently
for every `i in [0,N)`.  For `N=10^12`, one finite schema denotes:

```text
Koszul ranks       N, 4N, 6N, 4N, N
cellular cells     15N
constraint rows    4N
tangent dimension  3N
Stokes basis laws  52N.
```

No fiber is enumerated.  Over `F5`, the guarded local boundary relation has
100 assignments, so the independent solution-family cardinality remains the
symbolic expression `100^N`.

## 2. Closed observations

Half-open interval observations normalize without ambient iteration.
Restrictions, unions, intersections, and the affine reversal
`i -> N-1-i` remain in the same schema.  The test intervals `[2,7)` and
`[5,10)` have union `[2,10)` and intersection `[5,7)`; reversal is
involutive and preserves fiber count.

Every local boundary square and all 52 Stokes basis laws lift fiberwise.

## 3. Boundary

The family has no cross-index incidence, coupled boundary condition, global
monodromy between fibers, or uniform analytic convergence claim.  Symbolic
rank scaling does not manufacture these structures.  They remain possible
future enrichments requiring separate admission.

```text
report identifier  Coh_poly/work282-indexed-differential-constraint-family/v1
report digest      6f3673de8ddececbeb3b84c80f36810a4756338ac5a4b6405879f418ae75614c
source sha256      95d77819acba34a80295b04ea1012102cd2df1d4fafa26424937eb1fb8f97120
```

> **Freeze evidence, not ontology.**
