# Work 280 — EML Jets and Reverse Occurrence Folds

Status: complete.

Date: 2026-08-28.

## 1. One uniform EML differential rule

On the safe-real chart `y>0`,

\[
E(x,y)=e^x-\log y,
\qquad
dE=e^x dx-\frac{dy}{y}.
\]

Reverse mode sends an incoming adjoint `bar z` to

\[
\bar x=\bar z e^x,
\qquad
\bar y=-\bar z/y.
\]

Exact transpose-pairing identities hold for one EML gate, an EML gate whose
two inputs share one source, and the three occurrences of `x` in `x*x+x`.

## 2. Fold is derivative provenance

For a shared source, reverse mode must sum contributions over occurrence
paths.  At `x=2` with output adjoint `3`, the three paths through `x*x+x`
contribute `6`, `6`, and `3`; the source adjoint is `15`.  Last-write
semantics would return `3` and is explicitly rejected.

Each contribution retains path, source, semantic role, local derivative,
incoming adjoint, and resulting contribution.  This gives HDAG/fold history a
new operational role: it explains *why* cotangents add, not merely that the
final scalar is a sum.

For diagonal EML sharing at `u=1`, forward contributions `3e` and `-3` sum to
`3(e-1)`; reverse contributions `5e` and `-5` sum to `5(e-1)`.  Equal primal
values with occurrence tangents `(1,-1)` instead give `e+1`, not the shared
`e-1`; values alone cannot authorize tangent merging.

## 3. ODE contact

The first jet of `exp` at zero is `(1,1)`, exactly the first-jet solution of
`y'=y, y(0)=1`.  This is a bounded contact point, not an analytic existence
proof or a full reverse differential category.

```text
report identifier  Coh_poly/work280-eml-fold-forward-reverse-ad/v1
report digest      65d99e07f9107e04fb5b9ef05e615d36aa139203beee0fb58bd607f928dd3798
source sha256      2d30d39a5c23731b4a0fee40fb6a0d9d91736b171572f62d2af9866dc0343b69
```

> **Freeze evidence, not ontology.**
