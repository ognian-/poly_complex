# Work 435 — Completed negative-cyclic trace

Status: complete. Date: 2026-08-30.

Taking the diagonal trace of the Work 434 bimodule bridge produces a literal
contraction between normalized Hochschild chains and polynomial differential
forms.  Two-sided `b` becomes the cyclic Hochschild boundary, curvature
insertion is preserved, the divided-difference vector restricts to `df`, and
the comparison homotopy descends exactly.

Connes `B` exposes a real distinction.  Standard factorial HKR intertwines it
with de Rham `d` in all 27 tests, whereas the ordered divided-difference
projection fails in nine of sixteen lower-form tests.  The unscaled top
convention also fails ten factorial-sensitive tests.  Thus the ordered
Koszul contraction is not silently promoted as the full mixed contraction.

With

```text
P = beta_f + u B,
J_0 = traced Koszul-bar inclusion,
S_n = P J_(n-1),
J_n = -h S_n,
```

for each of the six Jacobi top forms.  Both `df∧` and `d` vanish on these
forms in two variables.  Their first defect has Hochschild degree three,
already above the ordered projection, and every later defect rises by two
more degrees.  The homotopy induction therefore constructs all `J_n` without
requiring the failed lower-form transfer.

The report materializes levels zero through two for all six E6 Jacobi modes,
checks every mixed-complex law, all projected defects and coefficient
equations, and agreement of the pure-curvature sector with the trace of Work
434.  This earns a rank-six cycle map

```text
H_E6[[u]]
  -> completed normalized CC^-(Q[x,y],f),
```

where completion includes the product over Hochschild length.  It is not a
map into the ordinary uncompleted negative-cyclic direct sum, nor has its
source yet been identified with a categorical MF Chern character.  Extending
the section to the complete twisted de Rham complex requires a factorial-HKR
comparison or a gauge correcting the nine ordered lower-form defects.

```text
report  Coh_poly/work435-e6-completed-negative-cyclic-bridge/v1
digest  42eb8398ae9c71dec4aada564ff426bf877c55770354e3c20a77b534cf63a95e
```

> **Freeze evidence, not ontology.**
