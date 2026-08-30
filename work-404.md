# Work 404 — Factorization, Constraint, Polynomial, and EML Adapters

Status: complete. Date: 2026-08-30.

One coordinate germ now acts literally in four previously separate charts.
Over

```text
Q[t,x,y,z]/(z^4-S),   S=1-t^2*x/3-t^3*y^2/27,
```

the relations

```text
X=x+t*y^2/3,   Y=y*z
```

send `X^3+Y^4` exactly to `x^3+y^4+t*x^2*y^2`.  This is simultaneously a
polynomial-DAG substitution and a three-equation constraint cell.  The
algebraic constraint has four sheets; `z(0)=1` and `S!=0` select one local
analytic sheet.  Its output Jacobian is `4z^3`, nonzero at the basepoint.

The matrix-factorization comparison is stronger than expected.  Work 389's
factorization

```text
K((x,y),(x^2+t*x*y^2,y^3))
```

and the coordinate pullback of the diagonal factorization are connected by
an explicit rank-four intertwiner.  It factors into the exterior action of

```text
[[1,t*y/3],[0,z]]
```

and a nilpotent contraction shear.  Every matrix equation is exact in the
quotient ring, and the intertwiner determinant is `z^2`.  Hence this is a
literal local MF isomorphism after localizing at `z`; descent to the original
polynomial ring is not claimed.

On the safe-real slice, the same selected branch is the lazy macro

```text
z=exp((1/4)log S).
```

The Work-398 bounds give `S >= 6839/6912 > 0`, and all constituent operations
belong to Work 127's certified EML panel.  Its first-jet relations reproduce
the coordinate Jacobian after clearing `z^3`.  No huge EML tree is
materialized, and no safe-real expression is promoted to a branch-aware
complex expression.

These are four adapters to common germ semantics, not four names for the same
object: a relation does not choose a root, an EML macro is not a matrix
factorization, and a polynomial DAG substitution is not yet a literal
face-incidence map.

```text
report  Coh_poly/work404-moser-factorization-constraint-adapter/v1
digest  fe36c3ae9419cb767fc8a5f6b8b4d50238d856301d65bd68df242d2a6381f4dc
source  b638485d17d5bd3a135bd5ecc91c4d7ef365419daba83af7ef67993d159e812d
```

> **Freeze evidence, not ontology.**
