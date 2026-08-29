# Work 333 — Normalized Ramified Base Change

Status: complete. Date: 2026-08-29.

For the tame local pullback `t^e=s^m`, normalization has

```text
d=gcd(e,m) components,
residual local degree=e/d,
transition=M_e^m,
total defect=e-d.
```

The same integer `e-d` is independently carried by the normalized different,
`rank(M_e^m-I)`, branch-stalk rank loss, and total cone-angle excess. Total
cover degree remains `d(e/d)=e`. If `e` divides `m`, normalization completely
splits and removes the branch; the raw fiber product can still be singular.

The campaign verifies 144 power rows, 56 arbitrary-partition rows, and 288
successive pullbacks. Direct degree-`mk` base change agrees with normalization
after degrees `m` and `k`, both through gcd arithmetic and monodromy powering.
Naïve multiplication `m(e-1)` fails on more than one hundred rows.

The theorem is explicitly tame and normalized; no inseparable or wild
different base-change formula is inferred.

```text
report  Coh_poly/work333-normalized-curve-base-change/v1
digest  93a9bc9d2fe92bf26c5fb731acf2c780de91f297a3bc1b60bf7802fe478c4f9a
source  3edaae567256ab8d008f58911d6bce5961e5ecf7a8a566d2a2d240277cf6033a
```

**Freeze evidence, not ontology.**
