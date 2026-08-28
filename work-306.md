# Work 306 — AD, Occurrence Folds, and Branch Jets

Status: complete. Date: 2026-08-28.

Factoring `t^n` as an `n`-fold copy followed by an `n`-ary product reveals
the fold explicitly.  Each occurrence contributes `t^(n-1)`; reverse mode
sums the `n` cotangents and forward mode copies the tangent, both yielding

```text
D(t^n)=n t^(n-1).
```

On the puncture the relative condition number is `n`; the inverse derivative
has pole order `n-1`.  At the branch, the cotangent fiber only says “ramified”
for every `n>1`.  The first function jet that recovers the degree is order
`n`, where the ordinary derivative is `n!` in characteristic zero.

The characteristic control revealed a sharper boundary: ordinary branch
jets lose the degree signal whenever `p<=n`, even if `p` does not divide `n`;
the first derivative is globally zero only when `p|n`.  Hasse derivatives
repair this exactly:

```text
D^[r](t^n)=binomial(n,r)t^(n-r),   D^[n](t^n)(0)=1.
```

This Hasse-jet route is retained as a promising reopening, without replacing
the cotangent or AD carriers.

```text
report  Coh_poly/work306-higher-power-ad-jets/v1
digest  fc718b1b3a604b0e6c8536e9ef350a1fa5678c000d8d076a7c8b10f232a9bf00
source  fd4c2f0e036d08e5cc24a1e2b9ed8da1eb5ad27bc96c60e7523777ac3503e82e
```
