# Theory415 actual marking, curve maps and principal functions

These are receiver-local candidates submitted for independent review and root
adjudication. Exact arithmetic, the geometric arguments below, source-scoped
theorems and native composition have distinct authority. Automatic promotion
is zero. Nothing below identifies the original relative18, special84 or
integral134 coordinates with the new geometric bases.

## The rank-ten marking does not split integrally

Let G be the exact primitive NS18 Gram matrix of the fixed a=2 K3 from
Theory409, and B the actual ten-row basis spanned by the24 branch and tau
curves transported in Theory414. Compute its saturation S in the ambient
integral lattice, and K=ker(SG). The new exact computation gives

    [S:B]=1, det(S)=-2304, disc(S)=(Z/4)^2+(Z/12)^2,
    rank(K)=8, det(K)=256, disc(K)=(Z/2)^8,
    [NS:S+K]=16, NS/(S+K)=(Z/2)^4.

The full row bases, their Gram matrices and all ambient basis coordinates in
the rational direct sum S_Q+K_Q are retained in ns-gluing-probe-v1.json.
In particular det(S)det(K)=16²det(NS) is checked exactly. The primitive
E8(-2) complement was already known in Theory402; the new result here is
its concrete gluing to this transported rank-ten receiver and the resulting
extension obstruction, not a new discovery of that abstract lattice.

For each actual positive loop about +1,-1,0 and infinity, extend its S action
by the identity on K_Q and change back to the original eighteen coordinates.
Each extension is a rational Gram isometry of order dividing3. At +1,-1 and
infinity it has respectively37,34 and61 nonintegral entries. At0 it is the
identity. For example the +1 extension has entries15/2,7/2,1/2 in the
first tested column positions. Thus a trivial complementary transport does
not preserve the actual NS lattice. This is stronger than the observation
that eight directions are still unmarked: the gluing forces them to act.

The old local characteristic polynomial on NS is(q-1)^12 Phi3(q)^3 and
the rank-ten restriction is(q-1)^8 Phi3(q). Any compatible local action on
the complement therefore has characteristic polynomial(q-1)^4 Phi3(q)^2.
This necessary character and discriminant compatibility do not select
geometric paths or provide the missing integral transport. The actual
eight-dimensional transport, its gluing-compatible global representation,
and original cochain/de Rham marking remain pending. An abstract lattice
extension alone must not be called a geometric comparison.

## Three actual elliptic quotients of each genus-three quartic

The12 prime graph curves proved in Theory414 lie over six smooth plane
quartics. Retain d=1 or3, alpha³=-1/d², all three alpha branches and both
actual graph sheets. Their plane equation is

    Q=t^4-5t²z²+4z^4-d² alpha u²tz-d² alpha²u^4.

Over the retained extension containing sqrt2 put s=t+sqrt2 z and
r=t-sqrt2 z. Exact substitution gives

    -32Q=s^4+r^4-34s²r²
           +4sqrt2 d²alpha(s²-r²)u²+32d²alpha²u^4.

The three nontrivial projective sign changes in s,r,u form V4. Their
quotient is the smooth conic in(s²,r²,u²) given by this quadratic form.
The recorded nonzero determinant and three binary discriminants show that
each coordinate line meets this conic in two distinct points, with no
coordinate vertex on it. Thus the degree-four V4 cover is branched at six
distinct points, two with each nonzero inertia. Each order-two quotient
has genus1, and the map from Q to it has four simple branch points.

For any one coordinate v write the equation as

    a v^4+(l x²+m y²)v²+b x^4+n x²y²+c y^4=0.

The actual quotient coordinates x/y and
Y=(2a v²+l x²+m y²)/y² satisfy

    Y²=(l²-4ab)(x/y)^4+(2lm-4an)(x/y)²+(m²-4ac).

The polynomial identity before division, including the factor4a, is checked
for all three maps. Smoothness makes these function-field degree-two maps
extend to morphisms of projective curves. Chosen elliptic origins are
retained; the induced Picard pullbacks do not depend on an unjustified
origin identification. The u quotient is the earlier E0. The r and s
quotients are isomorphic over the retained complex coefficient extension
by changing the affine coordinate x to ix; call their common class E1.

