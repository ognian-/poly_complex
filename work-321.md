# Work 321 — Polynomial Cover Composition and Wreath Monodromy

Status: complete. Date: 2026-08-29.

Four decomposable covers now retain their intermediate coordinate `u`.  The
two constraint rows

```text
u-g(t)=0,  x-h(u)=0,
[ -g'(t)   1 ]
[    0    -h'(u) ]
```

have determinant `g'(t)h'(u)`, which becomes the direct derivative only after
eliminating `u`.  Locally and globally,

```text
e_(h o g)-1 = (e_g-1)+e_g(e_h-1),
mn-1 = (n-1)+n(m-1).
```

The discriminant also factors by stages, including the leading-unit
correction.  Branch divisors obey `B_(h o g)=h_*B_g+n B_h`, with contributions
added when their images collide.  This explains the exponent three of `t^4`
at zero and the separate `(1,2)` exponents of the two quartic controls.

Monodromy preserves an explicit imprimitive block system.  The power-four
group is a proper `C4` subgroup of `S2 wr S2`; both quartic controls realize
the full order-eight wreath group.  A new degree-six fixture

```text
g=t^3-3t,  h=u^2+u
```

has branch cycle types transposition, transposition, triple transposition,
and a 6-cycle at infinity.  It generates the full `S3 wr S2` of order 72.
The naive tensor of two swaps fails even for `t^4`: it has order two, while
the required mixed-radix action is a four-cycle.  Cubic prime degree and an
exact coefficient contradiction for `t^4+t^3` remain indecomposable controls.

```text
report  Coh_poly/work321-polynomial-cover-composition/v1
digest  979c8dccea149fadc7153fe6231cfb9f5f036f2ecc5d76f62280a522f0512902
source  5c1f68ef265ca9150539bb2631523c6eb636d3ad8eeac2b0061e5e0550dedc85
```

**Freeze evidence, not ontology.**
