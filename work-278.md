# Work 278 — Discrete Stokes, Subdivision, and the Fundamental Theorem

Status: complete.

Date: 2026-08-28.

## 1. Integration has a bounded meaning

For a `p`-cochain `omega` and a `p`-chain `c`, define definite integration by
the evaluation pairing.  All 52 cochain-basis/chain-basis instances on the
tetrahedron satisfy

\[
\langle\delta\omega,c\rangle=\langle\omega,\partial c\rangle.
\]

The identity survives orientation reversal.  It holds on explicit triangle
and tetrahedron forms and, combined with Work 277's Leibniz law, gives a
finite integration-by-parts identity.

## 2. Interval FTC and subdivision

For values `f(0)=3`, `f(1)=11`, the integral of `delta f` over `[0,1]` is
`8`, exactly its boundary evaluation.  Subdivision through a midpoint with
value `7` gives edge integrals `4+4=8`; the two oriented midpoint boundary
terms cancel.

This is a literal cellular fundamental theorem, not an analogy.

## 3. Constraint-to-calculus bridge

The three specialized Koszul boundary matrices of Work 276 transpose exactly
to the degree 0, 1, and 2 simplicial coboundary matrices.  Thus the sequence

\[
\text{constraint Koszul carrier}
\xrightarrow{f_i\mapsto1}
\text{cellular chains}
\xrightarrow{\operatorname{Hom}(-,\mathbb Z)}
\text{discrete forms}
\]

commutes at every available degree.  Specialization is still nonreflective.

## 4. Antiderivative boundary

An edge form supported on `01` has nonzero curl on `012`, so no vertex
potential exists.  When a potential exists it is ambiguous by a constant.
Definite pairing and Stokes therefore do not make integration an unrestricted
inverse of differentiation.

```text
report identifier  Coh_poly/work278-discrete-stokes-ftc/v1
report digest      3768adcb0dd9651ab493c7250b74a5d1f3b6b68cc0d4338376869f240594a319
source sha256      e59770ed7f1475d6d9f6a938d5ce401fca7b97d39b1834641d68bbd774dedeed
```

> **Freeze evidence, not ontology.**
