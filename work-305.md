# Work 305 — Composition as a Two-Constraint Tower

Status: complete. Date: 2026-08-28.

For `t -> u=t^b -> x=u^a`, retain both constraints.  Relative to `k[x]`,
their conormal matrix (constraint rows, `(dt,du)` columns) is

```text
[ -b t^(b-1)      1 ]
[       0     -a u^(a-1) ].
```

Its determinant specializes to `ab t^(ab-1)`, exactly the direct relative
differential after eliminating `u`.  The monic constraints are a regular
sequence, including in wild characteristic; regular embedding and étaleness
are therefore cleanly separated.  At a nonidentity branch the matrix has rank
one and `(H1,H0)=(k,k)`.

Four independent composition witnesses agree:

```text
dlog degree = cellular degree = determinant coefficient = ab,
ab-1 = (b-1)+b(a-1).
```

On sheets, flatten `(outer j, inner i)` as `j+a i`: one base loop increments
`j` and carries into `i`, producing one `ab`-cycle.  It is not naively
`P_a tensor P_b`.

```text
report  Coh_poly/work305-higher-power-tower/v1
digest  9548f1f48d15e76a93298694d5af737e425b92d84af25b1d210302afa6c18c69
source  fc4f079d306771184564695233bb79f1526624425d754dc951c7eed099659c49
```
