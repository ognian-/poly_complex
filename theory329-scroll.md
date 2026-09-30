# Theory329 — an actual nonlinear producer on a pinned smooth cubic

## Receiver before class conclusions

The integer equation is frozen in `theory329-scroll-receiver.json`. It is
`F=L1 q1+L2 q2+L3 q3+x5 Q`, with the literal coefficient arrays and full expanded
polynomial retained there. Here
`q1=x0 x2−x1²`, `q2=x0 x4−x1 x3`, `q3=x1 x4−x2 x3`.
This is a new receiver, not the Fermat cubic or the standing octic.

Six literal identities over F101 express powers of every coordinate as
polynomial combinations of the six partial derivatives. Thus their common
affine zero is only the origin over the algebraic closure, not just over the
finite field. The second checker reparses the identities in a different
monomial order and verifies multiplication independently of Groebner ranks.

The homogeneous critical scheme of F over Z is projective. If its generic
fibre were nonempty, its proper image, a closed subset of Spec Z containing
the generic point, would contain 101. The identities exclude this. Hence
the characteristic-zero cubic X is smooth. Euler's formula (3 invertible
in both relevant characteristics) identifies the gradient locus with the
projective hypersurface singular locus. This transfer is a written proof;
the finite-field calculation alone does not claim it.

## Actual scroll and normal geometry

The surface ideal is `(x5,q1,q2,q3)`. Its points are the lines joining
`[lambda²:lambda mu:mu²:0:0]` and `[0:0:0:lambda:mu]` over P1. The rank-one
minor conditions give precisely this ruled surface, including the cases
where one block vanishes. On the two base charts the transition is the
projective bundle P(O(2)⊕O(1)); the fibre coordinates have the appropriate
weights, so this is not an incorrectly unweighted P1×P1 parametrization.
These charts give the closed embedding of the smooth Hirzebruch surface F1;
the determinantal ideal is prime and saturated (also its standard
Hilbert–Burch resolution has height2). Inclusion in X follows literally
from the displayed expression for F. Properness is projectivity.

Write e²=−1, e f=1, f²=0 on F1. Its hyperplane and canonical classes are
H=e+2f, K=−2e−3f. Thus H²=3, KH=−5, K²=8, c2(TS)=4. From
`0→TS→TP5|S→N(S/P5)→0` and
`0→N(S/X)→N(S/P5)→O(3H)→0`,

`c2(N(S/X))=6H²+3HK+K²−c2(TS)=7`.

The second sequence is exact since both X and S are smooth. The complex
orientation self-intersection formula then gives S²=7. This argument
derives the number for this actual embedded surface, rather than borrowing
a generic lattice label. The classical comparison is independently consistent
with [Huybrechts, Chapter6 §1.6](https://www.math.uni-bonn.de/people/huybrech/Notes.pdf),
which describes cubic scrolls and their discriminant12 lattice.

## Complete comparison, but only where justified

For h² and [S] the intersection Gram is `[[3,3],[3,7]]`, determinant12.
Consequently these actual algebraic classes are independent and the producer
span grows from Qh² to V=Qh²+Q[S]. The primitive class [S]−h² has degree0
and square4. Both generators have actual projective-cycle ideals. The chosen
linear section x0=x2=0 is proper: the remaining restriction of the pinned F
is not identically zero. Signed rational combinations are genuine rational
algebraic cycles, not necessarily effective surfaces.

The pairing map from V to Q² is an isomorphism with inverse
`(u,v)↦((7u−3v)/12,(−3u+3v)/12)`. This is complete class comparison on V.
It does **not** prove that every rational Hodge class of this exact fibre is
in V. Such a conclusion needs its own target-membership/exhaustion input;
a very-general-family rank theorem is insufficient. Nothing here constructs
a bounding singular chain between arbitrary cycles or lifts the old octic.

Authority: written geometric proof using standard projective/normal-bundle
facts, literal polynomial smoothness certificates, exact rational runtime;
selective algebraic Lean kernels are separate from these geometric premises.
`automatic_promotions=0`.
