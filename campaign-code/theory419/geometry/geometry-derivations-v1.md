# Theory419 geometry: equations, original crystals and actual boundary data

This advisory packet starts at closed418 commit
`5f4fffb22c02abff9ec1a779f8edad3a183b914f`. The root's frozen419 role portfolio
contains all26 assigned tests and their literal/source/discovery consumers.
The fresh blind gate was released before corpus searches or new source reads.
No atlas mutation, native admission, whole-parent closure or Lean theorem is
performed here. Repeated use of a result by several consumers is one family.
The older root-qualified418 results, including compact NS boundary charts,
remain inputs rather than missing operands. Finite formal computations remain
finite; geometric comparison statements are explicitly separated below.

## Complete equations for the actual P15 quotient ideal

Let A be the actual418 quotient by the matched diagonal H=(Z/2)^2 of the three
elliptic factors, with the original field K=Q(c,zeta3), c^3=3, and complex
place. Its sixteen invariant sections give the proved closed immersion
A→P15 with descended L of type(1,4,4). The old exact degree2 and degree3
multiplication maps have ranks128 and432. We now compute degree4.

Each factor's two diagonal quadrics eliminate the squares of coordinates0,1
as linear combinations of squares2,3. These monic disjoint reductions give
an actual basis of the factor section ring. Form all3876 products of four of
the sixteen sections and reduce them. The output is a1024 by3876 coefficient
matrix. At the split good place over103, with the saved residues of c,zeta3,
its1024 saved pivot columns have a nonzero determinant. Every actual factor
minor used for reduction remains nonzero at that place. This proves full row
rank over K: a minor with nonzero reduction cannot vanish in K. A deficient
modular rank would not establish deficient characteristic-zero rank.

For i:A→P15, i_*O_A is4-regular: H^j(A,L^(4-j)) vanishes for j=1,2,3
by positive-line-bundle cohomology on an abelian variety, and higher groups
vanish by dimension. Castelnuovo–Mumford multiplication, with its exact
coefficient/embedding hypotheses, therefore propagates surjectivity from
H0(L^4) onward. Together with degrees2,3,4 this proves normal generation of L.
The full section ring of an ample line bundle on the smooth A is normal, so
this is a projectively normal embedding.

Its ideal sheaf is5-regular. H1(I_A(4)) vanishes by the degree4 surjection;
H2(I_A(3)), H3(I_A(2)), H4(I_A(1)) identify with the positive-twist
H1,H2,H3 on A and vanish. All higher groups vanish (the ambient projective
space groups in the relevant twists vanish). Consequently the homogeneous
saturated ideal is generated in degrees at most5. In contrast, I_A is not
4-regular, since H4(I_A)=H3(O_A)=K. The executable records this hostile.

The regularity bound gives a finite test for whether the already saved equations
are complete. Let J be generated over K by the exact original8 quadrics and384
cubics; their exact substitution certificates from418 prove J is contained in
the saturated ideal I_A. At the same good prime103, the embedded Singular
Groebner computation has269 elements, maximum degree4. Its Hilbert series
has dimensions128,432,1024,2000 in degrees2,3,4,5, respectively. The full
modular Groebner basis is retained for inspection.

In each degree, the localized coefficient matrix presenting J has rank over K
at least its rank after reduction. Thus dim_K(S/J)_n is at most its modular
value16n^3. Exact containment J⊂I_A gives the reverse inequality because
projective normality has already identified dim_K(S/I_A)_n=16n^3. Therefore
J_n=I_A,n for n=2,3,4,5. There are no linear equations (the sixteen original
sections are a basis), and I_A is generated in degrees at most5. Hence J=I_A:
**the original8 quadrics and384 cubics are complete saturated equations in
characteristic zero.** The modular computation alone would not establish this;
exact containment and regularity are essential. In particular the fact that
a modular Groebner basis has degree4 does not assert a characteristic-zero
Groebner degree bound. The quadrics-only hostile has degree3 quotient dimension688 modulo103.
Eight quadrics have at most128 independent linear multiples, so this equals
the lower dimension bound816−128 and proves their characteristic-zero rank
is exactly128. Thus precisely384−128=256 additional cubic generators are
necessary. Selecting an explicit minimal subset and its syzygies remains.

The actual degree is L^3=6·16=96 and Hilbert polynomial16n^3. Original134/Work2
markings and the distinct coupled fivefold polarization(1,1,2,6,24) still
require their own maps.

