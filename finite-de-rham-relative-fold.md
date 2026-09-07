# A finite de Rham and logarithmic relative fold

Status: exact Kähler-differential theorem. Date: 2026-09-07.

## 1. The ramified differential object

For `A=Z/27` and

\[
 R=A[\zeta]/(\zeta^2+\zeta+1),
\]

the relative Kähler module is

\[
 \Omega^1_{R/A}\cong R/(2\zeta+1)\,d\zeta.              \tag{1855.1}
\]

Since `(2 zeta+1)^2=-3` and its ideal equals `(1-zeta)`, the coefficient
quotient has three elements.  Under `R/(2zeta+1) ~= F_3`, `zeta` maps to
one, and

\[
 d(a+b\zeta)=b\,d\zeta\pmod3.                           \tag{1855.2}
\]

Exhaustive verification proves the Leibniz rule for all `729^2` pairs.

The finite de Rham complex

\[
 R\overset d\longrightarrow\Omega^1_{R/A}              \tag{1855.3}
\]

has a 243-element `H^0` and zero `H^1`.  Every one-form therefore has 243
antiderivatives.  The integration constant fibre is much larger than the
27-element base ring because ramified nilpotents enter `ker d`.

## 2. `dlog` trivializes unit-orbit torsors

For a unit `x`, define

\[
 d\log(x)=x^{-1}dx\in\mathbb F_3\,d\zeta.               \tag{1855.4}
\]

It is a surjective group homomorphism from the 486 units to the additive
group `F_3`; every fibre has 162 elements.  Moreover

\[
 d\log(\zeta x)=d\log(x)+1.                             \tag{1855.5}
\]

Hence each free scalar `mu_3` orbit of units contains exactly one
representative with `dlog=0`.  The logarithmic response supplies an affine
coordinate on the orbit and turns multiplicative deck transport into
additive translation.

This is a fold with a retained section: forgetting `dlog` recovers the unit
orbit, while the zero-response representative reconstructs it in this
finite panel.

## 3. Complementarity with trace and p-adic log

All 162 unit orbits have singleton trace shadows, although their `dlog`
transport is a three-cycle.  Conversely, the 60 triple trace fibres occur
in nonunit ramified strata where `dlog` is undefined.  Trace monodromy and
logarithmic response are therefore complementary charts, not duplicate
observers.

There is also a decisive truncation boundary:

\[
 d\log(u)=0\quad\text{for every }u\in1+3R,              \tag{1855.6}
\]

while Work 1850's p-adic logarithm is a bijection
`1+3R -> 3R`.  First relative Kähler differentials lose all of this thick
principal-unit variation.  Higher jets or thicker divided-power data are
required to recover it.

## 4. Source guard

The paper's Hodge-completed derived de Rham trace limit is a sourced theorem
with completion and tower hypotheses.  The finite complex (1855.3) is a
native ramified coefficient model and a shape port only; it is not that
derived de Rham object.

> **Freeze evidence, not ontology.**
