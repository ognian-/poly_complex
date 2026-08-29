# Work 364 — Jacobian Determinants as Poly Occurrence Folds

Status: complete. Date: 2026-08-29.

The original poly-complex operation has acquired a new intrinsic role. Each
Jacobian determinant is represented literally as

```text
sum over permutations (orientation sign) * product of addressed entries.
```

Ten two- and three-dimensional panels fold exactly. Five contain leading
cancellation, including one identically zero determinant. Consequently,

```text
valuation(det J) != minimum valuation of a determinant term
```

in general. The signed occurrence carrier sees the cancellation before the
fold; a flat determinant cannot reconstruct it afterwards.

Nine nonzero determinants transform by the correct unit under unimodular
equation/variable changes. Four complete-intersection Jacobian folds recover
their coefficients and orders, and six block folds verify determinant
multiplicativity while retaining factor addresses.

This is a substantial strengthening of the main poly line: its face-sum is a
native carrier for Jacobian orientation, cancellation, systems of equations,
and factorization—not just expanded polynomial arithmetic.

```text
report  Coh_poly/work364-jacobian-occurrence-fold/v1
digest  4a7617d145b09bf4947adc9dfdb141174c6d282463bbb3324c0e87dae75f9455
source  38808e2d6cb62542aa9dcdd5d3b20fce8275be0d46d7c1df61530fb5d8573203
```

> **Freeze evidence, not ontology.**
