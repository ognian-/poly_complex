# Work 398 — Analytic E6 Moser Realization

Status: complete. Date: 2026-08-30.

The formal inverse flow has collapsed to a closed algebraic expression.  Set

```text
S=1-t^2*x/3-t^3*y^2/27
```

and choose the fourth-root germ with `S^(1/4)=1` at the origin.  Then

```text
Psi_t(x,y)=(x+t*y^2/3, y*S^(1/4))
```

satisfies the exact identity

```text
(x+t*y^2/3)^3 + (y*S^(1/4))^4
  = x^3+y^4+t*x^2*y^2.
```

Thus `f_0 o Psi_t=f_t` with contact factor exactly one.  Its binomial
expansion agrees with every Work-397 inverse-flow coefficient through order
twelve.

The Jacobian is also closed:

```text
det D(Psi_t)=(1-t^2*x/3)*S^(-3/4).
```

On the explicit chart `|t|<=1/4`, `|x|,|y|<=1/2`, the two deviations from
one are bounded by `1/96` and `73/6912`.  Hence the selected root is
holomorphic and the determinant never vanishes there.  The parameterized
inverse-function theorem gives a local analytic inverse `Phi_t` and therefore
a literal analytic right-equivalence germ.

This does not assert global injectivity on that entire polydisc or continuation
through every complex parameter.  The fourth-root and Jacobian divisors remain
global branch/ramification boundaries.  The alternate Work-397 gauge flow is
also locally analytic by the holomorphic ODE theorem, but its unequal jets are
not identified with the closed map.

```text
report  Coh_poly/work398-e6-analytic-moser-realization/v1
digest  0105d0048bc2494796d303e85f726bd5c44d79b2f639bf07cfa00800e5fefeab
source  58f8bb3151b1b706c46836d3e022f473423bc0889b831af850e9558b51a67cd0
```

> **Freeze evidence, not ontology.**
