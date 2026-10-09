# A literal integral, choice-retaining middle Chow projector

Author advisory; root alone adjudicates. The fresh retained-complement
source pass is pinned in `source-selection-projector-addendum-v1.json`
before `constructor-choice-projector-addendum-v1.json`. The source's
module identities are a recipe, not a Chow theorem. The proof below uses
the ordinary integral intersection and graph-composition laws on smooth
projective varieties. No integral MHS splitting, deck-equivariant integral
average or native marked matrix is inferred.

On the actual Fermat cubic threefold X:Σ Zi³=0 in P⁴/Q choose the actual
rational point P=[1:−1:0:0:0] and the actual Q-line

    ℓ: [a:b] ↦ [a:−a:b:−b:0].

Let h be its hyperplane divisor. Its degree on ℓ is exactly 1. In integral
CH³(X×X), with a correspondence acting by integration against its first
factor, put

    e0=P×X, e2=ℓ×h, e4=h×ℓ, e6=X×P,
    e3=ΔX−e0−e2−e4−e6.

For exterior-product correspondences A×B and C×D, composition is
deg(B·C)(A×D) when codim(B)+codim(C)=3, and is zero otherwise. The latter
zero follows either from excessive intersection codimension or from
pushforward of a positive-dimensional cycle to a point. For the four
displayed projectors, the matching middle degrees are 0,1,2,3 and the
four diagonal scalar degrees are 1,deg(h·ℓ),deg(ℓ·h),1, all equal to 1.
All off-diagonal products vanish. Thus every ei is idempotent, they are
orthogonal in both orders, and e3 is an integral Chow idempotent. No
nilpotence theorem, averaging or denominator occurs in this proof.

Its cohomological action is the identity on H³(X,Z) and zero on the other
degrees. The usual integral cohomology of a smooth cubic threefold has
H²=Zh, H⁴=Z[ℓ], with pairing h·ℓ=1; these degrees are exactly the
displayed primitive integral Tate summands. In particular h²=3[ℓ] in
integral cohomology. This equality is not asserted in integral CH²(X).

Compare the inherited rational hyperplane projector

    π3=ΔX−(h³×X+h²×h+h×h²+X×h³)/3.

Let a=h³/3−P in CH³(X)_Q and b=h²/3−ℓ in CH²(X)_Q. Then exactly

    e3−π3=a×X+b×h+h×b+X×a.

Every term is homologically trivial. This explicit comparison preserves
the difference of the Chow choices rather than declaring equal
realizations equal correspondences. Changing P or ℓ replaces a and b
by the actual differences of these cycles. For two choices, their
products and cross-comparisons are available through the same rank-one
composition formula. A universal equality, canonical choice or integral
conjugating isomorphism is not assumed.

On the inherited common same-open SNC model β:Z→X, the integral graph
push-pull identity β_*β^*=id_X gives the integral idempotent

    q_int=Γβ^t e3 Γβ in CH³(Z×Z).

All blowup centres are points or rational curves, so their exceptional
contribution to H³ is zero (integral blowup/projective-bundle formula).
Consequently β^* and β_* identify integral H³(Z) with H³(X). This is an
actual geometric integral comparison, independent of a physical native
10-coordinate marking. The finite étale Q-centres retain their field
permutation/Artin information; the proof does not replace them by split
Tate objects over Q.

The chosen P and ℓ are not full-deck invariant. If g belongs to the actual
G81 deck group, conjugation carries e3(P,ℓ) to e3(gP,gℓ), with the displayed
choice difference. Thus q_int is not asserted G81-invariant as a Chow
correspondence. The rational hyperplane π3 remains invariant. Averaging
the chosen integral projectors divides by 81 and may cease to be
idempotent at Chow level; it cannot remove the known native 3-primary
weight obstruction. Over Z[1/3] both the degree-three hyperplane formulas
and the finite group average make sense, but the nilpotent/Hermite
comparison remains a separate rational construction with its exact
source guards.

This result removes the degree-three denominator for one actual compact
middle Chow summand while retaining geometric choices. It does not
produce the missing five compact primitive H³ cycles, their native
GL10 matrix, the extra affine boundary class, an integral weight splitting
of the affine 84 receiver, or a standing Hodge target correspondence.
The existing index243 lattices, index3 sum and nonsplit Z9+Z3⁴ quotient
therefore remain unchanged until actual marked cycles are supplied.
