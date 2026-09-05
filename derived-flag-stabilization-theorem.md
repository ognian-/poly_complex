# Derived flag stabilization theorem

Status: proved over fields. Date: 2026-09-05.

For the derived behavior flag of Work 1319, two superficially similar interior
extensions have opposite meanings.

## Contractible stabilization

Let (C:Y\to Y^*) be a nondegenerate symmetric form with zero boundary
coupling. Replacing

\[
(A,B)\quad\text{by}\quad(A\oplus C,B\oplus0)
\tag{1}
\]

adds the acyclic Euler summand ([Y\xrightarrow C Y^*]). The Euler complexes
are quasi-isomorphic, and the witness space, relation, (M), and (H) are
unchanged. The added determinant factors cancel canonically through (C).

## Silent stabilization

Replacing (C) by the zero form instead adds

\[
[Y\xrightarrow0Y^*].
\tag{2}
\]

The boundary relation and visible defect remain unchanged, but

\[
H'\cong H\oplus Y,
\qquad
H^0(E')\cong H^0(E)\oplus Y,
\qquad
H^1(E')\cong H^1(E)\oplus Y^*.
\tag{3}
\]

Thus relation equality is the degree-zero semantic shadow of the flag; it is
not quasi-isomorphism of derived behaviors.

## Coordinate invariance

For an interior isomorphism (T:X'\to X), the congruent presentation

\[
A'=T^*AT,\qquad B'=T^*B
\tag{4}
\]

induces an isomorphism of derived behavior flags. It leaves the boundary
relation literally unchanged and transports (S,H), and the Euler map by
the expected chain isomorphisms. Consequently the carrier is presentation
independent up to isomorphism, while its determinant trivialization still
depends on an ordered frame.

## Proof

The internal equation for (1) splits as

\[
Ax+Bu=0,\qquad Cy=0.
\]

Invertibility of (C) forces (y=0), proving every claim in the contractible
case. For (2), (y) is an arbitrary witness annihilated by boundary
evaluation; it therefore adds exactly the stated silent kernel and the dual
Euler cokernel. Equation (4) is obtained by substituting (x=Tx'); both
internal equations and boundary currents are preserved.

The theorem is field-level. Over a ring, a nonzero determinant is not enough:
the stabilizing map must be an isomorphism, or its cokernel and Fitting data
remain as torsion.

> **Freeze evidence, not ontology.**
