# Work 440 — Transport detects a finite connection-form correction

Status: complete. Date: 2026-08-30.

The factorial-HKR gauge is not horizontal for the family Moser field

```text
W=-(y^2/3) partial_x+(lambda*x*y/6) partial_y.
```

If `F=id-(u/2) partial_x partial_y(-) dxdy`, direct conjugation gives

```text
nabla_factorial = F nabla_ordered F^-1
                  = nabla_ordered + A_lambda,

A_lambda(a) = (u/12)
  [4y partial_x^2 a
   -lambda(y partial_y^2 a+partial_y a)] dxdy
```

on functions, and `A_lambda=0` on positive-degree forms.  All 192 tests at
`lambda=0,1,2` match this formula.  It is genuinely nonzero in 36 cases, so
the normalization adapter is not merely a static change of coordinates.
At the Fermat fibre the correction commutes with the twisted differential in
all 64 tests.

Crucially, `A_lambda` vanishes on every top form.  The rank-six completed
summand, its residue pairing, and the Work 414 polarization therefore see no
connection change.  Work 424's strict localized bar-Moser connection still
folds to Gauss--Manin through its Cartan filler; in the factorial chart the
only extra datum is the explicit finite `A_lambda` above.

Coxeter transport is equally clean on this summand.  In the monomial/Fourier
chart the six modes carry powers of a primitive twelfth root

```text
(7,10,1,11,2,5) mod 12,
```

with individual orders `(12,6,12,12,6,12)`.  Every one of the six nonzero
residue pairings joins reciprocal modes, so the form is invariant.  The
factorial gauge is identity on these modes, and the polarization is a
spectral polynomial in `M+M^-1`; hence both commute with the order-twelve
action on the completed split image.

This constructs transport on the rank-six completed summand, not a slotwise
Coxeter action on the entire completed bar carrier.  Naturality of the
missing categorical Morita/Chern source remains open as well.

```text
report  Coh_poly/work440-e6-completed-transport-naturality/v1
digest  c7b5c3a03df8dfc74e7ec236c73374c9784074ccb99174741f53158813d18db9
```

> **Freeze evidence, not ontology.**
