# Work 977 — the residual Segal algebra receives a formal spine

Status: complete. Date: 2026-09-03.

The finite algebraic interface is formalized in
[ResidualSegalFibration.lean](env-lean/EnvLean/ResidualSegalFibration.lean).
The warning-as-error compiler audit is
[apoly/residual_segal_formal.py](apoly/residual_segal_formal.py), with frozen
receipt in
[evidence/residual-Segal-formal-v1.json](evidence/residual-Segal-formal-v1.json).

## Formalized scope

Forty-nine Lean 4.33.0 theorems in ten groups establish the campaign's stable
finite spine:

- effective plus residual reconstructs the total, and residuals telescope
  through nested observers;
- the scalar Schur complement is a projected residual energy, while the
  elementary harmonic extension has a positive square completion;
- independent inner and outer product-chart steps commute, the chart is
  injective, and a collar point is genuinely transverse to its image;
- a binary semantic section is horizontal exactly when its operation is
  associative, with NAND as a finite curved control;
- attachment, internal `N`, Cech, and refinement increments commute without
  becoming the same degree; total degree is explicitly non-injective;
- the cyclotomic relation gives the required cubic phase law but does not
  collapse those axes;
- pointwise additive operators commute with finite reindexing and the
  division-free norm sum, while characteristic two blocks Reynolds halving;
- the Vandermonde is alternating and its square is symmetric ramification
  data;
- path weights and actions obey exact gluing, with a scoped two-step
  contraction; and
- formal shadow, sourced theorem, open conjecture, and heuristic visibility
  remain distinct proof authorities.

The file contains no `sorry`, `axiom`, or `admit`, and compiles with warnings
as errors.

## Deliberate boundary

This is not a Lean formalization of the all-arity recursive syntax proof,
analytic limits, perfectoid or solid effectivity, nonabelian descent, or the
source categorical Kähler conjectures. Work 978 will publish those boundaries
alongside the positive theorem rather than hiding them behind the formal
shadow.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