Let f_i:Q→E_i be the three maps, and Phi=sum f_i^* from the product of
their Jacobians to Jac(Q). On H1, each norm satisfies f_i* f_i^*=2.
Different nontrivial V4 characters have zero cross norm, since they are
distinct rational characters and the common quotient has genus0. Hence
the Rosati adjoint obeys Phi^dagger Phi=2I. It follows that Phi is an
isogeny, its pullback polarization is twice the product principal
polarization, and deg(Phi)=8. This uses actual curve maps and the canonical
Jacobian polarizations, not dimension matching.

The source2609.17703, read after the blind freeze, describes the kernel of
curve pullback via monodromy characters and the resulting Prym polarization
through K-perp/K. For each actual ramified double cover here, branch inertia
generates C2. Its character quotient is zero, so pullback is injective.
The complementary Prym is an abelian surface with type(1,2). These are
source mechanisms applied to this new actual cover; the source's higher
dimensional tautological assertions are not imported.

For an explicit integral calculation, choose positively ordered meridians
with inertias(1,1,2,2,3,3) in V4, retaining the choices. The lifted CW model
has4 vertices,24 edges,12 ramification discs and4 global discs. Its chain
boundaries satisfy d1d2=0 and its integral homology is torsion-free with
Betti numbers(1,6,1). The three C2 quotient covers have Betti(1,2,1).
Their chain pushforwards include the actual ramified-disc degrees; their
transfer maps are defined separately and commute with both boundaries.
Smith reduction gives explicit integral H1 matrices Phi and Psi such that

    Psi Phi=Phi Psi=2I6,
    Smith(Phi)=(1,1,1,2,2,2), |det(Phi)|=8.

Thus the actual kernel is(C2)^3. Its recorded mod2 vectors form a maximal
isotropic subspace for the product Weil pairing. In dimension2 overF2 any
unimodular basis of a genus-one H1 has the same nonzero alternating form,
so this check does not assume an uncomputed orientation sign. The changed
meridian ordering(1,2,3,1,2,3) independently gives the same invariants with
its own retained integral matrices. We do not identify these chosen
meridians with the original Pham, Work2 or compiler coordinates.

## An exact obstruction to the proposed fixed-compiler H1 shortcut

For a nonsingular even quartic a x^4+b x²+c the elliptic invariant is

    j=16(b²+12ac)^3/[ac(b²-4ac)^2].

The quotient calculation gives four distinct elliptic classes:

| Class | Exact j |
| --- | --- |
| d1 E0 | 1439069689/44100 |
| d1 E1 | 24897088/33075 |
| d3 E0 | 702595369/72900 |
| d3 E1 | 778688/45 |

The derivative of each j expression in alpha vanishes identically before
evaluation, so these values hold for all three actual cube-root branches;
alpha=1 is not substituted as an incorrect actual K3 point. The existing
compiler Eplus has equation V²=(4/3)U³+9U²-6U+1 and j=-3472875/4.
The existing Eomega has j=0.

Milne's monic integral modular-equation theorem, read in the primary
author's Modular Functions and Modular Forms notes, implies that two
isogenous algebraic elliptic curves have the same places where j is
integral. For a cyclic isogeny, monicity makes one j integral over the
valuation ring generated by the other; symmetry gives the reverse.
Any isogeny factors into cyclic isogenies, or reduces to one after
removing multiplication using its Smith kernel. Complex isogenies between
algebraic elliptic curves descend to the algebraic closure. Therefore a
single finite valuation with different integrality status disproves
isogeny over either Qbar or C.

Exact rational valuations separate every pair of these six named classes.
For the four new classes, E0/E1 separate at2 and d1/d3 at7; they separate
from Eplus at3 and from Eomega at a denominator prime. All15 witnesses
are recorded, with j=0 treated as integral at every finite prime. Matching
integrality places only returns NO-SEPARATOR-FOUND, never an isogeny.

