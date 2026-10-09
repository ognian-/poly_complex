# Integral compactification image from the literal boundary maps

Advisory receiver-local proof with explicitly imported topological premises;
automatic_promotions=0. The prospective question, all maps to be checked,
hostiles and physical source excerpts were frozen in
compactification-prospective-v1.json before code. The named standard
imports are integral Lefschetz for smooth complex projective hypersurfaces,
Poincare duality/UCT, the MayerVietoris homology spectral sequence for a
triangulated finite SNC cover, AlexanderLefschetz duality, and the integral
support long exact sequence. Their full foundational proofs are not
reconstructed or formalized here. The inherited rationalSNC/Griffiths
premise is used only where explicitly identified below.

Let barX={sum Zi³=0}⊂P4, D_i={Zi=0}∩barX, D=union D_i, and
j:X=barX\D→barX. All are literal characteristic-zero objects. The five
surfaces D_i are smooth cubic surfaces. Every pair meets in a smooth
Fermat cubic elliptic curve, every triple in three reduced points, and
fourfold intersections are empty. The nonzero remaining gradient verifies
smoothness; the coordinate equations verify transverse SNC normals.

Integral Lefschetz makes each cubic surface simply connected. Poincare
duality and UCT give H1=H3=0 and free H2. The Chern formula
c(TD_i)=(1+h)^4/(1+3h) gives c2=3h² and Euler number9; hence H2=Z7.
The hyperplane class H_i is primitive: for the four remaining indices
a,b,c,d, the literal line Za=eta Zb, Zc=eta Zd lies on D_i and has
hyperplane degree1. Thus H_i extends to an integral basis. This is a
geometric degree certificate, not an assumption that a rank7 module
contains a primitive class.

For barX, integral Lefschetz gives H1=0 and H2=Z. Duality/UCT make H3
free. The formula c(TbarX)=(1+h)^5/(1+3h) gives c3=-2h³ and Euler
number-6, so rank H3=10. The inherited complex primitive-character
theorem identifies these ten eigenlines with five nonzero coordinate
characters. In particular there is no deck-invariant rational H3 line.
We do not import the raw integral Fermat norm quotient corrected in
Theory359.

Use the homological MayerVietoris sequence
E1_(p,q)=H_q(D^[p+1],Z)⇒H_(p+q)(D,Z). The finite SNC union admits a
compatible triangulation; thus the sequence computes the actual D rather
than a formal incidence replacement. The component maps used here are
fully geometric:

* On H0 the pair-to-component map is the oriented edge incidence of K5.
  Every triple point maps to the oriented boundary of its triangle;
  all three points of each triple have the same H0 map.
* On H2 each elliptic fundamental class maps to the hyperplane class
  in its two cubic surfaces, with the alternating incidence signs.
  This is because the curve is the actual coordinate hyperplane section.
* On H1 the pair curves contribute Z20, and both component targets vanish.
  The triple points have H1=0.

The explicit integer matrices are stored in integral-compactification-maps.
The H0 edge map has rank4 and four unit Smith factors. The H0 pointtriangle
map has rank6 and six unit factors. The H2 elliptic-to-surface map has
rank4 and four unit factors: in bases beginning with primitive H_i, it
is exactly the K5 incidence matrix in five of35 rows. Consequently its
cokernel is free of rank31, and its kernel is free of rank6.

For total degree2, the only E2 contributions are free groups of ranks
(31,20,24) at(p,q)=(0,2),(1,1),(2,0). The possible d2 from(2,0) lands
in H1(surface)=0; a possible differential into(0,2) has source(2,1)=0.
There are no higher columns. Therefore every total-degree2 term survives.
Extensions of free abelian groups split as groups, so H2(D,Z) is free of
rank75. This conclusion does not assume integral degeneration of the
weight spectral sequence or a canonical extension split.

For total degree3 only ker(H2(paircurves)→H2(surfaces)) remains, of rank6.
Hence H3(D,Z)=Z6. Every elliptic fundamental class and every hyperplane
class is fixed by all coordinate deck rotations: the actions are complex
orientation preserving, and preserve each component and pair. Thus the
actual H3(D,Z) deck action is trivial. Deck rotations may permute the
three triple points, but those do not contribute to H3(D).

AlexanderLefschetz duality identifies Hk_D(barX,Z) with H_(6-k)(D,Z).
The relevant integral support long exact sequence is

    H3(D,Z)→H3(barX,Z)→H3(X,Z)→H2(D,Z)→H4(barX,Z).

The first map is equivariant from a trivial deck module. The target is
torsionfree and has no trivial rational character; consequently the map
is zero integrally. The last map, dual to inclusion of boundary2cycles,
is surjective onto Z: an explicit degree1 Fermat line on D_i is a degree1
class on barX. Thus the relevant sequence becomes

    0→Z10 --j*→ Z84 → Z75 → Z →0.

Because its next module Z75 is torsionfree, image j* is primitive in the
actual integral H3(X,Z). This proves integral saturation from the full
maps and torsion calculation, not from rank agreement. The inherited
rationalSNC premise says the rational image is W3. A primitive lattice
in that rational subspace is its intersection with H3(X,Z), so image j*
equals precisely the existing native W3 integral basis lattice.

The literal singular map is j(z)=[1:z1:z2:z3:z4]. To write its matrix,
retain a compact cohomology basis chosen to pull back to the stored ten
W3 rows. Such a basis exists uniquely for this choice because j* is
injective onto that lattice. In the compact homology basis dual to it,
j_* is the ten-by84 W3 matrix. The exact matrix has primitive Smith
factors, rank74 kernel and intertwines the actual four native deck actions
with integral order3 compact deck matrices. A GL10(Z) change of compact
basis is retained. This describes the actual marked integral map and its
choice dependence, but does not supply a physical compact cycle basis,
intersection matrix or an inverse singular-chain recipe.

There is also a literal normal-circle map on any open boundary component
Y_i=D_i minus the other boundary divisors. In chart Zj=1, choose
0<epsilon³<1 and q=epsilon exp(2pi*i*t), let h=(1+q³)^(1/3) on its
analytic disk branch h(0)=1, and set

    Zi=q, Zj=1, Zk=h*Yk for k!=i,j.

Since1+sum Yk³=0, the target equation is1+q³-(1+q³)=0, and every
coordinate is nonzero. This gives an actual Y_i×S1→X map; chains use the
boundary-cycle orientation followed by the positive normal circle. The
complex normal orientation matches the selected ThomGysin premise.
Its domain is the open component, not all compact component cycles.

The fresh corpus passages emphasize the same limitation: the selected
boundaryGysin source splits rational Hodge structures and then clears a
multiple; it supplies no denominator-free integral lift. The selected
blowup Gysin source fixes the complex orientation and selfintersection
sign in a different receiver. Neither source is substituted for the
literal MV/support proof here. The full integral boundary weight map,
primitive compact cycle construction, physical target markings, CM/KS
correspondences and complete MHS extension classification remain open.
