# Work 385 — Homological-Perturbation Twisted Reduction

Status: complete. Date: 2026-08-29.

The primary perturbation is now literal:

```text
A = lambda d(x^2 y^2) wedge + u d,
p_A = p (1+A h)^(-1).
```

Three HPL panels—two gauges of diagonal `E6` and an independent `u`-only
`D4` control—satisfy the corrected projection and retract identities through
declared total formal order four.  Thirty generating boundaries of
`df_lambda wedge+u d` reduce to zero through order five.

As predicted, the transferred differential on Jacobian top forms is exactly
zero: both pieces of `A` annihilate top forms.  This is not an empty result.
The corrected projection contains nonzero deformation, de Rham, and mixed
coefficients.  Among the frozen order-six reductions are

```text
x^2       = -(2/3) lambda x y^2,
y^4       = -(1/4) u + mixed terms,
x^2 y^2   =  (1/6) lambda u x + mixed terms,
x^4 y^4   =  (1/6) u^2 x + mixed terms.
```

These are the local Brieskorn-lattice integration-by-parts relations.  The
mixed coefficients are the first locally materialized information coupling a
non-diagonal deformation to the `u` direction.

Forty-five corrected projections agree between the `x`-first and `y`-first
contractions even though their base homotopies differ.  Thus this bounded
semantic reduction is gauge-independent while its witnesses remain
gauge-labelled.

Finite tables are not called a completion.  The all-order bivariate Neumann
recurrence is retained as a symbolic schema, with no analytic convergence
claim.

```text
report  Coh_poly/work385-hpl-twisted-reduction/v1
digest  74f636f62736f0cce7961f94df6628ed6eaf0c11ab2ebfc80696e45e4cba5aa0
source  7ae78f7694646c20a70e30b7457d3030ff0fa8e444f0c4b496764fdcee9ed45e
```

> **Freeze evidence, not ontology.**
