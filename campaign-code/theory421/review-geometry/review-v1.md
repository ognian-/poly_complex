# Theory421 independent geometry review

The 26 current records are acceptable as scoped advisory results after the
version-identity correction described below. No record closes a broad parent.
The octic marking is consumed provisionally here: its compact-intersection proof
belongs to a separate root review. The ordinary de Rham/PD statements are peer
inputs, not independently re-proved by this geometry review.

## Independently reconstructed mathematics

The mixed ideal was reconstructed over its actual field
`Q(zeta3,c), c^3=3`. Its eight quadrics are monic in distinct square variables,
with tails in the last eight variables. This proves the claimed free rank-256
quotient over the last-variable polynomial ring and its regular sequence. I
independently checked the 256 cubic residues are linearly independent, all
2,304 stored non-Koszul relations vanish on the original generators, and their
cubic coefficient vectors are independent by a separate sparse elimination.
A separate elimination on all 4,096 reduced linear multiples gives rank 1,792.
Consequently the degree-four relation dimension is

`8*136 + 256*16 - (8*136 - 28) - 1792 = 2332`.

The 28 Koszul relations fill the remaining independent summand. Cubic residue
independence and the regular sequence exclude lower-degree first syzygies, so
these degree-four rows are minimal. A deliberately changed relation coefficient
fails the polynomial identity. No higher-degree resolution is inferred.

The cubic equations were solved anew, and all ten vanish after substitution.
The equation `d(1+t0+t1)=1`, `d=1+3t5`, makes the full equation scheme the
stated eight-variable localization; `t5=-1/3` is impossible. All three separate
flat-open tests (a five-minor, a hyperplane rank-two minor, and the quadric
independence minor) are nonzero at the origin. The author's flatness argument
is valid: rank-six coefficient maps give the generic Segre cone; rank-five
maps give a rank-two bilinear hyperplane section, a projective-line bundle over
`P1`, hence an integral cone. The kernel coordinate preserves primality. The
quadric is outside the degree-two ideal span and is a nonzerodivisor. The
Hilbert--Burch resolution followed by its quadric mapping cone is fiberwise
exact with fixed degrees, so the family is flat on this sufficient open.
Each fiber's coordinate ring is Cohen--Macaulay of dimension three and has no
irrelevant-ideal torsion; thus these homogeneous ideals are saturated. This
does not identify the maximal flat locus or prove global Hilbert-map injectivity.
The four recorded Hilbert polynomials all equal `3t^2+2t+1`.

The saved alternating ternary operation was checked independently as a table
over the polynomial ring, without using its contraction constructor. All 216
tensor identities and 432 adjacent graded-skew identities hold. Every scalar
coefficient is in `Z[1/2,g]`, so specialization at zero is justified by a
polynomial identity. The intermediate inverse of `g` does not survive in the
answer, but the denominator two does. This proves arity-three data only.

Exact finite-field character sums independently reproduce the A5, J7 and C11
Weil polynomials. For the actual AS3 curve, the trace-zero criterion for
`v^3-v=y^4-y^2` independently gives the six counts and its factorization.
On A5, the correct scalar equation is **`k^2=-2`**, with `k=1 mod 3`.
Since `(F+V)^2=6`, `B=(F+V)/k` satisfies `B^2=-3`, and
`sigma=(B-I)/2` satisfies `sigma^2+sigma+I=0`. A changed precision-nine
calculation checks both F and V commutation, selfadjointness and failure of
polarization preservation on the original basis. A positive sign in `k^2`
would invalidate the argument.

All eight J7 square-root polynomials were separately checked modulo `u^6+27`,
and each has a nonintegral matrix entry using independently requested
precision-seven original-basis matrices. Their denominators have valuation at
most three, so the residue obstruction is stable under the remaining precision.
Squarefreeness makes the Frobenius centralizer the product of the three
quadratic fields; each admits exactly two roots of `-3`, so the eight candidates
are exhaustive. C11's Newton polygon has vertices `(0,5),(5,1),(10,0)`.
Each slope factor has degree five, and a root valuation denominator five forces
its minimal polynomial to have degree at least five. These factors are thus
irreducible, and neither degree-five centralizer field contains a quadratic
subfield. Both obstructions retain their original F3-commuting scope.

The actual same-W norm identity and both infinity equations were independently
checked. Newton valuations give two roots of valuation `-3/2` and two of zero
at one infinity; the other has two of `3/2` and two of zero. The signed simple
Hensel roots after `q=r^2` are exchanged by `r -> -r`: there is one ramified
normalization point and two unramified points over each infinity. The fake
finite pole is removable. No global ambient Ext calculation follows.

The conductor norm `b(b-sa)`, its double cusp boundary, and the node translation
`Lprime=L(ps-p0)` are correct. The normalized Poincare family and its line
quotient are flat over the parameter base, so the kernel is flat and the exact
sequence survives arbitrary base change. This constructs the parabolic family,
not a complete compactified-Picard or stack presentation. Elliptic Picard data
cannot be discarded using the source's rational n-gon classification.

The CM15 double-cover obstruction uses Kodaira vanishing on a smooth projective
fourfold in characteristic zero and the original simple fourfold target. It
does not apply to an arbitrary larger Albanese carrier. The CM19 same-norm Prym
return vanishes by the projector identities; an additional degree-seven exact
check confirms the mechanism, while independent correspondences remain open.
For CM11, `2` has order ten modulo eleven and is unramified in the cyclotomic
field, so the arithmetic valuation survives. `x^8+1` has no root in that field.
These are source Kummer detectors and do not construct the target localization
homotopies. The NS form multipliers follow directly from `v_j=r t_j/s^2`; the
meromorphic differential descent does not imply descent of the original odd
function or its Chow data.

## A useful extension refinement

The AS3 eigenvalues are `sqrt(3)*zeta24^a`, with exponent multiset
`[6,18,10,10,14,14]`; A5 has `[3,9,15,21]`. These roots are verified exactly
in `Q(zeta24)`. Thus equality after the nth Frobenius power depends only on
`n mod 24`. Checking the complete residue system proves, for every positive n,
that the common characteristic-polynomial degree is zero unless eight divides
n, two if eight divides n but twenty-four does not, and four if twenty-four
divides n. This upgrades the author's bounded 1..24 observation to an exact
all-extension criterion. It still supplies no integral O-equivariant map,
polarization comparison, filtered lift or original quotient marking.

## Source use and authority

I read the pinned primary spans in 2609.23527v1 (contractions and nonstrict
ternary relations), 2609.17513v2 (Hilbert alternating sums versus actual syzygies)
and 2609.17103v1 (base-change exact normalization kernels). The independent
polynomial/table/kernel reconstructions above test the receiver adaptations;
none imports the sources' full formality or rational-Picard conclusions.
This remains mathematical review with exact computational witnesses, not Lean
verification or native atlas composition.

The only required publication correction found is version identity: all 26
sealed geometry records still have `t420-geometry-*` IDs and a shared comparison
sentence says `current420`. Preserve the seal and use an explicit new version
or root identity overlay assigning `t421-geometry-*` and identifying these as
Theory421 results. This is a provenance correction, not a mathematical change.
The legacy `field=Q(g),g!=0` in the intermediate ternary receipt is already
qualified by `moment-coefficient-refinement-v1.json`; that later qualification
must remain attached to the callable service.

Two small reviewer execution issues were corrected before sealing: the J7
stored variable `x` needed conversion to the review ring variable `u`, and
Sage multivariate polynomials use `reduce` rather than `rem`. Neither failure
was a mathematical counterexample.
