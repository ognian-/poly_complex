# Work 232 — Fiber/coefficient/restriction interchange

Status: complete.

Date: 2026-08-28.

Third work of the Coherent Fibered Descent campaign.

## 1. Rectangular coefficients commute with the fiber map

For every integral coefficient map `u:Z^k→Z^l`, extending the four chain
complexes and `(R,S,Q)` by `u` produces a corrected homotopy-fiber map. In
direct-sum-compatible coordinates its blocks are literally

```text
R⊗u,  -(Q⊗u),  S⊗u.
```

The construction was tested with the noninvertible diagonal map
`u=[1,1]^T:Z→Z²`; no inverse is used. Successive changes by `u` and `v`
agree exactly with direct change by `vu`, including the fiber comparison.

## 2. Coefficients commute with closed sparse observation

On the Work-225 cyclic carrier at `N=10^12`, coefficient transport before or
after restriction to the closed overlap gives the same sparse `N_Q` support.
For observations `(0,1)` and `(1,2)`, the supports intersect at `(1)` and
their compatible union is exactly `(0,1,2)`. The calculation materializes no
ambient index. A deliberately changed overlap coefficient is rejected.

This closes the first interchange square, but only for the frozen indexed
schema. It is not advertised as generic sheaf descent, and sparse incidence
does not itself infer factor, branch, or proof semantics.

## 3. New theorem seed

The exact seed now has three compatible operations:

```text
homotopy fiber  ×  rectangular coefficient change  ×  closed restriction.
```

Promotion remains deferred until a real lazy carrier retains higher
coherence `H` and the law recurs in an independent analytic carrier.
