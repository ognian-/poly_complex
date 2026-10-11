# Every feasible subgroup is an exact cellular stabilizer

This supplements the integral degree-two subgroup theorem. It answers the
stronger distinction between an H-invariant representative and one whose
stabilizer is exactly H. Coefficients, actual cells and periods are unchanged.
This is a candidate pending independent review, not a native search port.

Let n>=3, and let H satisfy the integral lattice criterion for A. Choose the
H-invariant integer cocycle a0 supplied there. Let Q=G/H. There are n|Q|
H-orbits of oriented one-cells. Let c_1,...,c_m, m=n|Q|, be their indicator
integer one-cochains, lifted to the original grid, and put z_j=delta c_j.
Each z_j is H-invariant and has all compact periods zero.

For each nonidentity g in Q, the action of g on the space spanned by these
z_j is nontrivial. Here is a proof that uses complex characters only to detect
an integer matrix entry. Quotient vertices form the regular Q-set. In a
character component chi, the cellular difference in coordinate i is
chi(T_i)-1. Pick chi with chi(g)!=1; characters separate elements of a finite
abelian group. Since the coordinate translations generate Q, some i has
chi(T_i)!=1. Choose j!=i and a one-cochain supported in direction j in this
character component. Its (i,j) coboundary has nonzero coefficient
chi(T_i)-1. Translation by g multiplies it by chi(g), so (g-1)delta is not the
zero operator. Because this operator is represented by an integer matrix on
the actual edge-orbit indicators, at least one (g-1)z_j is a nonzero integer
cochain. This does not replace the original coefficient ring by C.

Now consider the finite polynomial family of integer cocycles

    a(t)=a0 + sum_{j=1}^m t^j z_j, t in Z.

For each g!=1, (g-1)a(t) is a nonzero vector-valued polynomial of degree<=m,
since at least one of its nonconstant coefficients is nonzero. One of its
integer coordinate polynomials is nonzero and has at most m real roots.
Thus there are at most m(|Q|-1) integer values of t for which some
nonidentity g fixes a(t). Among

    t=0,1,...,m(|Q|-1)

at least one avoids them all. Choose the first such value by checking the
actual cochain coefficients. The resulting cocycle is H-invariant, has the
same periods A, and has no stabilizer element outside H. Its exact stabilizer
is H. If H=G there is no excluded g and a0 already works.

This gives a finite, integral construction from any invariant representative.
It is deliberately not a small-coefficient or polynomial-bit-cost bound:
the powers t^j can be large. It shows that the earlier feasibility criterion
classifies all possible stabilizer subgroups, while the earlier cardinality
formula and orbit-mixture argument still classify the entropy minimum.

The role of the extra coboundary is substantive retained-choice data: cocycles
with the same complete compact period profile can have different exact
stabilizers and orbit entropies. Even the zero period profile admits every
subgroup as a stabilizer. The zero cochain is the entropy-zero optimum, but a
nonzero exact cocycle can carry a free orbit. Passing only to cohomology loses
this data. An original Fold/history/object map must specify how it transports
these representatives and their coboundaries; a period map alone is insufficient.
