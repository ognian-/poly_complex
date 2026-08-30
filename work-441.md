# Work 441 — The bridge survives falsifiers without becoming canonical

Status: complete. Date: 2026-08-30.

Reversing the coordinate order changes the finite analytic gauge exactly as
orientation predicts:

```text
F_x = id-(u/2) partial_x partial_y(-) dxdy,
F_y = id+(u/2) partial_x partial_y(-) dxdy = F_x^-1.
```

Both formulas hold on all 64 monomial forms, and all 64 inverse-composition
tests close.  This does not make the corrected completed sections canonical.
For the input `xy`, the two sections agree through total perturbation weight
one but differ at weight two by 26 bar terms.  Factorial HKR kills the entire
difference.  Thus coordinate order changes the representative inside the
completed HKR kernel even after its visible finite gauge has been removed.
A contraction of that kernel would be needed to compare the sections by an
internal homotopy.

The construction is not peculiar to E6.  Replacing the potential by

```text
x^3+y^2
```

gives the rank-two A2 Jacobian sector.  All eight literal comparison
equations through depth two close, all 64 factorial-gauge tests recover the
same universal `F_x`, and the top pairing has rank two and determinant
`-1/36`.  The first-order checks plus the unchanged bar-degree argument give
the same all-order completion mechanism.  What depends on the singularity is
the divided-difference curvature and semantic rank, not the factorial gauge.

Two ETP cells are admitted with exact typed boundaries: one certifies the
mutual gauge inverse from `N^2=0`, and one records the Work 438 mixed-square
filler.  They add proof provenance and create no new internal bar filler.

The safe-real EML presentation jet also gains a precise transport port.
Work 415's coordinate tangent

```text
V_0=+(y^2/3) partial_x
```

is exactly the inverse of the special-fibre Moser field `W_0` in all 16
monomial tests.  Its factorial connection correction is correspondingly
`-A_0`.  This attaches the guarded macro `z=exp(log(S)/4)` to the completed
transport geometry at presentation-jet level.  It is not an EML-to-bar chain
map and supplies neither complex branches nor a `LogLift`.

```text
report  Coh_poly/work441-completed-bridge-falsifiers/v1
digest  6ba8e8db743f7522d66b9f24935edc1b021f96a78d975dc316acafae1b132575
```

> **Freeze evidence, not ontology.**
