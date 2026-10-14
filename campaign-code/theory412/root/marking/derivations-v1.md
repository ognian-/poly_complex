# Theory412: geometric gluing, principal functions and the original family

These are receiver-local written proofs with exact computations, awaiting
independent reconstruction and root adjudication. The previously admitted
fixed Picard rank18, primitive NS18, Hodge40 constructor and actual conic
ideals are inputs. No automatic promotion or whole-parent closure is asserted.

## The nine-point kernel is geometric

Keep C:v^6=P(x)=x(x²−1)(x²−4), G:y²=P(x), and the actual map
q:C→G, (x,v)↦(x,v³). For the four norm conics i=24,27,48,51,
B_i²−Q_i³=P and D_i=(Q_i,y−B_i) on G. Theory411 computed the
order-three classes T_i=[D_i−2∞_G] in the basis (T24,T27):

    T24=(1,0), T27=(0,1), T48=(1,2), T51=(1,1).

These are actual divisor classes, not period labels. The normalized elliptic
maps have target Eω:Y²=X³−1 and formulas X=−Q_i/v², Y=i B_i/v³.
Let e=(0,i), an exact order-three point. Each Q has two simple roots disjoint
from P=0. Consequently f_i^*(e)=q^*D_i as literal degree-six divisors.
At each of the five finite branch points of C, v has order1 and X,Y have
orders−2,−3. At infinity x,v have orders−6,−5, and X,Y again have
orders−2,−3. Thus

    f_i^*O = sum(five finite branch points) + ∞_C,
    q^*(2∞_G) = 6∞_C,
    div(v) = sum(five finite branch points) − 5∞_C.

Subtracting gives q^*(D_i−2∞_G)=f_i^*(e−O)+div(v). In Picard groups,

    q^*T_i = f_i^*(e−O).

This is the missing geometric link between the two previously computed
finite groups. Signs and the normalized target are retained. The new script
checks the literal norm equations, simplicity/disjointness, exact order of e,
and all nine finite kernel coordinates.

Write F=(f_24,*,f_27,*,f_48,*,f_51,*):JC→Eω^4 for the norm homomorphism,
and F^*=sum f_i^* for its dual. The actual integral matrix of F is the
Theory411 matrix on the original twenty cycles. If I is their intersection
matrix and J is the four-block elliptic intersection matrix, the adjoint is
I^−1 F^t J. Direct exact computation puts its image at index9 in the
saturated primitive-six lattice. Equivalently F^* has kernel of order9.
This uses the dual-isogeny mechanism of Milne, *Abelian Varieties*,
Theorem11.1, after factoring out the connected kernel of F; the actual
lattice calculation independently verifies the order on this receiver.
Jacobian norm/pullback and divisorial correspondences use Milne,
*Jacobian Varieties*, section6.

The pullback q^*:JG→JC is injective: its actual transfer lattice is
saturated of rank4. Its differential is injective by norm∘pullback=[3],
so saturation excludes a finite kernel. Therefore the displayed divisor
identity embeds the nine points

    K = { (c1 e,c2 e,c3 e,c4 e) :
          c1+c3+c4=0, c2+2c3+c4=0 in F3 }

in ker(F^*). They exhaust that kernel by its order. Generators are
(2e,e,e,0) and (2e,2e,0,e). Hence the actual primitive-six abelian
subvariety F6=im(F^*) is Eω^4/K. Its induced polarization has type
(2,2,6,6), computed on the saturated lattice. This is an actual quotient
by explicitly specified points, although expanded projective equations
for the quotient have not been produced.

There is a second, larger gluing. Let P_odd be the connected kernel of the
degree-two norm JC→JC3, where C3:w³=P and w=v². The actual addition
q^*JG×F6→P_odd has degree81, independently checked from its lattice
determinant. The genus-two norm kills F6 and is multiplication3 on q^*JG.
Thus q^*JG∩F6 is contained in q^*JG[3]. Its order81 forces equality.
The addition kernel is the graph of t↦−q^*t, t∈JG[3], with JG used as
the first factor. The order9 subgroup K and this order81 gluing are
different objects. No identification of the earlier chosen cokernel
isomorphism with a canonical Cartier-dual marking is inferred. Mixed
Eplus gluing, global monodromy and original higher Work2/cochain comparison
keep their separate operands.

## Every relation of a larger divisor catalog now has a function

Add the twelve actual branch curves102–113 to the previous24 norm conics.
For r∈{−2,−1,0,1,2,∞}, write l_r=t−rz, with l_∞=z, and
D_r,±=(l_r,V∓i u³). On S:V²+u⁶=P(t,z),

    (V−i u³)(V+i u³)=P(t,z)=product(l_r).

Each branch ideal is prime: its homogeneous coordinate ring is a polynomial
ring in two degree-one variables after eliminating l_r and V. The other
sheet factor is generically nonzero because u≠0 there. The other five
branch lines are also generically nonzero. Thus div(l_r), as a section,
is D_r,+ + D_r,− with multiplicity1, and div(V∓i u³) is the sum of
the corresponding six sheets, also with multiplicity1. This includes
the line at infinity and has no unrecorded homogeneous component.

