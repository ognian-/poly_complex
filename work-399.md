# Work 399 — Coordinate Pullback of the Twisted Complex

Status: complete. Date: 2026-08-30.

The analytic coordinate germ now acts on the entire relative form complex,
not only on its potential.  Pullback by `Psi_t` satisfies

```text
Psi_t^* d = d Psi_t^*,
Psi_t^*(df_0 wedge -) = df_t wedge Psi_t^*,
Psi_t^* D_(0,u) = D_(t,u) Psi_t^*.
```

These equations were reconstructed on a polynomial form basis through formal
order nine.  The map uses the full cotangent matrix and sends

```text
dX wedge dY = det(D Psi_t) dx wedge dy,

det(D Psi_t)=(1-t^2*x/3) S^(-3/4).
```

The determinant expansion agrees with the closed formula through order twelve
and preserves orientation at the basepoint.  The forward and inverse
coordinate maps also have mutually inverse cotangent matrices through order
eight, so this is a literal relative twisted-de-Rham chain isomorphism.

The qualifier “relative” matters: `d` differentiates `x,y`, not the parameter
`t`.  Adding `dt` introduces the Gauss–Manin connection and is not silently
covered by this naturality statement.  Likewise, the residue volume factor is
not yet interpreted as a Euclidean metric isometry.

```text
report  Coh_poly/work399-coordinate-twisted-pullback/v1
digest  39539e4b279a866c590118b688127f26ea81ac60dae0b56b9f06e2b9ee3919c1
source  9452ae9c9e78adafa2f0b61c010c8064259ec251b04ded62b51e4ec3e5c9ac6e
```

> **Freeze evidence, not ontology.**
