# The cyclotomic trace-monodromy fibration

Status: exact finite coefficient-fibration theorem. Date: 2026-09-07.

## 1. Why ordinary descent fails

The source quotient of Work 1848 is the action groupoid

\[
 \mu_3\ltimes R,
 \qquad R=(\mathbb Z/27)[\zeta]/(\zeta^2+\zeta+1),       \tag{1849.1}
\]

with 729 objects and 2,187 arrows.  It has 245 orbits; three objects have
stabilizer `mu_3` and the other 726 have trivial stabilizer.

The target principal-unit quotient is `H \ltimes Z/27`, where
`H=1+3Z/27`.  A trace assignment on objects would extend to a functor only
if every source action arrow joined trace values in the same target
`H`-orbit.  Exactly 360 arrows fail this condition, supported on the 60
three-valued trace orbits.  Thus the obstruction is not a lack of a chosen
formula: no such action-groupoid functor exists with the stated object map.

## 2. Relational descent as a coefficient fibration

For a source orbit `O`, retain the fibre

\[
 \mathcal T_O=\{[\operatorname{Tr}(x)]_H:x\in O\}.       \tag{1849.2}
\]

Multiplication of `x` by `zeta` induces transport on this fibre.  Exact
enumeration gives

\[
 \begin{array}{c|c|c}
 \text{source orbits}&|\mathcal T_O|&\text{generator transport}\\ \hline
 185&1&\operatorname{id}\\
 60&3&\text{a 3-cycle}.
 \end{array}                                             \tag{1849.3}
\]

The 60 relational values therefore have an intrinsic monodromy rather than
three unrelated outputs.  The quadratic norm fibration has a singleton
fibre with identity transport over every source orbit.

This realizes a precise factorization pattern:

\[
 \text{representatives}
 \longrightarrow \text{trace fibre with monodromy}
 \longrightarrow \text{trace relation},                \tag{1849.4}
\]

whereas norm passes directly to an invariant value.  Taking only the set in
(1849.2) forgets which cyclic source arrow permutes which values.

## 3. Relative dimensions

The model has several independent ranks:

- source representatives are object rank;
- scalar `mu_3` moves are transport rank;
- stabilizers are isotropy rank;
- trace-shadow permutations are coefficient-monodromy rank; and
- norm is the invariant/decategorified rank.

This is a concrete object-per-relative-dimension instance.  It also gives
ETP a proof-relevant transport word and gives factorization an exact example
where an invariant product loses additive monodromy.

## 4. Boundary

The fibration is a finite action-groupoid construction.  It does not turn
the seven-element hyperring into a spectral Mackey functor, and it does not
identify its cyclic monodromy with cyclotomic Frobenius or Galois monodromy
in the source paper.

> **Freeze evidence, not ontology.**
