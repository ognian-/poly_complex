# Theory315 — complete bounded degree-three map candidates, including infinity

This finite search is the actual Hodge map system in `theory315-hodge.md`,
not an unrelated polynomial illustration. It classifies degree-three
isogenies from smooth normalized J_u to E_i by kernel coordinate, up to
target isomorphism/translation. It does not classify arbitrary maps in all
degrees or unbounded algebraic cycles. `automatic_promotions=0`.

## 1. Frozen parameterization and all affine candidates

The polynomial system in variables (r,u) over C is

    psi=3r⁴+32r³+48(1+u)r²-64(1+u)²=0,
    C=945r³+7560r²+4536ru+12600r+4320u+3808=0.           (1)

Every subgroup of order3 on a smooth complex elliptic curve is cyclic and
has nonzero points ±P, sharing one r-coordinate. The doubling argument in
the Hodge proof makes psi exactly the kernel condition. Formula(3) there
constructs its quotient. C says the smooth quotient has depressed constant0,
hence it has the supplied isomorphism to E_i. Conversely any degree-three
map between compact genus-one curves becomes an isogeny after translation;
its kernel supplies one of these r values. Thus this finite ansatz is complete
for the declared degree and normalized source family, not for all cycles.

The coefficient of u in C is `216(21r+20)`. At r=-20/21, the remaining
constant is nonzero, so solving for u loses no affine solution. After
substitution u=u(r), the exact identity is

    psi(r,u(r))=-8 F(r)/(729(21r+20)²),
    F=(9r²+30r-2)(43659r⁴+284256r³+504576r²+270336r-16384).

Both factors are irreducible over Q, squarefree, and coprime. Since the
denominator is invertible modulo F, the affine coordinate ring is exactly
`Q[r]/(F)` with u given by its explicit rational expression. In particular
the system is zero-dimensional, has length6 and has six distinct complex
solutions. There is no unexamined positive-dimensional component.

The eliminants, including their scalar factors, are

    Res_u(psi,C)=-512 F(r),
    Res_r(psi,C)=-20639121408 G(u),
    G=(48u²-49)(2614689u⁴+3205188u³+1178886u²-3237948u-3760799).

G is squarefree of degree6, so the six u values are also distinct. Checks of
the numerators after substituting u(r) show that F is coprime to
`u,u-1,u+1,f(r),b'-64/3`. These remove no solution; they certify respectively
the family normalization, source smoothness, non-two-torsion kernel and
target smoothness. The leading x-map pole coefficient `B=4f(r)` is nonzero,
so the declared map degree cannot drop by denominator cancellation.

## 2. Base-square collision is not a nonreduced map candidate

For `v=s²=4u²/(u²-1)`, exact elimination gives

    Res_u(G,(u²-1)v-4u²)=256(v-196)² H(v),
    H=4096v⁴+9828141056v³+1830438125952v²
      -9305755660768v+14143609118401.                   (2)

H is squarefree and H(196)!=0. There are therefore five distinct base
squares, but six labelled normalized candidates. The two roots
`u=±7/(4 sqrt(3))` both yield v=196, explaining the multiplicity2 in(2).
Their r roots are distinct; the affine system(1) is reduced. Forgetting the
u label would merge different map adapters. Conversely counting that
resultant multiplicity as two independent cycles on the same receiver would
be wrong. All five base squares avoid0,4 and the old degree1/2 loci, checked
by the gcd with `(8v+49)(512v²+2287232v-24910081)`.

## 3. Account for the entire projective boundary: 12 = 6 + 6

Homogenize psi and C to degrees4 and3 in `[r:u:w]`. At w=0 their leading
forms are3r⁴ and945r³. The only projective point at infinity is therefore
`[0:1:0]`; it is not a valid affine map parameter. Counting that one support
point as one candidate loses multiplicity.

In the chart u=1, let local coordinates R=r/u,W=w/u. The two equations are

    ph=3R⁴+32R³W+48R²W²+48R²W-64W²-128W³-64W⁴,
    ch=945R³+7560R²W+4536RW+12600RW²+4320W²+3808W³.

Their R-resultant is

    -20639121408 W⁶ (49W²-48)
       (3760799W⁴+3237948W³-1178886W²-3205188W-2614689).

The factor after W⁶ is a unit at W=0. The resultant Bezout identity thus
implies W⁶ belongs to the localized ideal at (R,W). Adding W⁶ loses no
local information. The exact reduced lexicographic Gröbner basis of
`(ph,ch,W⁶)` is

    R³+(24/5)RW+(416/21)W²,
    R²W-(40/21)W²,
    RW²,
    W³.

This ideal is supported only at (0,0), and its standard monomials are
`1,R,R²,W,RW,W²`. The boundary intersection therefore has local length6.
There is no shared projective curve component, since the affine eliminant
is nonzero and the line at infinity is not a component of either equation.
Bezout's degree product12 is fully accounted for by six reduced affine
points and this length-six point at infinity. The independent local
algebra computation, not Bezout alone, verifies the lost multiplicity.

This is projective elimination/local algebra, not an asserted application
of the source's sparse BKK bookkeeping lemma: fixed Newton-polytope and
interior-support hypotheses of that lemma were not supplied. Its portable
discipline—account for boundary branches with multiplicity—motivated the
check, while the present receiver supplies its own complete proof.

## 4. Validation, hostile controls and reopening

`finite_audit()` checks both eliminants, the substitution identity,
irreducibility/squarefreeness, all exceptional gcds, the base projection,
the boundary resultant, the entire local Gröbner basis and dimension6.
The adjoining map checker verifies coordinate equations and rejects fake
degree/kernel/differential data. Counting only F2 would miss four actual
maps; counting only distinct base squares would miss one label; counting
only infinity support would give the wrong total7 rather than12.

Authority is a written bounded classification plus exact algebraic checks,
not a formally verified general solver. Reopen when the degree bound, source
family, target, normalization or coefficient characteristic changes. Root
choices needed to normalize the target to E_i are finite labelled covers,
not additional normalized kernel-coordinate candidates. Unbounded cycle
completeness and the general Hodge benchmark remain outside this census.
