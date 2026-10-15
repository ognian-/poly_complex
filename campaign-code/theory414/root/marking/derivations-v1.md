# Theory414: functions and family markings

Root derivations, pending fresh independent review. All fixed-fiber statements
use the original smooth double sextic

    S: V²+u⁶=tz(t²−z²)(t²−4z²)

in P(1,1,1,3), the retained complex place, the actual integral NS marking,
and the precise curve labels of the409 catalog and413 opposite-sheet extension.
The hyperplane class h is ample and h²=2. The surface avoids the singular
vertex of the ambient weighted projective space, so the sections below are
sections of genuine line bundles on S.

## Completing all principal relations on the48-divisor receiver

Put B=(t²−z²)(t²−4z²). Four weight-five sections satisfy

    (tzV+i u³(t²−2z²))(tzV−i u³(t²−2z²))=B(u⁶+t³z³),
    (3tzV+i u³(t²+2z²))(3tzV−i u³(t²+2z²))=B(u⁶+9t³z³).

These identities hold in the coordinate ring of S. Direct substitution in
the actual ideals of the12 branch curves and both sheets of the six tau
conics gives, in the displayed order of factors, supports

    102,105,108,111,174,175,176;
    103,104,109,110,96,97,98;
    102,104,109,111,177,178,179;
    103,105,108,110,99,100,101.

Each support consists of four degree-one branch curves and three degree-two
conics. Their primality, distinctness and geometric NS coordinates are
retained inputs, checked against the literal equations. Each occurs at least
once, by substitution. Their total h-degree is10, equal to h·5h. Any further
component, or higher multiplicity on a listed component, would contribute
strictly positive h-degree because h is ample. Thus each displayed support
is the entire divisor with multiplicity one. This argument includes infinity;
the literal substitution also checks the branch curves t=0 and z=0. A finite
affine sampling argument would not suffice.

Append these four sections to the34 previously certified homogeneous factors.
For their38 weights w, take the exact integral kernel of e↦e·w. Applying
the full divisor matrix to this kernel gives a rank30 lattice. The48 marked
curve classes have rank18. Exact HNF and determinant calculations show that
the image has index1 in their full rank30 integral relation lattice. The
output retains an HNF basis and a38-factor integer exponent recipe for every
basis vector. Consequently every integral relation on these48 curves has an
explicit rational function, as a quotient of homogeneous products of equal
weight. The result includes negative coefficients and nonprimitive relations.

One formerly missing function is

    (tzV+i u³(t²−2z²))/((t+z)(t−z)(t−2z)(−ζ3 u²−tz)).

Its divisor is C102−C104−C109−C110−C97+C174+C176. The denominator has
weight1+1+1+2=5, and this relation lies outside the old rank28 generated
principal lattice. The second family of weight-five sections supplies the
remaining direction, as certified by index1 rather than rank alone.

This construction was discovered internally before the conditioned corpus
phase. It receives no retrospective paper-discovery credit. It does not yet
construct all principal relations on the180 curves or the312 product-cycle
relations, and it gives no unrestricted CH2 equality procedure.

## A source-driven global marking of the branch/tau sublattice

The prospective source transfer uses Fonollosa,2609.33491, the valuation and
Kummer-relation argument in sections/monodromy.tex lines21–27 and48–79.
Only that mechanism is transferred. The source's marked-root map, symmetric
root group and its numerical degree formula are different receivers.

For the original family

    S_a: V²+u⁶=tz(t²−z²)(t²−a²z²),   a≠0,1,−1,

adjoin s_minus³=a−1 and s_plus³=a+1. Set

    α_minus,j=−ζ3^j/s_minus²,
    α_plus,j =−ζ3^j/s_plus²,
    q_e,j=α_e,j u²−tz,
    B_minus,j=i u(t²−a z²)/(α_minus,j(a−1)),
    B_plus,j =i u(t²+a z²)/(α_plus,j(a+1)).

For each j=0,1,2, both ideals (q_e,j,V−B_e,j) and
(q_e,j,V+B_e,j) lie on S_a. Indeed α_e,j³=−1/(a∓1)² and
the difference P_a−u⁶−B_e,j² is divisible by q_e,j. Each q is a
nonsingular projective conic for the stated domain, so its graph is prime,
reduced, saturated and flat over the smooth parameter domain on the cover.
At a=2 choose s_minus=1 and s_plus=positive cube root3. These specialize
exactly to curves96–101 and174–179, with their retained sheets. The twelve
branch curves t=−a,−1,0,1,a,∞ and V=±iu³ are already globally labelled.