Source inputs are the current corpus regularity lead2609.32751, whose broader
unitary/logarithmic theorem is not transferred, and the exact regularity
lemmas33.35.10–12 at https://stacks.math.columbia.edu/tag/08A2. The locally
pinned page and source spans record these dependencies. The finite-field rank
constructor implements the missing finite prerequisite on the actual receiver.

## Original A5 and J7 crystalline matrices modulo81

For d=5,7 put C_d:y^2=x^d−1 over Z3. This is a smooth proper hyperelliptic
curve after its usual infinity chart: d is a3-adic unit and f,f' have no
common root modulo3. Keep the original417 Cech basis

    omega_i=x^i dx/y, 0≤i<g;
    eta_j=(omega_U,j,omega_V,j,h_j), h_j=y/x^j, 1≤j≤g,
    omega_U,j=(d−2j)x^(d−j−1)dx/(2y).

These are integral Cech classes: dh_j=omega_U,j−omega_V,j, with
omega_V,j=−j x^(-j−1)dx/y regular in the infinity chart. The h_j give the
usual basis of H1(O_C), so the omega_i and eta_j are the full integral de
Rham lattice, not an arbitrary isomorphic gauge. Their cup matrix is−2J;
Res_infinity(x^(i−j)dx)=−2 delta_(i,j−1), and same-half cups vanish by their
characters. The scalar−2 is a3-adic unit.

On the affine open removing the Weierstrass points, the good-reduction
Frobenius lift is

    x↦x^3,
    y↦y^3(1+3x^d/(x^d−1)^2)^(1/2).

The induced pullback of x^i dx/y is the convergent sum

    sum_(k≥0) 3^(k+1) binom(−1/2,k)
        x^(3i+2+dk) dx / y^(3+4k).

Kedlaya math/0105031v2 section3 supplies this weak-completion lift and pole
reduction framework. The initial finite probe preceded the complete external
source read; no retrospective source credit is assigned to that initial code.
The later guarded constructor and precision/comparison work use the pinned
source. Standard good-reduction rigid/crystalline and smooth proper deRham
comparison remains an imported theorem dependency, not a formal proof here.
The anti-invariant part is the proper H1: the removed branch-point residue
classes are invariant under the hyperelliptic involution.

The first program performs exact rational vertical reduction using

    d(S/y^(2s−1))=(S'f−(2s−1)Sf'/2)dx/y^(2s+1),

then horizontal reduction by d(x^j y). It conjugates from the affine basis
to the displayed Cech basis by the explicitly saved C matrix. C or C^-1
can contain a single factor3; this is retained in the precision bound.

A separate program reconstructs every one of the18 terms by a closed scalar
formula. Write m=3i+2+dk=r+ld, a=(r+1)/d, s=2k+1. The exponent r never
equals d−1 for the admitted basis. In the one-dimensional character space,

    [x^m dx/y^(2s+1)] = R(a,l,s)[x^r dx/y],
    R=(a)_l/(a−s+1/2)_l · (a−s+1/2)_s/(1/2)_s.

This follows successively from the exact differential above and f=x^d−1.
For k≥1, s≥l and cancellation rewrites R as

    (a)_l (a−s+1/2+l)_(s−l)/(1/2)_s.

This also gives a transparent all-tail bound. Each numerator is a product
of an arithmetic progression whose step is a3-adic unit; at modulus3^j it
contains at least floor(length/3^j) divisible factors. The odd denominator
progression of length s contains at most ceil(s/3^j), and no factor divisible
by3^j once3^j>2s−1=4k+1. At each j the excess denominator valuation is at
most2. Since binom(−1/2,k) is3-integral, after the Cech basis change each
term has valuation at least

    k−2 floor(log_3(4k+1)).

For k≥18, 3^floor(k/3)>4k+1: check18,19,20 and propagate by adding3.
Therefore every omitted term has valuation at least6. Exact reduction of
the first18 terms consequently determines F modulo3^6; the service reports
only modulo3^precision for1≤precision≤4. This is an all-tail argument,
not a claim from numerical stabilization.

The original mod3 matrices agree with417. The independently reconstructed
F modulo81 satisfies F^t J F=3J; V=J^-1 F^t J satisfies FV=VF=3I. Changed
valid inputs include both genera and lower precision. Five hostile requests
reject unsupported genus, prime, precision, marking and boolean genus.
The literal public invocation is

    bash campaign-code/theory361/run-python.sh \
      campaign-code/theory419/geometry/hyperelliptic_cech_service_v1.py request.json