Consequently Hom(Jac(Q),Eplus×Eomega)=0 for each of these actual quartics.
This disproves the particular direct H1 substitution into the fixed
compiler factors, despite the genuine degree-eight Jacobian decomposition.
It does not exclude new compiler receivers, other curves, tensor
constructions, non-H1 routes or future cycle correspondences. In particular
the new conductor correspondence over the genuine Eplus is a different,
eligible receiver and cannot be replaced by these quartic factors.

## All integral relations on sixty actual divisors have functions

Extend the former48 labeled prime divisors by the12 actual genus-three
graphs, catalog180–191 in the inherited order. For each conic
q_j=alpha_j u²-tz and its actual cubic B_j, the exact surface identity is

    (V²-B_j²)-(V²+u^6-P)=-q_j Q_j.

Thus V-B_j vanishes on the conic and positive quartic graph, and V+B_j
on their opposite graphs. Each is a nonzero section of3H. The two prime
curves have H degrees2 and4; since H is ample and3H has degree6, these
components exhaust its divisor, each with multiplicity1, including at
infinity. This proves the divisor identities independently of merely
noticing the corresponding NS relations.

Append these12 sections to the previous38 factors. For the resulting
50-by60 divisor matrix Vdiv and homogeneous-weight vector w, compute
the integral kernel E of w. The degree-zero divisor image E Vdiv has
rank42 and index1 in the full integral kernel of the60-by18 class matrix.
Hermite reduction retains explicit exponent recipes, and every recipe
has exactly equal positive and negative homogeneous weights. Hence every
integral relation on these60 curves has a concrete rational-function
product in the retained coefficient place. The changed example
(V-B_0)/z³ uses a new quartic and cannot come from the old48 support.

This completes a local constructor; it does not complete the full192
catalog, original312 product relations or marked global descent. The
strict candidate interface rejects a48-entry vector and a wrong receiver,
and distinguishes checked nonrelations from constructed principal
relations. Its statement concerns a rational function on the fixed smooth
surface, not a native atlas composition or a formal Lean proof.

## Literal sections on the larger catalog

The broader catalog received a separate actual construction. For every one
of the96 anti-conics, the inherited literal quadratic occurs in exactly two
catalog prime ideals, with the same coefficient place. Each pair has total
H degree4, so its divisor is exactly their sum. The identical cubic sheet
polynomials similarly occur in32 triples with total H degree6, exhausting
their section divisors. All48 quadratic and32 cubic factor supports are
checked against the actual equations, weights, places and marked classes.
This uses the prime-curve inputs and ample-degree proof; equality of NS
coordinates alone is not used to declare a new principal function.

Together with the60-divisor construction, these factors yield a saturated
rank90 lattice of explicit principal relations in the full192 support.
The quotient of the full rank174 relation lattice by this constructed
lattice is free of rank84. In the132-divisor subcatalog containing these
factors, the full relation rank is114, so24 directions remain. Thus the
larger support really advances beyond the completed60 receiver, while
leaving a measured residual, not an assertion that every relation has been
constructed. Different factors retain their individual specified algebraic
places inside the fixed complex algebraic closure; no newly computed small
common coefficient field is asserted.

For each of the48 mixed and12 second conics, its other projection sheet
has class2h-C, which is absent from the192 catalog. The literal quadratic
therefore cannot itself supply a relation supported on the declared192
curves. This is a precise obstruction to the simplest extension, not an
obstruction to principal functions in general: new combinations, further
sections or an enlarged catalog may remove it. The60 missing opposite
classes, the24 remaining anti-subcatalog directions and the full84 free
residual directions are kept for the next campaign.

## Discovery and source provenance

The NS gluing, Ciani recognition and principal-section expansion were
internal receiver-local questions or discoveries. They receive no
retrospective literature-origin credit. After fresh blind freeze, actual
atlas/corpus queries selected the Prym pullback mechanism and the
modular-equation integrality criterion. Their exact sources and read
windows were pinned before implementing the integral cover and valuation
constructors. The source-read notes distinguish web reading of Milne's
primary PDF from the downloaded pinned copy; no nonexistent local text
extraction is claimed. Source execution credit applies only to those new
kernel/polarization and obstruction implementations. Full derivations,
changed controls and residuals are retained for independent review.
