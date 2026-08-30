# Work 437 — Full factorial HKR and the finite gauge

Status: complete. Date: 2026-08-30.

Standard factorial HKR is now checked as a strict map on the complete
curved-negative-cyclic bar carrier:

```text
HKR b = 0,
HKR beta_f = df∧ HKR,
HKR B = d HKR.
```

The report checks 363 normalized monomial chains through bar degree four.
Only input degrees zero, one, and two can contribute differential forms in
two variables, so HKR is continuous on the infinite bar-length product.

Composing this projection with the Work 435 completed ordered section reveals
a finite discrepancy rather than an infinite one:

```text
F(a) = a - (u/2) partial_x partial_y(a) dx∧dy,
F = identity on positive-degree forms.
```

All 64 monomial/form tests match this formula.  The correction maps functions
to top forms and vanishes there, hence its square is zero.  Therefore
`F^{-1}` changes only the sign of that correction.  Precomposing the completed
section by `F^{-1}` produces a strict factorial-HKR right inverse on the full
twisted complex.  All six Jacobi top modes are unchanged.

This work also records an additive correction to Work 435: nine reported
ordered-transfer failures were empty `u`-coefficients represented on only one
side of a dictionary comparison.  Separate curvature and Connes equations
have zero actual failures; the completed section is valid for all forms, not
only the top sector.

The result is a full split analytic comparison.  Contractibility of the
completed HKR kernel, a local proof of quasi-isomorphism, and the categorical
MF source remain separate assertions.

```text
report  Coh_poly/work437-e6-factorial-hkr-gauge/v1
digest  719d87a896db105e77fe2bcb8948fa2eebd04b9728443f9f841ccc91e9097d24
```

> **Freeze evidence, not ontology.**
