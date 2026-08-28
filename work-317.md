# Work 317 — A Finite Cut-Base Local-System Model

Status: complete. Date: 2026-08-29.

Each charged cover now has a finite, explicitly cut base diagram.  Its regular
chamber carries `Q^n`; crossing seam `i` applies `P_i`.  A branch value with
`c(P_i)` cycles carries `Q^c`, and specialization is the cycle-indicator map

```text
eta_i : Q^c -> Q^n,       P_i eta_i = eta_i.
```

The cycle-sum map coequalizes the seam and the normalized cycle average
retracts `eta_i`.  Consequently branch stalk rank, invariant dimension,
coinvariant dimension, and cycle count agree through explicit maps.  All
identity, composition, seam gluing, specialization gluing, and product
holonomy checks pass.

The colliding Chebyshev value has branch rank two—not one—while its other
finite branch has rank three.  A disconnected tuple has a two-dimensional
joint invariant space and two sheet orbits even though every local diagram
still glues.  Thus global connectedness is an intersection/joint-orbit fact,
not a local stalk label.

This is deliberately a finite exit-path-shaped restriction/gluing model, not
a general constructible-sheaf theorem.  Its normalized splittings are also
marked characteristic-zero data.

```text
report  Coh_poly/work317-finite-cut-base-local-system/v1
digest  e3002be1feb782f5fe060043a8921b1a79266abff9fd037926b8b8ea56ca3cef
source  15a654fe5f2749a02a3163545ee2ae9a77df73b72bfb013a8c7435ca97516357
```

**Freeze evidence, not ontology.**
