# A three-level finite cyclotomic tower

Status: exact finite quotient-ring construction. Date: 2026-09-07.

Let

\[
 A_0=\mathbb Z/27,qquad
 A_1=A_0[t]/(t^2+t+1),qquad
 A_2=A_1[u]/(u^3-t).                                   \tag{1873.1}
\]

Every element of `A2` has the unique displayed coordinate form

\[
 a_0+a_1t+(b_0+b_1t)u+(c_0+c_1t)u^2.                  \tag{1873.2}
\]

The implementation reduces products by `u^3=t` and `t^2=-t-1`.  In
particular `t^3=1` and `u^9=1`.  Thus `A2` is free of rank three over `A1`
and rank six over `A0`, with `27^6=387,420,489` elements.  It is manipulated
symbolically by six coordinates rather than enumerated.

The exact coordinate reducer verifies the defining relations and commutes
with reduction modulo three.  Associativity, commutativity, and
distributivity are consequences of the quotient presentation; deterministic
panels additionally test the implementation, while later trace and norm
calculations compare independent orbit and multiplication-matrix routes.

This is a finite Artin cyclotomic presentation sharing `A1` with Theory 92.
It is not a complete DVR, an infinite cyclotomic tower, or a perfectoid
object.

Evidence: [tower certificate](evidence/multilevel-cyclotomic-tower-v1.json).

> **Freeze evidence, not ontology.**
