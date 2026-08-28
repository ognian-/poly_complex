# Work 294 — A Coupled Trillion-Index Local System

Status: complete.

Date: 2026-08-28.

The symbolic lift is now genuinely coupled.  For `N=10^12` rank-`r` fibers,

```text
delta(v)_i     = v_(i+1)-v_i       (i<N-1),
delta(v)_(N-1) = M v_0-v_(N-1)     (the single seam).
```

This is represented by four schemas and zero ambient iterations.  Eliminating
the ordinary differences gives the symbolic normal form

```text
delta_M ~ I_(r(N-1)) direct-sum (M-I).
```

Therefore `rank(delta_M)=rN-dim ker(M-I)`, with `H0=ker(M-I)` and
`H1=coker(M-I)`.  Fifteen finite matrices (`N=1,...,5` for three holonomies)
independently match the law.

For swap holonomy the rank is `2*10^12-1` and `(H0,H1)=(1,1)`; the trivial
control gives `(2,2)`.  Sign holonomy is acyclic over `Q` but has integral
`H1=Z/2` and becomes `(1,1)` in characteristic two.  An uncoupled rank-two
family would instead have dimensions `(2N,2N)`, so the cross-index differential
is semantically decisive rather than decorative.

```text
report identifier  Coh_poly/work294-coupled-symbolic-local-system/v1
report digest      1a3fb006b3a410e5ea5bcc644d2b42e0b439c315abc954c1c1884f5a37b3acc4
source             d6fee8063e4757caaf2e31fb95879603c4081c5cd3336c29ca8b137e2f727631
```
