# Phase B: mechanism fidelity and bounded reconstruction

This main-agent review is deliberately selected after the reader handoffs.
It is neither a random error-rate sample nor a held-out retrieval evaluation.
The underlying intake cards remain advisory, source-scoped and noncomposable.
Only the mathematical arguments and finite checks explicitly written below
have stronger local authority; none supplies an atlas binding.

## Spectral metric, including a rank-deficient control

The main agent inspected `2609.00978v1`, `catkah.tex` lines 3198–3287,
against `sep26:2609.00978:v1:m4`. The card faithfully retains the positive
extension at zero and distinguishes local Hessian positivity from global
quotient properness. The source proof first treats polynomial trace potentials,
then invokes approximation and joint spectral functional calculus.

For the elementary specialization `g(x)=x+x²`, the potential is

`phi(T)=tr(TT*)+tr((TT*)²)`.

An independent expansion of `phi(T+zS)` gives the mixed `z zbar` coefficient

`||S||_F² + 2 tr(SS* TT*) + 2 tr(S T*T S*)`.

Both latter terms are nonnegative: they are squared Hilbert–Schmidt norms
after cyclic trace rearrangement. Hence this polynomial specialization has
strictly positive complex Hessian in every nonzero variation, including
at rank-deficient T. This elementary argument does not establish the source's
general approximation theorem, global coercivity or categorical conjectures.

[The bounded receipt](phase-b-matrix-controls.json) independently multiplies
the matrix polynomial in 81 real two-by-one cases and a repeated-singular-value
case. Removing the linear term makes the Hessian vanish at T=0; this is a
hostile control for erasing the positive-zero-limit guard, not a counterexample
to the guarded source lemma. The code is
[september_pilot_checks.py](../../../apoly/september_pilot_checks.py).

## A comparison failure located by actual cones

The main agent inspected `2609.01298v1`, `main.tex` lines 3766–3835 and
4362–4416, against `sep26:2609.01298:v1:m5`. The source constructs the unit
and counit cones on compact generators, then projects their supports along
proper maps. This retains a failure locus, rather than just saying that a
functor is or is not an equivalence. The card correctly retains properness,
relative perfection and compatible base-change adjunctions. Full faithfulness
uses the unit cone; equivalence also uses the counit cone.

This is a promising residual-localization mechanism for later compiler or
comparison clients. The proof's compact-generation, derived duality,
base-change and support-reflection inputs remain source-scoped; the review
does not construct these inputs for a new receiver.

## Complementation does not make compression multiplicative

The main agent checked the claim at `2609.01894v2`, `main.tex` lines
1708–1740. For the isometry `U:C -> C²`, `U(z)=(z,0)`, compression sends
the swap matrix `[[0,1],[1,0]]` to zero but sends its square to one.
Thus an orthogonally complemented range alone does not make `T -> U*TU`
a star-algebra homomorphism, as that proof paragraph states. A reducing-range
hypothesis for the operators under consideration would restore multiplicativity.
The finite receipt above checks this example exactly.

This refutes that unguarded proof step, not the entire relativization
proposition: unital complete positivity may suffice for a corrected argument.
The source card preserves the defect and its reconstruction debt.

## Two distinct group-completion and core boundaries

The main agent inspected `2609.02407v1`, `main.tex` lines 514–535,
950–979, 1008–1035 and 5153–5180.

The declared closure of hypoabelian groups under arbitrary quotients fails.
Every subgroup of a free group is free; a nontrivial free group has nonzero
abelianization and is not perfect. Thus F2 is hypoabelian, yet it surjects
onto the nontrivial perfect group A5. This does not refute a separately
proved pullback-closure statement.

The appendix expressly defines the simplicial full subobject by membership
of all vertices. Therefore the singular scalar path `t -> 1-2t` is included
in that iso-core by its invertible endpoints, although it crosses zero.
It is not a path in the topological isomorphism space. The two constructions
cannot be interchanged levelwise without an additional argument. This is
a defect in the stated immediate comparison, not a verdict on every
topological K-theory result in the paper.

## An actual geometric lift, with the coefficient guard intact

The root reader traversed all 814 lines of the unversioned `2609.03024`
source. Its sparse Artin–Schreier orbit equation reduces a hypersurface
construction to two evaluation-image lifts. Coning the defining equations
and supplying those lifts gives a concrete rank-changing construction;
ambient dimension increases while the point configurations remain
zero-dimensional.

This is a candidate for the original constructive Work2/object-per-dimension
program, not merely a numerical analogy. The positive-characteristic and
general-projection guards are essential. The paper explicitly leaves the
characteristic-zero higher-dimensional question open, so the construction
is not a complex Hodge-class realization procedure.

One source-example anchor in the first root card was mistakenly classified
as a counterexample. A hash-linked correction changes its purpose to `proof`
without rewriting the original shard or changing its mathematical content.
This is a fidelity correction, not a new independent mechanism.

## Continuing obligations

Continue the complete frozen reading denominator, including honest decoding
and damaged-source exceptions. Apply later independent reviews to additional
source families rather than treating this selected sample as universal
validation. Portable contracts, native operands, benchmark implications and
full theorem verification remain separate campaign work.
