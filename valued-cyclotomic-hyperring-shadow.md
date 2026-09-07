# A valued cyclotomic hyperring shadow

Status: exact finite quotient theorem. Date: 2026-09-07.

## 1. Two unit quotients

Let `H=1+3 Z/27Z`, a nine-element subgroup of the units of
`A=Z/27Z`.  Its Krasner-style quotient hyperring `A/H` has seven elements:

\[
 [0],\ [1],\ [2],\ [3],\ [6],\ [9],\ [18].             \tag{1848.1}
\]

Representatives are schematic; each bracket denotes its `H`-orbit.  The
multivalued sum and single-valued product are

\[
 [a]\boxplus[b]=\{[ha+kb]:h,k\in H\},
 \qquad [a][b]=[ab].                                    \tag{1848.2}
\]

Exhaustive table checks verify the canonical hyperring laws, including
associativity, reversibility, and distributivity.  It is not a hyperfield:
the nonzero classes `[3]` and `[9]` multiply to `[0]`.

Quotienting the cyclotomic ring `R` of Work 1847 by scalar multiplication
by `mu_3` gives 245 source shadows: three singleton orbits and 242
three-element orbits.

## 2. Norm is functional; trace is relational

The quadratic norm is constant on every scalar `mu_3` orbit, so

\[
 \overline{\operatorname{Nm}}:R/\mu_3\longrightarrow A/H \tag{1848.3}
\]

is an ordinary function.  Quadratic trace instead defines the relation

\[
 \overline{\operatorname{Tr}}([x])
 =\{[\operatorname{Tr}(\zeta^j x)]:j=0,1,2\}.           \tag{1848.4}
\]

It is singleton-valued on 185 source shadows and genuinely three-valued on
60.  For example the orbit

\[
 \{1+2\zeta,1+26\zeta,25+26\zeta\}
\]

has norm shadow `[3]` and trace shadows `[0]`, `[3]`, and `[6]`.

## 3. Exact lax additivity

Because trace is additive before quotienting, exhaustive enumeration of all
`245^2=60025` source-shadow pairs proves

\[
 \bigcup_{Z\in X\boxplus Y}\overline{\operatorname{Tr}}(Z)
 \subseteq
 \overline{\operatorname{Tr}}(X)
 \boxplus
 \overline{\operatorname{Tr}}(Y).                       \tag{1848.5}
\]

Equality holds for 47,875 pairs and is strict for 12,150.  The extra target
sums come from independent principal-unit representative choices that need
not lift to compatible `mu_3` representatives.  Thus the trace is a lax
relational adapter, not a falsely single-valued hyperring homomorphism.

## 4. What survives

The quotient preserves the `pi`-depth on the source but the base norm still
truncates depths three through six.  A witness fibre carrying the actual
source orbit and its trace images is therefore needed beside the seven-class
valued shadow.

This finite quotient is adjacent to valued hyperfield techniques; because
the base has zero divisors it is a hyperring rather than a hyperfield.  It is
not a perfectoid tilt or a spectral coefficient object.

> **Freeze evidence, not ontology.**