The valuations at a=1 and a=−1 of the two radicands are (1,0) and (0,1).
Any product that is a cube must therefore have both exponents divisible by3.
Kummer theory gives degree9 and group C3×C3. Equivalently, the simultaneous
cover has affine equation s_plus³−s_minus³=2. Its projective closure is a
smooth plane cubic. Over C it is a Fermat elliptic curve with j=0. This is a
geometric description of the parameter cover, not an identification of the
remaining Hodge variation with an elliptic H1 variation.

A positive loop around+1 multiplies s_minus byζ3, hence α_minus byζ3;
it cyclically moves j to j+1 in both minus sheets and fixes all other labels.
The analogous loop around−1 moves the plus triple. A loop around0 fixes
all24 labels. A positive local loop at infinity has action the inverse
product of the two finite generators, hence j↦j+2 in both triples.
Transporting these actual permutations through the integral relation lattice
produces integral10×10 matrices, to be checked with the retained Gram form.

The result concerns the rank10 lattice generated by these24 curves. Its
faithful action, if verified, makes this degree9 cover minimal for marking
this particular lattice and forces any full NS marking cover to dominate it.
It does not assert that this cover trivializes the entire NS18 local system.
The eight remaining directions and their integral gluing still require
transported geometric producers. In particular, identity inertia at0 on
this sublattice says nothing about the remaining NS directions or H2.

## The old residual quartics are geometrically irreducible

The two missing principal directions no longer depend on splitting the old
quartics. Their exact geometric status is nevertheless an inherited question.
Write d=1 for the first tau triple, d=3 for the second, and let α be the
corresponding coefficient, with α³=−1/d². The residual plane equation is

    Q=t⁴−5t²z²+4z⁴−d²αu²tz−d²α²u⁴.

It is smooth over the algebraic closure. At u=0 its four points t/z=±1,±2
have nonzero t derivative, and z=0 adds no point on that line. If u≠0,
scale to u=1. The u derivative forces tz=−2α, so t,z are nonzero. The other
two derivative equations then become a homogeneous linear system in t²,z²
with matrix

    [[4,d²/2−10],[d²/2−10,16]].

Its determinant is −105/4 for d=1 and135/4 for d=3, both nonzero. This is
impossible with nonzero t,z. Smooth projective plane curves are geometrically
irreducible: distinct positive-degree components would intersect by Bezout,
and a repeated component would also make the curve singular. Thus the six
quartics do not split over any larger coefficient field. Each has genus3.

The graph equations (Q,V−B_j) and (Q,V+B_j) give twelve distinct smooth
genus-three divisors on S. The identity

    V²−B_j²=(tz−αu²)Q

shows that div(V−B_j)=C_j+Q_j and div(V+B_j)=C_opposite,j+Q_opposite,j.
The two plane factors are distinct and squarefree, so all multiplicities are
one. Hence the marked classes are3h−C_j and3h−C_opposite,j, of degree4
and square4. Their adjunction genus agrees with the plane calculation.
These twelve equations enlarge the explicit curve catalog from180 to192,
without enlarging its already full NS18 span. They do not themselves solve
all relations among the enlarged catalog.

There is a concrete new H1 producer to investigate next. The involution
u↦−u on each quartic has quotient

    Y²=4x⁴+(d²−20)x²+16,
    x=t/z,  Y=d(2αu²+tz)/z².

Substitution proves the equation, and the quartic on the right is squarefree
for d=1,3, so its smooth compactification is genus one. The map has degree2.
Computing its marked integral pullback, polarization and relation to the
actual mixed Eplus/Eomega factors remains a new persistent question; an
elliptic quotient by itself gives none of those comparisons.

## Current original Work2 comparison inputs

The integral lane's `compact-currents-v1.json` now supplies an actual map of
the324-edge Poincare dual graph into the original punctured E². The fixed
translation avoids the retained punctures. Integration of the four coordinate
forms differs from the integral seam cochains by an explicitly checked exact
zero-cochain. Four original compact currents therefore have the stated
integral periods, and their complex periods are ΩT with the original elliptic
period τ retained. The compact exterior cup pairings are checked separately;
degree four uses the compactification and does not attach a new open4-cell.

This is a substantive comparison producer for ordinal83. It is not yet the
comparison with the distinct C6/Eplus compiler correspondence. The actual
minimized Work2 metric has unequal within-pair diagonal ratios1 and
42779/39690, so it cannot be the Hermitian product metric for the same E in
this fixed marking. Matching dimensions or the presence of elliptic factors
does not repair that obstruction.

The six explicitly expanded torus-cap maps in `six-characteristic-caps-v1.json`
also supply original-domain attaching data for their exact combinatorial
spheres. Their images avoid all256 punctures, extend all16 characters and
have zero defect for the common cubical Alexander–Whitney diagonal. The160
other caps and the separately prescribed Heisenberg/F3 diagonal remain
different obligations. These two constructions are credited once to the
integral lane; consuming their evidence here adds no independent execution.