Together with the reviewed twenty norm factors there are28 section
factors, of weights2,3,1,3 as appropriate. Their degree-zero integer
exponents map to the marked divisor relation lattice. The36 divisor
classes span rank14, their full integral relation lattice has rank22,
and the explicit factor divisors generate it at index1. The new Hermite
transformation preserves recipes for every basis relation.

The strict constructor therefore supplies a rational function for every
integer relation on this36-divisor receiver. It retains exact polynomial
factors, signed exponents, and equal numerator/denominator degree bounds.
The elementary relation q_i/l_r² crosses the old and new subcatalogs;
it is not merely a separate branch-only check. The old24-divisor service
keeps its historical domain. The other138 catalog divisors, arbitrary
codimension-two equivalence and correspondence composition remain open.

## An order12 character proves all-order lifting in the original a-family

Consider the actual smooth family

    S_a: V²+u⁶=tz(t²−z²)(t²−a²z²),   a≠0,±1.

Over the retained complex coefficient extension, let ζ=exp(πi/6) and
σ(t,u,z,V)=(−t,ζu,z,iV). Its twelfth power is identity and it preserves
the equation. On z=1 the two-form dt∧du/V has multiplier−ζ/i=ζ⁴.
Thus H20 has primitive order-three character. This is a global family
automorphism, even though the earlier bounded tests found no automorphism
in their different candidate list stabilizing either conic individually.

All fixed loci can be computed in weighted projective coordinates. For
1≤k<12, a fixed point with u≠0 must have t=z=0: ζ^k equals neither
1 nor (−1)^k. The two points [0:1:0:±i] are fixed because
(ζ^k)³=i^k. For odd k, the u=0 fixed locus consists of the t-axis
and z-axis branch points, both with V=0. For k=2,6,10 it is the six
branch points with u=V=0. For k=4,8 it is the entire genus-two curve
u=0. The family exclusions ensure six distinct branch points.

The finite-order topological Lefschetz formula uses the Euler characteristic
of the fixed locus. H0 and H4 each contribute1 and H1=H3=0. Therefore
the traces of σ^k on H2, k=0,...,11, are

    22,2,6,2,−2,2,6,2,−2,2,6,2.

Exact rational character inversion gives multiplicities

    Φ1:4, Φ2:2, Φ3:2, Φ4:0, Φ6:2, Φ12:2.

The Φ3 subspace has dimension4. Its rational complementary local system
has rank18 and is everywhere of type(1,1), since both H20 and H02 lie
in Φ3. The rational character projector is serialized and checked for
idempotence. It is not claimed to be an integral projector.

The fixed a=2 surface has Picard rank exactly18 by the already admitted
Theory398 nonzero correspondence and simple rank-four Hodge tensor proof.
Thus its NS_Q is exactly this complementary space. Intersecting with the
integral H2 local system preserves the actual integral conic classes;
no division by the projector denominator is needed. Both retained conics
therefore remain Hodge along the original a-family to all orders.

On a small simply connected analytic neighborhood, the relative exponential
sequence turns each such integral flat class into a line bundle: its image
in R²π_*O is zero. This is the mechanism in Huybrechts's author-hosted
K3 draft, chapter6 section2.4. It does not treat H11 as a holomorphic
subbundle; the author's relevant erratum is respected. The fixed conic is
irreducible, has square−2 and positive degree2, so h0(O(C))=1,
h2(O(C))=0 and h1(O(C))=0 by negativity and Riemann–Roch. Semicontinuity
and base change extend its unique section. Shrinking the neighborhood
preserves the smooth conic and its chosen sheet, hence the literal curve.

Algebraization here has an explicit route. Theory411's26 polynomial
equations in31 variables are étale over five free sextic coefficients at
the actual pair of conics. Pull this scheme back along the five actual
coefficients of P_a. The analytic lifts just proved lie on this étale
pullback and are unique there. The two dependent coefficients p0,p2
therefore vanish on its selected local component, by the identity theorem
for algebraic functions. This gives an algebraic étale neighborhood of
a=2 supporting the same two conics in the original family, not merely
in an unrelated five-parameter deformation. The independently computed
third and fourth jets agree, but finite jets are not used to infer this
all-order statement.

The rank18 integral subsystem has finite monodromy: it has signature(1,17),
the ample hyperplane class is fixed, and its perpendicular lattice is
negative definite. Its integral isometry group fixing that class is finite.
Thus a finite cover can trivialize this divisor subsystem; neither the
cover nor its monodromy matrices have been computed here. This says
nothing comparable about the rank-four transcendental monodromy. Global
single-valued conic equations, behavior at special fibres, and the original
relative18/special84/integral134 comparison remain successor commitments.

## Source use and authority

The new source applications are explicit: duality becomes a literal finite
kernel and exact transfer check; the divisor mechanism becomes a36-input
constructor; the Hodge-locus mechanism becomes an actual family character
and an algebraic local lifting proof. Source retrieval and consumer joins
receive no independent execution credit. The source-read manifest pins
full downloaded PDF bytes while leaving those copyrighted copies outside
the repository. Written geometry, exact arithmetic, independent review,
callable execution and native composition retain distinct authority.
