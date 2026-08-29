# Work 356 — Derivative, Different, and Trace Duality

Status: complete. Date: 2026-08-29.

Eight monogenic rational algebras now carry literal trace Gram matrices and
their exact inverse dual bases. In every panel,

```text
det(Tr(alpha^(i+j)))
  = (-1)^(n(n-1)/2) Norm(f'(alpha)),
```

and the inverse Gram matrix is a perfect trace-dual pairing. Its denominators
are controlled by the discriminant rather than disappearing in the monomial
basis. This gives trace duality substantially more structure than the scalar
cotangent-length coincidence from Work 349.

Nineteen separable power-series maps satisfy `different=ord(du/ds)`; five
inseparable controls have no derivative order. One useful surprise is

```text
u=s^2+s^4 in characteristic 2,
```

whose apparent correction term is still a square and does not restore
separability. Six finite-characteristic algebras independently confirm the
boundary: three étale trace pairings have full rank, while `t^p` nilpotent
controls have rank-zero trace Gram matrices.

Trace/residue is now the strongest mediator candidate, but eight exact
panels do not by themselves promote a general lattice theorem.

```text
report  Coh_poly/work356-monogenic-trace-different/v1
digest  efa8aed8db917b2ec228edb6968a369df287a6be430a526920ce863d579f8201
source  e3157e362722d26b9808db021c55d90403e1b16485e7087f8e03f18c5d4a686f
```

> **Freeze evidence, not ontology.**
