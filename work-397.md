# Work 397 — Formal E6 Coordinate Flow

Status: complete. Date: 2026-08-30.

The Work-396 Moser ODE is now integrated coefficientwise.  For every requested
parameter order, a finite recurrence constructs polynomial coordinate jets

```text
Phi_t(x,y)=(X(t,x,y),Y(t,x,y)),
Phi_0=id,
partial_t Phi_t=V_t(Phi_t).
```

Through order twelve, every ODE coefficient and every coefficient of

```text
f_t(Phi_t(x,y))=x^3+y^4
```

is exact.  This bounded table witnesses an all-order recurrence; it is not the
definition of the formal flow.

A coefficientwise inverse `Psi_t` satisfies both

```text
Phi_t o Psi_t=id,
Psi_t o Phi_t=id
```

through order nine.  Transition maps

```text
T_(a,b)=Phi_b o Psi_a
```

satisfy three exact cocycle panels `T_(b,c) T_(a,b)=T_(a,c)`.

The nonuniqueness found in Work 396 is geometrically real.  The `C=0` and
`C=1` syzygy gauges integrate to unequal coordinate jets, while both pull
`f_t` back to `f_0`.  They differ by motion internal to the level sets, not by
the represented potential.

The result is an all-order formal coordinate automorphism.  No convergence or
common analytic neighborhood is claimed before Work 398.

```text
report  Coh_poly/work397-e6-coordinate-flow/v1
digest  e964cc134a3706ceee00116fa17da3b9b2c851350d004cda86d48c37eb41038a
source  8a63f23a2c558368c7d1d647afa3b8ab4989029d08ae676350ffb18b034e8c66
```

> **Freeze evidence, not ontology.**
