# Work 273 — Jacobian, Dual Numbers, and Conormal Data

Status: complete.

Date: 2026-08-28.

## 1. One equation, three readings

For constraints `f_i=0`, the Jacobian matrix is simultaneously:

1. the coefficient of `epsilon` in `f(p+epsilon*v)` modulo `epsilon^2`;
2. the linear tangent condition `J_p v=0`;
3. the pointwise matrix of the conormal map
   `I/I^2 -> Omega_R tensor A`, `[f_i] -> df_i`.

The equality is checked exactly on the inverse, root-cover, and composed
inverse/addition systems.  Their tangent dimensions at the chosen rational
points are respectively 1, 1, and 2.

## 2. Composition and implicit differentiation

At `x=2,z=3,u=1/2,v=7/2`, the composed system gives

\[
du=-\frac14dx,\qquad dv=du+dz.
\]

The chosen tangent `(dx,dz,du,dv)=(4,1,-1,0)` satisfies both equations and
its dual-number linear coefficient is exactly the Jacobian residual.

For `y^2=x` at `(4,2)`, implicit differentiation gives `dy/dx=1/4`, matching
the previously expected EML square-root jet `1/(2y)`.  The origin is not
misclassified: the algebraic curve is smooth there, but projection to the
`x` axis ramifies because the vertical derivative `2y` vanishes.

## 3. Boundary

This is a pointwise exact conormal/tangent comparison, not a global
smoothness theorem.  The sequence

\[
I/I^2\to\Omega_R\otimes A\to\Omega_A\to0
\]

is recorded without assuming its left map is injective for arbitrary
constraints.

```text
report identifier  Coh_poly/work273-constraint-jacobian-conormal/v1
report digest      12cc5b9cb5220e4bb2e9047c8a5c695e0e0566667769215da93a4ad8de303574
source sha256      63e4ba24f0c3aefc88b1c99defb93d51624a8606b143e817e2f2dc3ea1482d65
```

> **Freeze evidence, not ontology.**
