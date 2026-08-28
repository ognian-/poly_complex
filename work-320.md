# Work 320 — Global Branch Profiles, Periods, and Riemann–Hurwitz

Status: complete. Date: 2026-08-29.

The local carriers now meet through explicit adapters.  At each finite branch
value,

```text
sum ord_c(f')
 = ord_b Disc_t(f(t)-x)
 = n-number_of_cycles(M_b)
 = rank(P_b-I)
 = nearby-rank minus branch-stalk-rank.
```

The cycle attachment has the same defect and still maps to the target disk
with total degree `n`.  At infinity the monodromy is one `n`-cycle, so its
defect is `n-1`.  Adding it to the finite discriminant/derivative degree
`n-1` yields `2n-2` and hence

```text
-2 = -2n + sum_(p in P1)(e_p-1).
```

Degree is independently recovered by the normalized large-boundary period

```text
(2*pi*i)^-1 integral f'(t)/f(t) dt
 = sum finite zero multiplicities
 = n,
```

with residue `-n` at infinity and integral cellular degree `n`.  For four of
the six covers, `f'/f dt` is visibly not a constant multiple of `dt/t`; the
period, rather than coefficient equality, is the valid bridge.  The
colliding value retains two local degree-two points throughout.

```text
report  Coh_poly/work320-global-branch-period-transport/v1
digest  11348f812d499b0ce248325634a6d307d8873bcf95263faf6f1f5424112ec4ce
source  42f3084102e03ba6fb896e4f678619afe24f9e15f7bbe289f526df9c4459656a
```

**Freeze evidence, not ontology.**
