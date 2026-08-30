# Work 412 — The MF–Jacobian–Brieskorn Socle Fold

Status: complete. Date: 2026-08-30.

The nonzero unary MF class now forms a complete rank-one special-fiber route:

```text
theta_x theta_y
  -> -12*x*y^2 in Jac(f_0)
  -> -12*e_(1,2) in the folded Brieskorn carrier.
```

Its residue against the unit is exactly `-1`.  HPL projection and the
Gauss--Manin gauge agree at `u=0`, and the representative square has the
existing nonzero HPL filler.  Thus one semantic 2-cell is earned across MF,
Jacobian, and folded de Rham carrier types.

The periodic completion is not guessed.  The initial-value problem

```text
partial_lambda s=-A(lambda,u)s,
s(0,u)=-12*e_(1,2)
```

uniquely prescribes it.  Consequently the negatives of Work 411's four
residuals are the first exact minimal coefficients that any future
negative-cyclic Chern representative must supply.  No bar-level lift is
claimed, and the rank-one route is not renamed as the full six-dimensional
Hochschild comparison.

```text
report  Coh_poly/work412-e6-socle-fold-naturality/v1
digest  0cfc43013af22f6ed42cb26cb9fa1328dabf803400fb143672005de080aba98a
```

> **Freeze evidence, not ontology.**
