# Orbit transfer still selects the presented cyclotomic level

Status: exact finite trace/norm theorem. Date: 2026-09-07.

Write an element of `A2` as

\[
 x=a_0+a_1u+a_2u^2,qquad a_i\in A_1.
\]

The order-three subgroup acts by `u -> tu`.  Both independent constructions
of its transfer agree:

\[
 \sum_{j=0}^2\gamma^{2j}x
 =\operatorname{Tr}_{A_2/A_1}(m_x)=3a_0,                \tag{1875.1}
\]

and

\[
 \prod_{j=0}^2\gamma^{2j}x
 =\det_{A_1}(m_x)
 =a_0^3+ta_1^3+t^2a_2^3-3ta_0a_1a_2.                  \tag{1875.2}
\]

Equation (1875.2) is checked against both the labelled orbit product and an
independently assembled multiplication matrix.  Exhaustive comparison covers
all 729 elements after reduction modulo three; modulus-27 controls retain
the mixed term.

This is unexpectedly robust in view of Work 1874: the full `C3`-fixed ring
is larger than `A1`, yet orbit trace and norm land in the smaller presented
level.  Thus

\[
 \boxed{A_1\subsetneq A_2^{C_3}
 \quad\text{but}\quad
 (\operatorname{tr},N)(A_2)\subseteq A_1.}              \tag{1875.3}
\]

The presented cyclotomic level is a distinguished transfer target rather
than the whole invariant object.  In characteristic three, trace vanishes
identically while norm retains the Frobenius terms.  Additive and
multiplicative colours therefore separate even more sharply on the wild
special fibre.

Evidence: [trace/norm certificate](evidence/cyclotomic-level-trace-norm-v1.json).

> **Freeze evidence, not ontology.**
