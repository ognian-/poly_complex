# A literal rational exceptional CM15 target and the product-surface separator

This is an append-only qualification and new construction following root's
review of CM11-Hodge-marking-target-proof-v1.md §7. The single split wedge
there was K15-coefficient, not individually rational. Automatic_promotions=0.

Take the actual smooth projective C15:y²=x15−1 and A15=Jac(C15). The
fifteen finite branch points and infinity give genus7. The same literal
adjacent-arc construction as the CM11 proof gives the fourteen oriented
cycles delta0,...,delta13 and A14 skew intersection matrix of determinant1;
delta14=−sum delta_j. Their primitive integral basis proof uses the
unimodular intersection/index argument on this NEW genus7 receiver.
Write e_a(delta_j)=zeta15^(aj), a=1,...,14. All nontrivial fifteen-root
characters occur once. These classes lie in H1(A15,K15), with the actual
integral dual-cycle evaluation coordinates declared, not an unmarked
de Rham basis. The full CM type is{1,...,7}; its primitive X15 factor has
type{1,2,4,7}, correcting the source's printed cardinality.

Let w=e1 wedge e7 wedge e10 wedge e12. Its character annihilates the
independently checked rank4 Hodge torus, so it is a K15-valued (2,2)
class. Galois conjugation acts on these literal evaluation coordinates by
e_a -> e_(ua), u in (Z/15)*. The eight unordered support sets are

    {1,7,10,12}, {2,5,9,14}, {3,4,10,13}, {4,7,9,10},
    {5,6,8,11}, {2,5,11,12}, {1,6,10,13}, {3,5,8,14}.

They are all distinct, so the ordered exterior monomials are linearly
independent. Hence t=sum_u sigma_u(w) is nonzero. It is Galois invariant
and therefore belongs to H4(A15,Q). Every e_a has integral cyclotomic
evaluation coordinates in the actual dual basis. Thus all coefficients
of t are algebraic integers and rational, hence integers: t is an
integral Hodge class on A15, not only an existence conclusion from
faithful flatness.

There is a completely explicit rational/integral vector. For each
0<=j0<j1<j2<j3<=13 its coefficient is

    sum_(pi in S4) sign(pi) c15(sum_i a_i j_(pi(i))),
    (a0,a1,a2,a3)=(1,7,10,12),

where the Ramanujan trace c15(k)=Tr_(K15/Q)(zeta15^k) is1,-2,-4,8 when
gcd(k,15) is1,3,5,15 respectively. The exact computation of all1001
coefficients is retained in `composite15-rational-Hodge-target-v1.json`.
There are396 nonzero coefficients and their gcd is15. Dividing t by15
therefore gives a primitive integral Hodge class tau. For example its
coefficient on delta0^dual wedge delta1^dual wedge delta2^dual wedge
delta3^dual is−4. Every omitted subset has coefficient0. Rational Hodge
invariance survives division by15, and the actual integral vector has
gcd1. This supplies the requested literal independently certified target
ON A15; it does not replace any marked cubic329 or prescribed KS target.

The exact rank4 matrix shows that the only degree-two invariant supports
are the seven opposite pairs {j,15−j}. Every divisor class is such an
invariant, so every product of divisor classes is supported on unions
of opposite pairs. None of the eight supports above is a union of two
opposite pairs. Hence tau lies outside the divisor-generated Hodge
subalgebra. This is a rational statement: its Galois orbit and descent
remain in the disjoint non-pair support subspace.

There is also a precise obstruction to the tempting actual surface
producer class. Let S=C1 times C2 for ANY two smooth projective curves,
and take ANY four regular maps f_i:S->A15, with a fixed base point.
The universal property of the Albanese of a product yields

    f_i(p,q)=g_i(p)+h_i(q)+constant.

After normalized Poincare pullback, each mixed c1 class is the sum of
one kernel from C1 and one from C2; constant target-line/Tate terms
are retained separately and cannot contribute to the four ordered H1
slots in question. To integrate four mixed kernels over S, precisely
two source H1 forms must come from each curve. Terms with three on one
curve vanish in cohomology. Every surviving partition is the product
of two actual divisor classes obtained by proper integration of two
kernels over C1 or C2, with its Koszul regrouping sign. Thus the
FOUR-SLOT CLASS of any such product-of-curves surface/Poincare producer
is divisor-generated, for arbitrary maps, not just diagonal CM maps.
It cannot equal tau. The conclusion is cohomological, not vanishing
of homologically trivial Chow terms or absence of every algebraic cycle.

The strongest producer question is now concrete: construct an actual
codimension-two cycle on A15 with coefficient vector exactly tau, or
an irregular surface carrying an ordered four-map Poincare pushforward
with nonzero projection on its eight exceptional supports. It must escape
the product-of-curves argument, retain all field and normalization data,
and be checked against the actual396-coefficient target vector. Source
arithmetic Gamma/Tate-field calculations do not supply that Chow cycle.
This new discussion lead remains pending on the primitive-CM/Gale/Hodge
parents; CM11's successful all-power divisor compiler does not discharge it.
