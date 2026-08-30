# Work 395 — Moser–Fold Discovery Charter

Status: complete. Date: 2026-08-30.

The campaign asks whether Theory 25's formal Gauss–Manin gauge is induced by
an actual coordinate flow and whether the strong Koszul/HPL contraction is
natural for that flow.  Six outcomes compete: analytic right-equivalence,
formal-only equivalence, contact equivalence, a nontrivial orthogonal gauge,
an equivariant fold, or a localized obstruction.  None is preselected.

The primary seed is already exact:

```text
f_t = x^3+y^4+t*x^2*y^2,

(1-t^2*x/3)*x^2*y^2
  = (y^2/3)*partial_x(f_t) - (t*x*y/6)*partial_y(f_t).
```

The prefactor has constant term one, so the deformation tangent has a formal
and local-analytic Jacobian-ideal expression.  This is only an input to the
Moser equation; Work 395 does not infer an integrated flow from it.

Works 395–406 freeze eight controls, sixteen coverage criteria of total weight
124, fifteen stopping rules, and a required clean reconstruction.  The modal
quartic, D4, nonisolated, ramified-map, and bad-characteristic controls prevent
the E6 identity from becoming a universal coordinate claim.

The target is not merely another coordinate calculation.  A successful
campaign must compare the coordinate pullback with the HPL gauge, build or
obstruct an equivariant fold square, and track residue metric, volume,
ramification, thimbles, factorization, constraint, EML, and ETP interfaces.

```text
report  Coh_poly/work395-moser-fold-charter/v1
digest  800bc86eb438a2d643c9ed9a5970024dd0b568e6960d6469a40db0d1135139a9
source  abce694e300a6b5dcdd1a44f354df439d3a1b36aab77140216eff4cbf83c13e5
```

> **Freeze evidence, not ontology.**
