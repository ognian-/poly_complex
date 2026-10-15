# Independent mathematical review A — Theory420

This is an advisory review of the 26 sealed geometry records and five root
records at baseline `191b700b93f7664efd79846b702bb1d4b70f29a7`. It does not
promote atlas claims. All 31 records receive a family-level and receiver-level
adjudication in `per-record-adjudication-v1.json`. Shared derivations are one
mathematical family. The whole set of 31 proofs was not independently
reconstructed. No formal proof or native composability is inferred.

The geometry seal's 115 file hashes agree. Its advisory packet has the supplied
SHA256 `b58c19da4a8e8ca5597054cefcca10478addb05a6cf9c8a1f4cfd18e61329be3`.
Root records v3 and the corrected octic phase/proof v2 are the reviewed versions.

## Cubic329: the geometric step is valid

I independently rebuilt the matrix minors, the quadric, all 81 parameter
directions, the fixed-cubic differential, the normal tangent map, and direct
substitution of the saved 18-dimensional slice. The full derivative has rank55;
the restricted derivative has rank10; all 46 annihilator polynomial identities
hold. Both the full normal tangent image and the slice tangent image have rank8.
The outside-slice directions0,24 give the nonzero cokernel value2930334/860275.

The independent reconstruction also verifies that the original minor ideal has
height2, its two oriented Hilbert–Burch syzygies are exact, and
`(I_minors:Q)=I_minors`. The minor ideal is perfect by Hilbert–Burch, and the
quadric is regular on its quotient. The associated mapping cone therefore
resolves the surface. The same complex exists over the parameter base. At
points above the origin it specializes to an exact complex of flat modules;
the local flatness criterion for a finite complex gives flatness of its
cokernel. The flat locus is open, and projectivity permits shrinking the base
around the origin. Fixed graded shifts then give the original Hilbert polynomial.
This uses the hypotheses of [Stacks Lemma10.99.5](https://stacks.math.columbia.edu/tag/00MD),
which I checked in the source body; this is a written scheme-theoretic argument.

The ten restricted equations have surjective derivative, giving a smooth8D
germ Z. Its tangent map to Hilb(X) is injective. Thus it is unramified and
quasi-finite at the point, so the Hilbert local dimension is at least8. Its
embedding dimension is exactly8, hence its local ring is regular. Characteristic
zero gives smoothness. This discharges the previously requested independent
flatness/Hilbert-germ review, under the retained original identification of the
normal tangent with Hom(I,O_T). All surfaces in this germ retain class3h²−scroll.

New strengthening: the actual restricted polynomial coefficients have degree2,
not merely degree at most3. The cubic terms vanish identically on the saved
slice. This has an independent receipt and may be recorded as a scoped
discovery. It does not assert a rational parametrization or a different H4 class.

The source2609.18507 Condition(A) explicitly requires H1(N)=0. The retained
h0=8 and chi=7 imply h1=1+h2≥1, so that source shortcut is rejected. Its failure
does not obstruct the different successful closed-slice argument.

## NS tower and actual Cartier kernels

Independent monomial reduction verifies the elliptic-field symmetric identities,
the quartic for y, all three inverse identities, and the wrong-product-sign
residual32Ly. Power-series expansion at every infinity point verifies the
orders(1,−2,−2) and their permutations. The three compact parity rows have rank3.
Kummer degree and tame local ramification therefore give genera5,13,25 over
the elliptic curve; this is not the invalid even-divisor-implies-square converse.

I reconstructed all144 initial labels using direct sign enumeration of t0,t1
and t2=−1/(t0t1) at a=2, rather than the author's inverse-formula label algorithm.
The original outward intervals pick unique choices. Their partitions match
all retained blocks of sizes16,8,4,2. The inherited connected regular cover and
the distinct values/known field degrees justify the global subgroup-field
identification. Original interval certification and connectedness are necessary
inherited inputs, not reconstructed here.

On C13, the eighteen points above a=0 and six infinity points give
D_a=sum P−3sum I and div(a)=2D_a. Nontriviality follows from the Kummer rank3
argument. On C25, the36 zero points and18 low/6 high pole points give
D_h=sum P0−sum Plow−3sum Phigh, with div(r/y)=2D_h. The low/high leading
polynomials and degrees are independently checked. Nontriviality of D_h uses
the inherited connected central double cover. Pullback trivializations r,h and
the uniqueness of the nonzero étale pullback-kernel class identify the retained
characters. These are Cartier classes on smooth normalizations, not projective
Jacobian torsion ideals. The source17703 proof uses smooth covers, principal
polarizations, norm/pullback duality and the connected Prym; these hypotheses
are respected.

The changed descent assertions are correct: the genus25→13 involution fixes y,
changes r, and therefore negates c=s²r/y and g²=(a−1)²(r/y)³. For the norm,
Norm_K25/E(r/y)=a⁴/(9L⁴) and Norm(c)=a⁸/(9s⁸). A norm is not the descended
original function. The irreducible degree4 of y rules out y² in E.

## Octic normalization and finite ambiguity

The actual Fermat norm argument was read in the analytic receipt and reviewed
mathematically: the degree64 map to the w-plane cancels the differential1/64;
the complex-beta integral and Gamma duplication give H(v1)/H(v3)=2.
The actual d branch satisfies |d|²=sqrt2, so d v1 and d³v3 have equal norm.
Character orthogonality and degree16 then give each component weight8 relative
to the elliptic norm. Equal abstract CM characters alone would not suffice.

I independently evaluated the selected tensor pairing using a Kronecker
pairing matrix, retaining its middle odd-degree minus sign. It gives192I2 on
the source and12288I2 after the inherited degree64 selected transfer. The
transfer is justified by the existing selected exceptional-kernel argument,
not generic degree alone. Its proof and the earlier nonzero-plane proof were
read because their normalization and projector assumptions are necessary here.

Against Gram96I2 this gives MᵗM=128I2. The actual cycle/projector denominators
are powers of2, and intersections against A,B divide by32, so M is dyadic.
The minimal-denominator square-sum argument forces each entry to be±8.
The retained automorphism cuts the eight signed Hadamard possibilities to four.
The corrected inverse is

    v0=(epsilon C0−eta C1)/16,
    v1=(eta C0+epsilon C1)/16.

The signs remain missing. No positivity or norm argument selects them. The
line-index wording correction reported by root is valid: scaling surface C
shifts the first line index, not the second; the coefficient depends on a+b,
so the phase conclusion survives. I did not replay the unchanged64-line phase
enumeration. The current root v2 uses the correct convention.

The relative-pencil factors multiply exactly to the literal catalog polynomial
in an independent check. Degrees are1,1,2,6,6. The author's factorization and
outward selector were inspected; their irreducibility computation and root
interval selection were not independently rerun. Unique interval nonexclusion
is valid here because the candidate is an exact root of the product. The
different degree6 factors do not yet give intersections or I2 fibers.

## Other geometry families and their guards

For the mixed threefold, I checked the selected128 linear quadric multiples
and256 cubics at a fresh good place151, z=118,c=131. Rank384 proves their
characteristic-zero independence, using actual denominator-unit specialization.
The inherited characteristic-zero dim(I3)=384 and full ideal generation then
prove the minimal8+256 claim. There are no degree3 relations. The Hilbert
function gives2332 degree4 syzygies. Independence of the eight quadrics implies
independence of their28 Koszul vectors;2304 more classes remain unprovided.
The original fivefold polarization and134 marking remain different receivers.

For same-W, I independently verified S=x+x' and N=xx' directly on the function
field v²=(u³+1)(u³+9), x' =4(x−1)/(x−4), and the claimed Eplus equation.
The quadratic splitting and reciprocal identity hold exactly. The auxiliary
square roots are étale only with n,tau invertible; the four finite branch values
satisfy that guard. T=−2, infinity, older nonfree stalks and full derived Čech
assembly remain. The source2102 trace result is for its actual dgLie model;
local gauge coefficients do not establish global Ext or semiregularity.

For original A5/J7, I reviewed the arithmetic-progression tail proof, including
the one possible3-adic basis loss. Its bound is greater than k/3 for k≥18,
so N=max(18,3m) works for every positive requested m. I independently reduced
polynomial differentials at changed precision6 modulo729 and checked agreement
with the public service and precision9 reduction. Wrong prime, changed marking
and boolean precision are rejected. Cap32 is operational. The good-reduction
MW/crystalline theorem and original Čech lattice remain inherited hypotheses.

For special-fiber actions, independent projective-linear enumeration gives
exactly5 reduced automorphisms for A5 and no order3. The J7/C11 enumerations
were reviewed at algorithm/receipt depth. Their exhaustive-triple argument is
valid over the algebraic closure because all branch points lie in the stated
finite field and three images determine the transformation. The polarized
Torelli consequence is distinct from arbitrary unpolarized Jacobian or
crystalline endomorphisms. The peer AS3 norm-zero donor is only consumed with
its separate receiver guards; this review does not independently prove it.

The conductor algebra directly gives norm a(a+sb), the smooth unit quotient
G_s and its associative law lambda+mu+s lambda mu. I independently checked
the symbolic law. The fppf kernel sequence follows from normalization/conductor
units; its elliptic extension need not split. Arbitrary-base-change group
formulas do not furnish the full compactified-Jacobian presentation.

For CM11, every one of the55 actual addition maps sends the infinity center
to0_J, since the Abel embedding is based there and group endomorphisms fix0.
Vertical divisor pushforward drops dimension. Each horizontal graph±2r maps
with degree1 onto{0_J}×square, a cubical degeneracy. This argument applies to
all55 maps uniformly;55 packets are not55 independent proofs. The source's
zero–pole cancellation uses SNC strata and motivic open-pair classes; it is
not an étale cochain nullhomotopy. The source Kummer residues±1 mod8 remain.

For the categorical bracket I obtained the symbolic Jacobiator−2g E12, which
includes all four samples g=1,2,3,5. The determinant correction tr(B)=a²+bc is
integral, whereas H²/2 is not integral over Z. This only rejects the stated
projected twisted cellular bracket, not all dgLie/L-infinity models.

For CM15, conditional on a smooth connected projective double cover of
S×P2 branched in2(H box O(d)), the eigensheaf decomposition and Künneth
prove H1(O_Y)=0. Hence Alb(Y)=0 and every map to the actual primitive CM
fourfold X15 is constant, causing dimension loss. X15 here is the dimension4
factor, not the full dimension7 J(C15). The calculation does not prove the
cover is nonproduct or that its abstract fibers vary. In particular d=1
smooth double-plane fibers are abstract quadric surfaces. Qualify the prose
to allow nonproduct branch data without asserting nonisotriviality; the
Albanese obstruction itself is valid and does not need that assertion.

For CM19, in the actual dihedral graph algebra E+Es, commuting with zeta19
forces b(zeta19^-1−zeta19)=0 and hence b=0. Its E-centralizer is the fieldE,
so there is no nontrivial E-linear idempotent in this producer algebra.
The reflection projector is non-E-linear. This is a bounded algebra obstruction,
not a nonexistence theorem for extra Jacobian correspondences or CM factors.

## Literal completion and remaining predicates

The exact discovery handoff `/questions/988`, id`t419-geometry-cubic-successor`,
asks for all-order integration **and** independently marked outside-span
supports/objects. Consumers19,23,76,78 now have the first operand completed;
the conjunction remains pending. Legacy binding facet
`t366-literal329-vertical-plane-incidence` requires other families and actual
marked target pairings and is not closed by same-class motion.

The original tests83,88,89 conjoin intermediate quotient equations with
integral product-isogeny kernels and original marking/period comparisons.
The matched normalized curve equations and actual two Cartier kernels are
completed operands. Projective Prym/Jacobian ideals, full addition-kernel
equations and original comparisons remain. None of these full conjunctions
is closed. The per-record file preserves every supplied remaining operand
and explicitly marks the cubic geometric-review subclause as completed.

The only corrections requested are bounded wording qualifications and current
operand precedence. No mathematical rejection of the scoped core results was
found. Root retains sole publication/promotion authority.
