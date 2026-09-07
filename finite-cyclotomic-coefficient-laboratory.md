# A ramified finite cyclotomic coefficient laboratory

Status: exact finite theorem. Date: 2026-09-07.

## 1. The ring and its distinct symmetries

Set

\[
 R=(\mathbb Z/27\mathbb Z)[\zeta]/(\zeta^2+\zeta+1),
 \qquad \pi=1-\zeta.                                    \tag{1847.1}
\]

The 729 elements are represented uniquely as `a+b zeta`.  Multiplication by
`zeta` gives a `mu_3` action

\[
 (a,b)\longmapsto(-b,a-b),                              \tag{1847.2}
\]

while quadratic conjugation is the different involution

\[
 (a,b)\longmapsto(a-b,-b).                              \tag{1847.3}
\]

The finite-free trace and norm are

\[
 \operatorname{Tr}(a+b\zeta)=2a-b,
 \qquad
 \operatorname{Nm}(a+b\zeta)=a^2-ab+b^2.               \tag{1847.4}
\]

They are respectively the trace and determinant of the multiplication
matrix.  Exact enumeration verifies trace additivity, norm multiplicativity,
and invariance of the norm under (1847.2).  The trace is not invariant under
that action.

## 2. Ramified value geometry

The ideal chain

\[
 R\supset(\pi)\supset\cdots\supset(\pi^6)=0             \tag{1847.5}
\]

has cardinalities

\[
 729,243,81,27,9,3,1.
\]

Consequently the intrinsic truncated `pi`-depth has six nonzero layers.
The base norm sees only

\[
 v_3(\operatorname{Nm}(x))=\min(3,v_\pi(x)).             \tag{1847.6}
\]

It therefore merges the last three ramified depths.  This is an exact first
example of a value shadow that preserves a multiplicative law but loses
coefficient geometry.

## 3. A second norm that must not be confused

The product over the scalar `mu_3` orbit is

\[
 \prod_{j=0}^2\zeta^jx=x^3,                             \tag{1847.7}
\]

because `zeta^(0+1+2)=1`.  This **orbit product** is not the quadratic field
norm in (1847.4).  The former is attached to the scalar action; the latter
is attached to conjugation over the base ring.  Their coexistence in one
finite coefficient object is useful precisely because the typed complex
keeps their provenance separate.

## 4. Scope

The ring is a ramified Artin quotient adjacent to the cyclotomic tower.  It
is not itself perfectoid, `A_inf`, a prism, a hyperfield, or a computation of
`THH`.  Those receivers require guarded adapters rather than a name match.

> **Freeze evidence, not ontology.**
