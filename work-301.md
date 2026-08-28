# Work 301 — The Parameterized Branch-Filled Disk

Status: complete. Date: 2026-08-28.

The source is the cone on an indexed `n`-gon.  With radial edges `r_i`,
boundary edges `e_i`, and faces `f_i`, its single uniform boundary law is

```text
partial f_i = r_i + e_i - r_(i+1).
```

Mapping every radial edge, boundary edge, and face to the corresponding cell
of a one-face disk is a chain map.  Telescoping proves

```text
partial(sum_i f_i)=sum_i e_i,
q_*(sum_i e_i)=n e,       q_*(sum_i f_i)=n F.
```

Hence the punctured boundary has `(H0,H1)=(Z,Z)`, the attached disk has
`(H0,H1,H2)=(Z,0,0)`, and its cellular degree is exactly `n`.  The identity
case `n=1` remains unbranched.  The construction is an indexed schema; the
bounded matrices are witnesses, not an invitation to materialize large
families.

```text
report  Coh_poly/work301-higher-power-branch-cell/v1
digest  b685156eb8b0866396a04b289bad84af3291bfbb434f6ab421e5ceec9fb81d75
source  fd965098741d6cc3a07ebea57ead3b8bb0de541db399a1c5fb6aecad098dd424
```
