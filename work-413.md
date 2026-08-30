# Work 413 — The E6 Root Lattice Was Already in the Join

Status: complete. Date: 2026-08-30.

Six adjacent rectangle cycles form a unimodular integral basis of
`H_1(K_(3,4),Z)`.  The tensor `A2`–`A3` Seifert form has symmetrization with
leading principal minors

```text
2, 3, 4, 5, 4, 3
```

and determinant three.  An explicit determinant-`+1` basis change carries it
to the standard E6 Cartan matrix.

The monodromy

```text
M=-(S2 tensor S3)^(-1)(S2 tensor S3)^T
```

has order twelve, preserves the form, and is explicitly conjugated to a
product of the six simple E6 reflections.  Its characteristic polynomial is

```text
t^6+t^5-t^3+t+1,
```

and its phase exponents are exactly `1,4,5,7,8,11 mod 12`.  The suspension
shift is essential for this match.

This is the first literal representation-theoretic port: the join topology
contains the integral E6 root and Coxeter lattice, not merely a rank-six
vector space.  Sebastiani--Thom still supplies the analytic Milnor-fiber leg,
and the classical MF/E6-quiver equivalence remains theorem-backed rather
than being inferred from the Cartan matrix.

```text
report  Coh_poly/work413-e6-vanishing-root-lattice/v1
digest  fb84a0d1dbe8d585e5c9b117e98ee296e7f3ac7b3a41f2a9bf093c5cd2b3f215
```

> **Freeze evidence, not ontology.**
