# Work 433 — Curvature crosses the diagonal bridge

Status: complete. Date: 2026-08-30.

Alternating insertion `beta_f` of `f=x^3+y^4` in the normalized two-sided
bar resolution satisfies the literal curved identity

```text
(b+beta_f)^2=f_left-f_right.
```

Across the Work 432 divided-difference projection, `beta_f` transfers on all
four Koszul generators to wedge multiplication by

```text
(x^2+xX+X^2)e_x + (y^3+y^2Y+yY^2+Y^3)e_y.
```

Together with contraction by `(x-X,y-Y)`, this gives a curved Koszul operator
whose square is the same potential difference.  Hodge complementation of the
four exterior generators, with signs `(1,1,-1,-1)`, conjugates it exactly to
the four-by-four matrix-factorized diagonal from Work 422.  Thus the existing
MF port and the new Koszul--bar bridge are not merely rank-adjacent: they are
literal dual presentations of the same curved diagonal.

The leading comparison is not already curved.  Its four defects contain
`(9,12,10,12)` terms.  Applying the explicit Work 432 comparison homotopy
produces corrections with `(5,11,9,20)` terms, and all four order-one
perturbed chain equations close exactly.  This earns the first curved bridge
layer but not an all-order completion.

```text
report  Coh_poly/work433-e6-curved-koszul-bar-transfer/v1
digest  ba3fc3180e2c38435a858aa89f04953dc08bdda37bba37166b9e909667cd612d
```

> **Freeze evidence, not ontology.**
