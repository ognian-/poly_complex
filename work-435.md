# Work 435 — Completed negative-cyclic trace

Status: complete. Date: 2026-08-30.

Taking the diagonal trace of the Work 434 bimodule bridge produces a literal
contraction between normalized Hochschild chains and polynomial differential
forms.  Two-sided `b` becomes the cyclic Hochschild boundary, curvature
insertion is preserved, the divided-difference vector restricts to `df`, and
the comparison homotopy descends exactly.

Both the ordered divided-difference projection and standard factorial HKR
intertwine Connes `B` with de Rham `d`; the latter passes all 27 factorial-HKR
tests.  The unscaled top convention fails ten factorial-sensitive tests.

With

```text
P = beta_f + u B,
Delta = df∧ + u d,
J_0 = traced Koszul-bar inclusion,
S_n = P J_(n-1) - J_(n-1) Delta,
J_n = -h S_n,
```

the first projected defect vanishes on all sixteen tested form generators.
Every later defect lies above Hochschild degree two, so its projection
vanishes by degree.  The homotopy induction therefore constructs every
coefficient of the full twisted-form comparison.

The report materializes levels zero through two for all six E6 Jacobi modes,
checks every mixed-complex law, all projected defects and coefficient
equations, and agreement of the pure-curvature sector with the trace of Work
434.  Together with the first-transfer test on degrees zero through two, this
earns a chain map

```text
(Omega_Q[x,y][[u]], df∧+u d)
  -> completed normalized CC^-(Q[x,y],f),
```

where completion includes the product over Hochschild length.  It is not a
map into the ordinary uncompleted negative-cyclic direct sum, nor has its
source yet been identified with a categorical MF Chern character.

An additive Work 437 check corrected an earlier report comparison in which
empty `u`-coefficients were retained on the source side and omitted on the
target side; the apparent nine failures were representational zeros, not
mathematical residuals.

```text
report  Coh_poly/work435-e6-completed-negative-cyclic-bridge/v1
digest  902d0cdb34a9d620827f217e87a1e2e1fbe210c8cff502c6a9a0510666ddc72a
```

> **Freeze evidence, not ontology.**
