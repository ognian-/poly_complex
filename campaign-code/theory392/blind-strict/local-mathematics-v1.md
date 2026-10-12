This is independent local mathematics for the four questions frozen in
`questions-v1.json`. The executable arithmetic is in `exact_guards_v1.py` and
its receipt is `exact-guards-v1.json`. It supplies controls, with no standing
benchmark discharge and `automatic_promotions = 0`.

For classical Hodge, take the named receiver X = P1 over C, rational
codimension-one cycles, and its normalized point class h in H2(P1,Q).
The divisor of a linear rational function identifies any finite point with
infinity, so a rational point divisor sum q_i[P_i] has class (sum q_i)h.
The positive example has coefficients 1/2, 1/3, 1/6 and class h. In the
scalar extension Q(sqrt(2))h, represent a class as (a,b), meaning
(a+b sqrt(2))h. Rational cycles have b=0. The positive real class sqrt(2)h
has coordinates (0,1) and cannot be produced by a rational cycle: if
sqrt(2)=a/b in lowest terms, a squared equals 2b squared, forcing both
a and b even. This is a coefficient separator, not a transcendental rational
Hodge counterexample. Effectivity is a further condition: an effective
rational divisor has all q_i nonnegative, hence nonnegative degree. The
rational algebraic class -h therefore has no effective representative.
No full Hodge conjecture or higher-dimensional cycle family follows.

For the categorical Kahler control, keep exactly the same real plane and
complex structure J=((0,-1),(1,0)). The symmetric matrices
I=((1,0),(0,1)) and R=((1,1/2),(1/2,1)) are both positive definite:
their leading entries are 1 and their determinants are 1 and 3/4.
They have equal diagonals and distinct full responses. I commutes with J;
R does not. In fact RJ=((1/2,-1),(1,-1/2)), whereas
JR=((-1/2,-1),(1,1/2)). The native linear receiver is the category of
complex vector spaces, so the square with J is necessary for an arrow.
Positive real response on the same carrier does not supply that arrow.
This is a linear control; it neither proves nor refutes a categorical
Kahler conjecture or a nonlinear moment correspondence.

For discrete-Lie, use the oriented interval chain complex over Q with
boundary d=(-1,1)^T and augmentation epsilon=(1,1). The generator of C2
swaps the vertices, g0=((0,1),(1,0)), and reverses the edge, g1=(-1).
Thus g0 d = d g1. The identity is an equivariant augmented chain map.
The collapse f0=((1,1),(0,0)), f1=(0) also satisfies f0 d = d f1 and
epsilon f0 = epsilon, but g0 f0=((0,0),(1,1)) differs from
f0 g0=((1,1),(0,0)). Boundary and augmentation alone do not imply
equivariance. A second control compares the trivial C2 action on one point
with its free action on two points. Both orbit sets have one element,
but their point stabilizers have orders 2 and 1. Their action groupoids
are therefore not equivalent: equivalences preserve automorphism groups.
No building globalization, measurable extension, or lattice rigidity is
claimed by either finite control.

For condensed-perfectoid, first use only ordinary abelian groups to expose
the tensor/product guard. Finite free rank r tensor commutes with arbitrary
products: identify Z^r tensor product_i A_i with (product_i A_i)^r and
product_i(Z^r tensor A_i) with product_i(A_i^r). The mutually inverse maps
are coordinate transposition. This all-index formula, rather than a finite
sample alone, proves the finite-free ordinary-module statement; the script
checks an r=2, five-coordinate instance.

The natural map (product over n>=1 of Z) tensor_Z Q -> product over n>=1 Q
is not surjective. Every tensor is a finite sum of pure tensors x_j tensor
q_j. A common positive denominator d of the finitely many q_j makes every
coordinate of its image integral after multiplication by d. Let a_n=2^-n.
If d=2^v u with u odd, the coordinate n=v+1 satisfies d a_n=u/2, which
is not integral. Thus a lies outside the image for every possible d.
Each finite prefix through N lies in the finite-stage image, since 2^N
clears all its denominators. The script checks prefixes N=1..16 and the
hostile index formula for d=1..256; the preceding argument handles all
positive d exactly. This rules out an unguarded ordinary tensor/product
exchange. It says nothing by itself about a completed tensor product or
a named solid, condensed, or perfectoid receiver, where the topology and
completion are additional mathematical inputs.
