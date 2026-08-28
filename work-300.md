# Work 300 — Higher-Degree Cotangent and Discriminant

Status: complete. Date: 2026-08-28.

For `A=k[x] -> B=k[t]`, `x |-> t^n`, the relative conormal presentation is

```text
[ B --n t^(n-1)--> B dt ].
```

Over characteristic zero it is acyclic off `t=0`; for `n>1` its branch
fiber has `(H1,H0)=(k,k)`, with ramification order `n-1`.  This does **not**
make the total graph singular: `d(t^n-x)/dx=-1` in every characteristic.
When `char(k)` divides `n`, the relative derivative vanishes everywhere and
the map is inseparable.

The independently checked ordered-root calculation gives

```text
Disc_y(y^n-x)=(-1)^(n(n-1)/2+n-1) n^n x^(n-1),
root j |-> root j+1 mod n.
```

Thus discriminant order, ramification order, and cyclic factor permutation
agree on a common degree datum but remain different typed witnesses.
Reduction modulo a characteristic dividing `n` is deliberately retained as
a coefficient-nonreflection control.

```text
report  Coh_poly/work300-higher-power-cotangent-discriminant/v1
digest  50db0a0a66f6d8d7338698b99612fd88c0ce2444a1de1e78d81c6bbd450526e7
source  8886e39a02410db9830f59b91ef32671dd1cb973964c32215fbdaac77abbebf6
```
