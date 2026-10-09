# Graded signs for the actual graph tensor compiler

This supplements the sealed four-family packet without rewriting it.
All root admissions must consume this explicit sign convention. The
rational Chow products already have the stated literal meaning; the
addendum explains their graded Betti coordinate signs.

For an ordered partition of2m middle tensor slots into pairs(p1,q1),...,
(pm,qm), expand a pure component of each pulled-back pair correspondence
in its declared source/target order. Every factor has cohomological degree3.
The factor order before normalization is the flattened list
(p1,q1,...,pm,qm). Sorting that list into the actual increasing tensor
slot order contributes(-1)^I, where I is its inversion count, because
each exchange contributes(-1)^(3*3)=-1. All pair correspondences themselves
have total cohomological degree6, so swapping whole pair blocks contributes
four degree3 exchanges and sign+1. This agrees with the commutativity of
intersection products of these Chow codimension3 factors.

For example the pairing(0,2),(1,3) contributes sign-1 to its chosen pure
middle tensor component, whereas(0,1),(2,3) and(0,3),(1,2) contribute
sign+1. Reversing the order inside a pair contributes sign-1 to a tensor
basis comparison; it also exchanges the source/target interpretation of
its actual cycle. Chow transposition E_ij^t=E_ji and R_ij^t=-E_ji-R_ji
in the matrix proof remains exact: its Poincare operator identification
already uses the graded skew pairing of odd middle cohomology. A raw
ungraded tensor swap must not be substituted for that identification.

The tensor_cycle callable takes ordered slot pairs and emits the actual
intersection of their disjoint-slot pullback cycles. It does not promise
an ungraded pure tensor coefficient. When converting a requested ordered
pure tensor coefficient to that product expression, multiply it by the
explicit(-1)^I (the inverse is itself). The coefficients in the span
argument and the nonzero pair normalizations may therefore carry this
known sign. Spanning and rational dimension are unchanged, while a native
exact target coefficient checker must retain it.

The new exact guard script checks all24 ordered permutations of four
middle slots, invariance under exchanging pair blocks and the crossing
negative control. These tests concern graded bookkeeping, not new
independent geometric examples or numerical motive dimensions.
