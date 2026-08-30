# Work 422 — The Matrix-Factorized Diagonal Opens the MF Port

Status: complete. Date: 2026-08-30.

The selected residue-field factorization has only a rank-one unary trace, but
the categorical source need not be unary.  Work 422 constructs the stabilized
diagonal over the left and right E6 coordinate rings.  Its Koszul data are

```text
x-X,   x^2+xX+X^2,
y-Y,   y^3+y^2Y+yY^2+Y^3.
```

The resulting four-by-four odd matrix satisfies exactly

```text
delta_Delta^2
  =(x^3+y^4-X^3-Y^4) Id.
```

After restricting to the diagonal, the difference entries vanish but the
divided differences become

```text
3*x^2, 4*y^3.
```

Their Koszul quotient is

```text
Q[x,y]/(3*x^2,4*y^3)
  = <1,y,y^2,x,xy,xy^2>,
```

with dimension six and residue determinant `-1/2985984`.  Thus the
matrix-factorized identity kernel carries the complete rank-six categorical
trace port that one-object unary boundary--bulk could not see.

Two arrows remain genuinely open.  No explicit Morita chain map from
`Hochschild(End(K))` to the diagonal kernel has been constructed, and no
diagonal-kernel-to-normalized-bar HKR map is yet literal.  The result supplies
the correct categorical identity carrier without promoting those maps by
theorem name alone.

```text
report  Coh_poly/work422-e6-matrix-factorized-diagonal/v1
digest  20aecc6dbea793a0f3ea6dba43263479c4cacccd00a636e9ab5de67f49df15fb
```

> **Freeze evidence, not ontology.**