with request {"genus":2,"precision":4,"prime":3,"basis":"original-cech"}.
This is a standalone constructor, not native composition or registry admission.
It replaces the old “unknown coefficientwise mod9 lift” subclause. Arbitrary
precision, an actual Hermitian target embedding/map, original physical95,
filtered/PD/Nygaard and solid comparisons remain pending.

## A real second-length obstruction from the AS3 deck producer

The peer integral419 packet gives the actual special-fiber AS3 dagger deck
matrix T modulo9, with T^2+T+I=0 and commutation with original F,V. We retain
its scope: no algebraic deck lift on the characteristic-zero proper model.
Using the new original A5/J7 matrices, solve all linear equations over F3

    X F_AS3=F_target X,  X V_AS3=V_target X,  X(T−I)=0.

For each target the solution space has dimension3; saved basis maps have
ranks2,1,1. These are actual finite module maps, not geometric correspondences.
Every nonzero such mod3 map fails to lift to a deck-invariant map into a free
trivial-deck Z/9 target. Indeed XT=X implies

    3X=X(1+T+T^2)=0,

so every entry of X is divisible by3 and its mod3 reduction is zero.
This is a new receiver-local coefficient-length obstruction, applying also to
any free trivial-deck target in the C11 linear return setting. It does not
exclude maps with nontrivial target deck action, nonequivariant maps, isogenies
of the underlying isocrystals, or the still-missing original filtered maps.
The old a-number distinction (AS3 two versus J7 one) is retained, not used as
a substitute for these actual linear equations.

## Actual four same-W reciprocal overlaps

The exact universal418 quadratic change formula was missing actual chart
coefficients. At each finite branch of the same D→Eplus we now construct
those coefficients formally from the literal normalization equations.
Keep c^3=3 and alpha^2=3. Let q=T−2=z^2 and set

    r=1+z^2/2+z sqrt(1+z^2/4), u=c r,
    v=v0 sqrt((u^3+1)(u^3+9)/v0^2), v0=±4alpha,
    x=(u^3+5+v)/2, t=t0 sqrt(x/t0^2), w=u t.

For v0=4alpha use t0=±(alpha+1); for v0=−4alpha use t0=±(alpha−1).
No redundant radical is adjoined. These series satisfy the actual equations
T=u/c+c/u and w^3=t(t^2−1)(t^2−4). Extract

    t=t_even(q)+z t_odd(q), w=w_even(q)+z w_odd(q).

Both t_even(0) and t_odd(0) are nonzero. The reciprocal coordinate is exactly

    1/t=a(q)z+b(q),
    a=−t_odd/(t_even^2−q t_odd^2),
    b=t_even/(t_even^2−q t_odd^2).

The saved four actual coefficient series and the connection dC C^-1, with
C=[[1,b],[0,a]], are verified through z-order13. They feed the inherited exact
resolution chain maps and Atiyah gauge identity from2102.05016v3. The
nonconstant b term is essential. This is finite formal data at the four
actual branches, not a complete global algebraic Cech cover. The six old
nonfree stalks, t0/infinity, slope collisions and eight double points still
need their maps before global Ext,d2 or reduced semiregularity can be claimed.

## Actual CM11 open boundary and horizontal exceptional functions

On C11^2, C11:y^2=x^11−1, the function f=x(P)−x(Q) has divisor

    Delta+Gamma_iota−2(C×infinity)−2(infinity×C).

At each of the eleven finite Weierstrass points the two zero curves meet
transversely: in uniformizers x−a is a unit times a square, giving distinct
linear factors after a unit change. At infinity choose formal parameters
with x(P)=u^-2,x(Q)=v^-2. Then

    f=(v^2−u^2)/(u^2v^2).

The first blow-up v=u t gives f=(t^2−1)/(u^2 t^2); its exceptional has order−2.
At t=epsilon, epsilon=±1, put t=epsilon+z. The next two charts z=u w,
w=u r give successively

    f=w(2epsilon+u w)/(u(epsilon+u w)^2),
    f=r(2epsilon+u^2 r)/(epsilon+u^2 r)^2.

