# Work 307 — A Trillion-Index Cyclic Local System

Status: complete. Date: 2026-08-28.

On `N=10^12` indexed vertices with fiber `V=k^n`, use ordinary differences
along the path and put all holonomy on one seam:

```text
delta_i(v)=v_(i+1)-v_i,
delta_(N-1)(v)=P_n v_0-v_(N-1).
```

Symbolic elimination, without iterating the base, gives

```text
delta_P ~ I_(n(N-1)) direct-sum (P-I).
```

For the regular `n`-cycle, `rank(P_n-I)=n-1`; hence

```text
rank(delta_P)=nN-1,       (dim H0,dim H1)=(1,1).
```

A permutation with `c` cycles instead gives rank `nN-c` and homology `(c,c)`.
This covers the identity and disconnected controls.  The regular-cycle rank
law survives modulo every tested prime, while semisimplicity fails precisely
when the characteristic divides `n`.  Four schemas describe the trillion
instances; none were materialized.

```text
report  Coh_poly/work307-higher-power-symbolic-local-system/v1
digest  c11ae847d41132d21d1e6f98b2a6273c32a012f2d7e34f88ee65ec8322ec175c
source  d87183659795050212d31647ff5d605044f63374b79a857d843018fea04b882a
```
