# Work 408 — The Rank-Six E6 Spine

Status: complete. Date: 2026-08-30.

The basis

```text
1, y, y^2, x, xy, xy^2
```

now indexes four literal ports: the Jacobian top forms, the folded Brieskorn
carrier, six ordinary HKR antisymmetrizers, and six phase-decorated cycles in
`K_(3,4)`.  Multiplication by `x` and `y` satisfies the Frobenius laws for
the exact Grothendieck residue matrix.  Its determinant is nonzero, and the
Hessian `72*x*y^2` has residue six.

The scaled character-dot pairing on the join agrees with the residue pairing
in all 36 entries, not merely in rank.  The period port has the same six
`C3 x C4` characters with nonzero formal Gamma factors.  The suspension sign
separates Milnor product exponents from the E6 Coxeter exponents.

Two boundaries are deliberately retained.  Ordinary HKR words are not yet
curved MF periodic cycles, and local symbolic sector periods are not complete
transported thimbles.  Also, the deformation tangent `x^2*y^2` is zero in
`Jac(f_0)`, giving a useful algebraic shadow of Moser triviality.

```text
report  Coh_poly/work408-e6-rank-six-spine/v1
digest  f898085e9c395a543b2e4a5cff709f55192f4d2c5ed0472f386efbc752594070
```

> **Freeze evidence, not ontology.**
