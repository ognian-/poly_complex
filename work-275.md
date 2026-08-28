# Work 275 — Constraint Koszul Object-per-Dimension Carrier

Status: complete.

Date: 2026-08-28.

## 1. One system through degree three

For

\[
f_1=xu-1,\qquad f_2=v-u-z,\qquad f_3=w+v,
\]

the Koszul carrier has ranks `1,3,3,1`.  Its degrees have native readings:

```text
K0  coordinate/solution-algebra target
K1  three constraint generators
K2  three pair syzygies
K3  one relation among the pair syzygies.
```

The alternating differentials satisfy `d1*d2=0` and `d2*d3=0` symbolically.
Over the fraction field their ranks are `(1,2,1)` and all four homology
dimensions vanish.

## 2. Why this fixture resolves

The three equations form a bounded regular sequence.  First `xu-1` is a
nonzerodivisor in a polynomial domain.  Modulo it, `v-u-z` eliminates `v` and
leaves a domain; the last equation eliminates `w`.  The quotient is

\[
\mathbb Q[x,z,u]/(xu-1),\qquad v=u+z,\quad w=-u-z.
\]

Consequently this Koszul complex resolves this constraint quotient.  This is
evidence for object-per-constraint/coherence-degree, not an assignment of a
fixed mathematical operation to every geometric dimension.

## 3. Nonregular control survives

For `(x^2,xz)`, `(z,-x)` is a cycle.  The ordinary Koszul boundary is
`(-xz,x^2)=-x(z,-x)`, so producing the primitive cycle would require division
by `x`.  Positive `H1` survives even though `d^2=0`.  Thus chain-complex status
and resolution status remain sharply distinct.

```text
report identifier  Coh_poly/work275-constraint-koszul-complex/v1
report digest      78d5cc9ada237d16a7851a0167dcfe64d12b81778ac568b5322a5ea09e68e5d9
source sha256      8b7e58714f5c46e954ae5f787451b6e4ff76f111c74d231aecce6bf688968270
```

> **Freeze evidence, not ontology.**
