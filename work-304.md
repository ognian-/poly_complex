# Work 304 — EML, Root, and Factor Continuation

Status: complete. Date: 2026-08-28.

On a chosen germ, the root macro

```text
r_n(x)=exp(Log(x)/n)
```

is elementary and therefore EML-decodable.  Continuing around winding `w`
adds `2 pi i w` to `Log`, changes the EML gate's normalized log cocycle by
`-w`, and acts on roots by `P_n^(w mod n)`.  The same cyclic permutation acts
on the occurrence-ordered factors

```text
y^n-x = product_j (y-zeta_n^j r_n(x)).
```

A source loop of winding `s` maps to base winding `ns`, so its lifted root
sheet closes.  The discriminant winds `(n-1)w` times, but this symmetric
shadow does not retain ordered factor motion.  Five typed squares commute on
78 `(n,w)` fixtures.  Principal values, unordered factors, a trivial cover,
and modular scalar reduction each intentionally fail to reflect some part of
the integral continuation datum.

```text
report  Coh_poly/work304-higher-power-continuation/v1
digest  aebe43892a7061b7927f9aa33969a61b3ebb3a6e4a64c95dc21f2c5c1526a8ad
source  e3d51ab6c55303a79b8bcd23d07b249ec6fc6a0d579ed35947705c97aa56c1e9
```