Thus each branch adds one exceptional of order−1 and one horizontal
exceptional of order0. The latter carries the actual nonconstant function
2epsilon r. The complementary charts are also checked and have no residual
base point. There are five blow-ups in total. The total boundary is SNC;
zero-order horizontal components remain part of the resolved map data.

For Kummer modulus n=8, each divisor of order m has residue m mod8 and
inertia n/gcd(n,m). In particular order0 does not allow deletion of the
horizontal functions ±2r. The standalone checker accepts n2,4,8,16 and a
retained orientation sign, executes changed cases, and rejects wrong moduli
or signs. Nonzero original residues reject a compact H1 lift.

The source2610.00289 zero-pole mechanism is executed on reciprocal orders
(a,b)=(2,1), with changed (3,1),(5,2),(7,3). Put c=a−b,e=gcd(c,a),
a'=a/e,c'=c/e and choose s,t with sa'+tc'=1. The matrix
[[c',a'],[−s,t]] has determinant1 and explicitly transforms the Kummer
monomials, with the saved integer inverse. The source's motivic cancellation
is not a localization cochain nullhomotopy. The remaining original55
Kummer/Bockstein chains must retain these exceptional functions, orientations,
Tate twists and weighted Gysin maps before detector D or an integral preimage
can be evaluated. The compact418 H1(1)→H7(4) maps remain valid inputs.

## Integral fixed-determinant groupoid on the moment circle

Let E=E11 and delta=Ad(T)−1 for T=I+gN. The integral trace homotopy fiber
from418 deformation-retracts onto the cellular sl2 complex. Explicitly

    P0(A)=A−tr(A)E,
    P1(B,z)=B−tr(B)E−z delta(E),
    h1(B,z)=zE, h2(t)=(tE,0).

Inclusion i is the evident trace-zero inclusion and direct substitution gives
Pi=id, id−iP=dh+hd. All entries are integral; division by2 is unnecessary.
Changed g1,2,3,5 Smith calculations retain the torsion g and2g.

The actual formal representation groupoid has objects

    M=[[1+x,g+y],[z,(1+(g+y)z)/(1+x)]]

and determinant-one conjugation arrows. Here1+x is a formal unit and the
formula describes every matrix reducing to T. Its tangent, identified by
T^-1 dM, is sl2; gauge differentiation is the cellular delta with the retained
left/right convention. This supplies an exact nonlinear fixed-determinant
comparison, including determinant and conjugation, rather than only its
cohomology groups. It does not supply an integral dgLie/L-infinity transfer,
ambient Floer object, brane/quilt/Novikov data or the six physical insertions.

## The Abel cusp slice has genuine higher-order obstructions

For the actual Ferrand family F=y^2−sxy−x^3, the retained Abel sheaf has
matrix factorization with curvature−(F(x,y)−F(a,b)). Keep the parameter
condition b^2−sab−a^3=0. Write a=Ae+A2e^2 and b=Be+B2e^2. The coefficients
of e^2,e^3 are

    B^2−sAB,
    2BB2−s(AB2+A2B)−A^3.

At the cusp s0, the second obstruction forces B0 on a reduced field; then
the third is−A^3. Thus the b tangent fails at the second order and the a
tangent survives that order but fails at the third, irrespective of the
second correction. The actual normalized arc a=e^2,b=e^3 is a same-curvature
family to every order and starts only at order2. At changed node s2 the
tangent cone is B(B−2A), with two distinct lines. This implements the
1101.5847 same-curvature guard on actual changed jets. Scalar rigidification
cannot remove this parameter equation. This is the Abel slice, not a proof
that its presentation is the entire compactified Jacobian, and does not erase
elliptic Picard0, theta/base lines or the original15/6 maps.

## Cubic fifth order and the CM construction boundaries

The actual cubic329 support's eight fixed-cubic tangent directions have
vanishing fifth-order obstruction. The exact determinantal equation is
expanded recursively with the same fixed rational right inverse used for
lower orders. Every homogeneous quintic coefficient is tested via the792
integer simplex nodes sum c_i=5. Newton interpolation on that affine
hyperplane is unisolvent for homogeneous quintics in eight variables.
All792 obstruction vectors vanish; actual basis fifth corrections are saved.
This does not prove all-order smoothness or an outside-span H4 class.

