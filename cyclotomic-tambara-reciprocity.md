# Index-three norm reciprocity has two mixed transfer orbits

Status: exact finite reciprocity theorem. Date: 2026-09-07.

Let `sigma=gamma^2`, write `x_i=sigma^i(x)` and `y_i=sigma^i(y)`, and let
`N` and `Tr` denote product and sum over the three-element orbit.  Expanding

\[
 \prod_{i=0}^2(x_i+y_i)
\]

gives eight terms.  Rotation partitions them into two pure singleton orbits
and two mixed three-element orbits.  Consequently

\[
 \boxed{
 N(x+y)=N(x)+N(y)
 +\operatorname{Tr}(x_0x_1y_2)
 +\operatorname{Tr}(x_0y_1y_2).}                       \tag{1879.1}
\]

The partition of expansion words is the witness-level higher cell behind
the equation.  Direct modulus-27 calculation confirms it and exhibits a
counterexample to replacing the mixed conjugate products by a same-index
binomial expression.

On the characteristic-three special fibre, every `C3` additive transfer
vanishes.  Equation (1879.1) therefore collapses to

\[
 N(x+y)=N(x)+N(y),                                      \tag{1879.2}
\]

which is Frobenius additivity rather than evidence that the two mixed orbits
never existed.  Their disappearance is a coefficient residual.

This is an exact index-three Tambara-shaped reciprocity cell.  It is not a
construction of all exponential-diagram laws or of a Tambara functor.

Evidence: [reciprocity certificate](evidence/cyclotomic-Tambara-reciprocity-v1.json).

> **Freeze evidence, not ontology.**
