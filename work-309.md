# Work 309 — Cyclotomic/Fourier Monodromy

Status: complete. Date: 2026-08-28.

Over characteristic zero, the regular cyclic carrier decomposes by

```text
z^n-1 = product_(d|n) Phi_d(z),
F^(-1) P_n F = diag(1,zeta_n,...,zeta_n^(n-1)).
```

Only `Phi_1=z-1` contributes to `ker/coker(P_n-I)`.  On the complementary
augmentation sector,

```text
det(P_n-I)=(-1)^(n-1)n,
|Disc(y^n-1)|=|det(P_n-I)|^n=n^n.
```

This connects the unique twisted-homology sector, cyclic monodromy, degree,
and polynomial discriminant without identifying them.  In characteristic
`p`, write `n=p^s m`; then

```text
z^n-1=(z^m-1)^(p^s).
```

For `s>0` the invariant line enters augmentation and the generalized
eigenblock at `1` has length `p^s`: ordinary homology ranks stay `(1,1)` even
as semisimplicity fails.

The plain factor certificate is exact.  Four frozen factor/ETP proof
signatures were inspected and none accepts the combined factor–Fourier
boundary.  No proof meaning was invented; the reopening target is
`missing/cyclotomic-spectral-proof-cell/v1`.

```text
report  Coh_poly/work309-higher-power-cyclotomic/v1
digest  9e684761e3e9a52a95ee37ae0eaa21b2b0342137e033c94fc526949797dad109
source  958408ad6e97ebd25fb121678c4e7394a4439689251dc24b71608635c50f8003
```