For CM19, the earlier normalizer calculation is now exhaustive for curve
automorphisms. The reduced automorphism group of the genus18 hyperelliptic
curve is finite in PGL2(C). The finite subgroup classification gives cyclic,
dihedral,A4,S4,A5. Its element of order19 excludes the last three, whose exact
order spectra are independently computed. In either remaining group the
order19 subgroup is unique and hence normal. Therefore every reduced
curve automorphism lies in the already computed normalizer. The coefficient
conditions a^38=1 and(2−4lambda)(a^19−1)=0 give reduced group orders38 away
from lambda1/2 and76 at that harmonic fiber; lifting adds the hyperelliptic
kernel2. The squarefree domain excludes lambda0,1. This closes the proposed
non-normalizing curve-automorphism escape, but arbitrary Jacobian
correspondences, endomorphisms, the required E-stable marked factor and
height bounds remain. The finite PGL2 classification is an imported standard
theorem, verified against primary lecture material; the GAP spectra alone
are not a classification proof.

For CM15, the new bounded attempt allows arbitrary product carriers C5^2×Z
mapping to the simple original CM fourfold X15. Every such map factors through
Alb(C5^2)×Alb(Z)=J5^2×Alb(Z). Since dim J5=2 and X15 is simple of dimension4,
Hom(J5,X15)=0. Thus the map is independent of the C5 coordinates. Graph
pushforwards through the actual C5^2→Km(J5) cannot create a nonzero requested
transcendental H2 image. The same applies to rational maps after smooth proper
resolution, using extension of maps to an abelian variety. A target containing
J5 is a hostile counterexample to the unrestricted statement. General
codimension-two correspondences on S×X15, especially nonproduct carriers or
families of surfaces in X15, remain open, together with all four signed
H2 images and eight(2,1,1) targets.

## Central function descent on the actual NS tower

The root419 compact cells realize the embedded nonzero eta in Pic0(M25)[2]
and the Prym anti-lattice with induced polarization type(2^24), conditional
on the root's independent admission. Use the actual central field extension
h^2=Q=r/y. Its involution changes h to−h, hence the rational function
(A+Bh)/(C+Dh), with nonzero norm denominator, has even and odd parts

    (AC−BDQ)/(C^2−D^2Q),
    (BC−AD)h/(C^2−D^2Q).

It descends precisely when BC−AD=0 in the actual base field. On the inherited
coefficients, c=sm^2 Q descends, g=(a−1)Qh does not, and g^2 descends.
A cancellation test shows why inspecting only the numerator's parity fails.
Multiplication by a nonzero base scalar cannot make an odd function descend.
The nonzero embedded eta independently prevents trivializing the half-divisor
line of Q, despite all compact valuations of Q being even. This is a real
Picard0 obstruction, not just an abstract group order. The source33491
cyclic marking action and compatible-chart mechanism is adapted; its affine
Picard theorem is not applied to these proper curves, and the rationalization
and actual eta argument are local work.

The new root branch-compatible Haar maps act on these same compact cells;
their H1 ranks2,10,26,50,98 and detail ranks8,16,24,48 are actual candidates
pending independent review. They do not compare original18/84/134 markings,
turn the Prym dimension24 into the octic rank24, or provide a geometric period
operator. Original174/312 higher function compositions still need evaluation
through this parity criterion and full-group descent, with compact divisors
and Chow data retained.

For the octic consumer, root419 proves a candidate exceptional-sector
exclusion and rational inverse Gamma_*/64 on the original selected rank24
sector; analytic419 supplies an actual horizontal degree6 deRham map. The
actual quotient differential has two nonzero holomorphic characters, and its
graph tensor with the two Tate surface characters produces four nonzero
selected characters. The root's two signed equation cycles consequently span
the rational curved Hodge plane V1, using the inherited294 exhaustion of the
flat Hodge plane. Geometry consumes these exact interfaces without duplicating
research credit. The exact invertible2x2 change of coordinates to the named
original V1 vectors, original24 period/Pham normalization, integral saturation
and bad-fiber extension remain required. This is stronger than unspecified
nonvanishing, while remaining short of a marked inverse algorithm.

The root's distinct remaining-conic-pencils pass reached an exact degree1
subresultant for49/65, but evaluation still entered an implicit QQbar
compositum and exhausted the fixed1GiB PARI stack. No I2 or transversality
result follows. The unchanged pencil predicates remain open, with the actual
relative Kummer tower or a verified integral good-reduction place as reopening
operands. This bounded computational failure does not weaken the separate
nonzero-octic-cycle proof or establish any negative geometric theorem.
