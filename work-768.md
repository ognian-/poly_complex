# Work 768 — Intrinsic ramification and the divisor gate

Status: complete. Date: 2026-09-02.

[apoly/ramification_discriminant.py](apoly/ramification_discriminant.py)
tests which part of Jacobian rank loss survives coordinate changes and when it
really defines a divisor. Evidence is frozen in
[evidence/ramification-discriminant-v1.json](evidence/ramification-discriminant-v1.json).

## The intrinsic carrier

For an equidimensional map, the Jacobian determinant is not intrinsically a
scalar. It is a section of the determinant line

\[
\det(TY)\otimes \det(TX)^{\vee}.
\]

Twenty exact frame-change panels verify its covariance by the product of the
two frame determinants, while its zero locus remains unchanged. Of five
polynomial maps, three give nonzero nonunit sections and hence candidate
Cartier ramification divisors. A unit gives the empty locus and the identically
zero section is rejected as a divisor equation.

For unequal dimensions, the replacement is the ideal of maximal Jacobian
minors. Fifty-seven pointwise panels verify rank invariance under independent
source and target frame changes. The examples separate a principal
codimension-one locus from codimension-two rank-drop ideals and from an
everywhere-immersive map whose ideal contains a unit.

## Two useful near-misses

The scalar Morse function

\[
f(x,y)=x^2+y^2
\]

has critical ideal `(x,y)`, of algebraic codimension two, even though its
Hessian at the origin is nondegenerate. Criticality and Hessian
nondegeneracy therefore do not manufacture a ramification divisor.

Conversely, the real zero set of `x²+y²` is only one point, but the polynomial
still defines a height-one algebraic divisor. Real-locus dimension is not the
Cartier gate.

For the root covers `y ↦ y^d`, degrees two through seven have ramification
order `d-1`; the discriminant of `t^d-x` has the same order in `x`. This is an
exact bridge from Jacobian rank loss to the earlier branch-cover semantics,
but it does not claim that a ramification divisor alone determines monodromy.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import ramification_discriminant as m; print(m.self_check())'
```

All 18 checks pass. Archive SHA-256:
`df0c6b1604874c7aa1e92f43d34d5899d9404a9bfc2a4fbe9bb75660063a2fe1`.
Report digest:
`a446703df65edd45d14b45b5250e75816faddf8516bb2eadb73ce5bce0883d9f`.

> **Freeze evidence, not ontology.**
