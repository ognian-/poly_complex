# Theory274 — eight independent endpoint classes by block exchange

Work over C with rational homological Chow groups, on the exact projective
resolved model of Theory269. Retain the order-four deck action delta:R->iR,
the eight first endpoint divisors, and the split inclusion established in
Theory273. The following argument strengthens its dimension bound without
asserting that all eight coefficients of its original boundary are nonzero.

## 1. An actual automorphism exchanging the endpoint blocks

Choose alpha with alpha^4=-1 (hence alpha^8=1), and define

    g(x0,x1,x2,x3,x4,x5,R,t)
      = (alpha*x3,x4,x5,x0,alpha*x1,x2,R,t).

For A=x0^4+(t/2)x1^4, B=x3^4-(t/2)x4^4 and z=x2,w=x5,

    g^*A=-B,  g^*B=A,  g^*z=w,  g^*w=z.

It preserves A^2+B^2-z^8-w^8+R^8(x1^8+x4^8), hence the actual
family, and fixes its base. It is invertible and commutes with delta.
The first-block endpoint [beta:1:0:0:0:0], beta^4=-1, goes to
[0:0:0:beta:alpha:0], whose second-block ratio has fourth power1.
The inverse likewise exchanges the blocks.

This symmetry lifts to the *specified* model, not merely to an unspecified
equivariant resolution. The eight disjoint first weighted ideals are exchanged:
the weight-four normal coordinate A goes to -B and the five weight-one
coordinates are permuted and multiplied by units. The second weighted ideals
are preserved under the same weight-preserving changes. In the globally
ordered notation U=A+iB,V=A-iB, their transforms are

    g^*U=iU,                 g^*V=-iV.

In particular the ordered U and V sections are not interchanged. The transverse
z,w coordinates are exchanged, while R is fixed. The inherited quotient
repair rays have equal z,w coordinates, so this permutation preserves every
ray and every star subdivision. The simultaneous coherent ideal modifications,
normalizations and strict transforms therefore commute with g. Diagonal root
choices on the cover differ only by the existing quotient action, as in
Theory269's gluing argument. Thus g induces a regular automorphism of Y'
which exchanges E-blocks and commutes with the lifted delta.

## 2. A strengthened lower bound

Theory273 supplies equivariant split inclusions

    j: directsum_p CH_2(E_p)_Q^- -> CH_2(Y')_Q^-

with component retractions r_p. Its actual nonzero boundary yields a nonzero
c in one endpoint group. Its blockwise transitive fourth-root action supplies
four nonzero transported classes, supported in the four different summands
of that block. Applying g supplies four nonzero anti-character classes in
the opposite block, since g is an isomorphism and commutes with delta.

Choose these eight nonzero classes v_p and let

    Q^8 -> CH_2(Y')_Q^-,       (a_p) -> sum_p a_p j_p(v_p).

Applying r_p to a relation gives a_p v_p=0. Over Q this forces a_p=0.
Consequently the displayed map is injective, and

    dim_Q CH_2(Y')_Q^- >= 8.

The choice of the first nonzero endpoint is existential, inherited from the
same-cycle nonzero theorem. Its individual local rational-equivalence class
has not been evaluated. Nevertheless the symmetry and all eight maps are
actual geometric maps, and the independence proof is not a support count.

## 3. What the symmetry does not prove

We do not assert g_*beta=beta or that the newly transported classes equal the
original c_p in the opposite block. The reciprocal graph equations retain a
Y-sign and are not automatically preserved by exchanging factors. That
unproved identification is unnecessary for the eight-class bound. We retain
the original beta and the new transported classes as distinct derivations.

The bound is not an exact rank, a basis, nonzero scalar intersections, or
independence of all32 signed surfaces. Invariant operational classes remain
blind by Theory273's character argument. No smooth-fibre lift, period
comparison, motivic cocycle or general Hodge-conjecture conclusion follows.

Discovery origin: manual inspection of the actual quartic coordinates and
resolution ideals; Wave36's rank recovery was orientation, not proof of this
symmetry. The finite character/coordinate tests are algebraic checks only.
