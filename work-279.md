# Work 279 — Differential Equations as Finite Jet Constraints

Status: complete.

Date: 2026-08-28.

## 1. A bounded ODE meaning

Write `y(t)=sum a_k t^k`.  The equation `y'=y`, truncated through order
`N-1`, is the finite system

\[
(k+1)a_{k+1}-a_k=0\quad(0\le k<N),\qquad a_0=c.
\]

For `c=3`, orders one through six form a compatible inverse system.  The
sixth jet is

\[
(3,3,3/2,1/2,1/8,1/40,1/240).
\]

The constraint Jacobian is triangular with determinant `N!`; over the
rationals the initial datum makes each finite system unique and kills its
tangent kernel.  Removing the initial row restores one tangent parameter.

## 2. Differential types remain distinct

Ordinary differentiation lowers jet order:

\[
D:J_N\longrightarrow J_{N-1}.
\]

It is not automatically an endomorphism of `Q[t]/(t^(N+1))`, and
`D^2(t^2)=2`, so it is not the square-zero cellular/exterior differential.

## 3. Coefficient-ring falsifier

Over `F2` with `a0=1`, order one is consistent (`a1=a0`), but the next
equation becomes `0=a1=1`.  The rational factorial recursion therefore does
not transfer unchanged across characteristic.  Denominators are semantic
data, not an implementation detail.

These finite relations are compatible with the expected EML exponential
macro coefficients, but no analytic existence, uniqueness, or convergence
theorem is inferred.

```text
report identifier  Coh_poly/work279-formal-ode-jet-constraints/v1
report digest      b32ba6c3acff43d1f43ca4a0b70d0332267fe2fb22cf3cccfdd2fd71130e5b0b
source sha256      f800af09943ed2a6d3a0f67b38eb11a03c708bad25c674d5176277e1d0a3e9d3
```

> **Freeze evidence, not ontology.**
