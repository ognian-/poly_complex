# Work 323 — Hasse Jets and the Wild Boundary

Status: complete. Date: 2026-08-29.

Hasse derivatives recover local exponents without dividing by factorials:

```text
f(t+s)=sum_r D^[r]f(t) s^r.
```

For `t^p`, `D^[p]=1` even though `df=0`; for `t^p-t`, `D^[1]=-1` and
`D^[p]=1`.  The same check distinguishes local degrees `p+1` and `p` for
`t^(p+1)` and `t^(p+1)+t^p`.  It does **not** distinguish separability by
local order alone.

The finite-wild fixture is the sharp falsifier.  In characteristic `p`, at
zero,

```text
f=t^p(1+t),  e=p,  ord(df)=p,
ord_0 Disc=p,  p-cycle defect=p-1.
```

Thus derivative and discriminant measure the different exponent `delta=p`,
while permutation defect sees only `e-1`; their wild excess is one.
Artin–Schreier gives the complementary global control: `t^p-t` is finite
étale on `A1` with unit discriminant, but its compactification is totally
wild at infinity with

```text
e_infinity=p,  delta_infinity=2(p-1),  cycle defect=p-1.
```

Finally, Frobenius `t^p` is radicial: its discriminant and derivative are
zero, its relative cotangent module is generically nonzero, and there is no
classical `p`-sheet étale local system.  The precise separable replacement is
`ord(df)=delta`, `ord Disc=sum delta`, and `sum delta=2n-2`; equality with
`e-1` or cycle defect is the tame specialization, not the wild theorem.

```text
report  Coh_poly/work323-hasse-wild-ramification/v1
digest  bf96dd22d788f2fd8e4fdea81ed9982439e5c4f2574336715ece8410ef04f08c
source  72beba106200f78e5a4ac9e937e9acd8077ea6755d5cc3478723bef1d55d4f3e
```

**Freeze evidence, not ontology.**
