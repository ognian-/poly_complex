# Work 314 — Polynomial Branch Profiles

Status: complete. Date: 2026-08-29.

Six characteristic-zero covers were reconstructed from their relative
derivatives and discriminants.  At every critical point the local expansion
and cotangent multiplier give

```text
f(c+s)-f(c) = a s^e + ...,
f'(c+s)     = e a s^(e-1) + ...,
ord_c(f')   = e-1.
```

Grouping critical points by branch value gives the exact divisor law

```text
ord_b Disc_t(f(t)-x) = sum_(f(c)=b) (e_c-1).
```

The right side is also the defect `n-number_of_cycles` of local monodromy.
The Chebyshev and decomposable quartics are decisive controls: two distinct
critical points lie over one value, so its exponent and cycle defect are two,
not one.  The mixed quartic has a 3-cycle defect and a transposition defect at
different values.  None of these multiplicities chooses an ordered
permutation or a global monodromy group.

At infinity a degree-`n` polynomial has local degree `n`.  Adding that
`n-1` defect to the finite derivative divisor gives `2n-2`, already exposing
the exact boundary that the later global adapter must transport.

```text
report  Coh_poly/work314-polynomial-branch-profiles/v1
digest  e7ec8512c7122fd190da8bcb01d4f9fa73edc24e4ac1b348b7b161eb7d923dcc
source  0ea9d1c0720bac144aca73a9c142a6c97f6a02275a152f24dc2d1bb3de297c7f
```

**Freeze evidence, not ontology.**
