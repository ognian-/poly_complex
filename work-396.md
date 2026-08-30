# Work 396 — Exact E6 Moser Vector Field

Status: complete. Date: 2026-08-30.

For

```text
f_t=x^3+y^4+t*x^2*y^2,
U=1-t^2*x/3,
```

the exact syzygy is

```text
U*partial_t(f_t)
  = (y^2/3)*partial_x(f_t) - (t*x*y/6)*partial_y(f_t).
```

Therefore the local rational vector field

```text
V_t = -(y^2/(3U))*partial_x + (t*x*y/(6U))*partial_y
```

satisfies the Moser equation

```text
partial_t(f_t)+V_t(f_t)=0
```

identically.  It fixes the origin, has zero linearization there, and its only
displayed denominator is a unit in the local ring.  Work 396 constructs the
derivation; it does not yet claim that its time-dependent flow has been
integrated.

The syzygy is not unique.  Adding `(C*f_y,-C*f_x)` to its two numerators gives
five tested distinct exact gauges.  They act identically on `f_t`, but their
flows are not declared equal: tangent motion along level sets may survive.

The controls separate the phenomenon sharply.  The triangular coordinate twin
has the polynomial field `-y^2 partial_x`.  For the modal quartic, `x^2y^2`
survives in `Q[x,y]/(x^3,y^3)` and the discriminant `t^2-4` remains.  The
nonisolated and characteristic-2/3 routes are rejected before a finite or
rational construction is attempted.

```text
report  Coh_poly/work396-e6-moser-vector-field/v1
digest  3eb3b4e86916ee0832d1b4e80f1fa49003043a0c91ace3a332cb953e42daf0f9
source  f3ca1863af08f01bd7a23bcdc85490d4f5d91b753b919bce9f8873e3de3d4ce6
```

> **Freeze evidence, not ontology.**
