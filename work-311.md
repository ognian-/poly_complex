# Work 311 — Higher-Power Degree–Ramification–Monodromy Theorem

Status: complete. Date: 2026-08-28.

The tournament winner is promoted for every `n>=1` in characteristic zero,
with integral cellular and complex analytic clauses kept typed separately.
For `q_n:t |-> t^n`, one common degree datum now travels through exact maps:

```text
relative differential       n t^(n-1)
ramification order          n-1
discriminant                (-1)^... n^n x^(n-1)
cellular and dlog degree    n
root/factor monodromy       P_n
polygon incidence           P_n-I
symbolic rank at N          nN-1
augmentation determinant    (-1)^(n-1)n.
```

The coned `n`-gon fills its boundary generator; nearby cyclic data has
`(ker,coker)=(k,k)`; log winding reduces modulo `n`; and the trillion-index
system reduces to one seam.  Composition is exact at the full two-constraint
level: determinant, dlog/cellular degree, mixed-radix monodromy, and
`ab-1=(b-1)+b(a-1)` all agree.

Twenty-one typed proof steps passed and ten mutations failed.  The theorem
does not identify its carriers, globalize bounded stalk data, invent an ETP
cell, or extend the characteristic-zero de Rham/Fourier statements across
wild characteristic.  There, repeated factors, nonsemisimplicity, and the
ordinary/Hasse jet split remain visible controls.

```text
theorem  higher-power-degree-ramification-monodromy/v1
theorem digest  1921f989093a73bc187159c1a1d59652a4ee906e295f27f33fc7d3497f140012
report   Coh_poly/work311-higher-power-degree-ramification-monodromy-theorem/v1
digest   872beaf629186d61cd337d90507bf0ce0ef42c7b7bd52ea9f06e42454413b1ab
source   6d539e97364f53a85916001226ed5e5b0d5963eac4ce70de7dd5200fa1da7963
```
