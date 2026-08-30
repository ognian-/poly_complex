# Work 432 — The uncurved Koszul–bar bridge

Status: complete. Date: 2026-08-30.

For `A=Q[x,y]`, the diagonal Koszul resolution now has literal maps to and
from the normalized two-sided bar resolution.  Inclusion is the usual
antisymmetrizer:

```text
e_x       -> [x]
e_y       -> [y]
e_x∧e_y   -> [x|y]-[y|x].
```

The reverse map uses the ordered telescope

```text
a(x,y)-a(X,Y)=(x-X)D_x(a)+(y-Y)D_y(a).
```

It sends `[x|y]` to `e_x∧e_y` and `[y|x]` to zero, so its composite with the
antisymmetrizer is exactly the identity.  Degree-two coefficients are found
by exact division of the induced Koszul one-cycle by `x-X`; the accompanying
`y-Y` equation is checked independently.

A comparison homotopy is generated recursively on normalized bar generators
with the standard left bar contraction and then extended `A^e`-linearly.
The exact report checks arbitrary-monomial formulas on an adversarial window:
divided differences, both chain maps through bar degree three, the strict
Koszul retract, the homotopy equation through degree three, and bimodule
linearity all have zero failures.  This is an uncurved comparison; curvature,
completion, and categorical sourcing are not inferred.

```text
report  Coh_poly/work432-e6-koszul-bar-comparison/v1
digest  ac6da49371362043d37b89c4dcc661bd6e857a707dc29bce6b97b768c5f620d4
```

> **Freeze evidence, not ontology.**
