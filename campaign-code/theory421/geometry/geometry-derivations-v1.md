# Theory421 geometry: explicit charts, complete quartic relations and target actions

All statements are advisory until receiver-local root adjudication. The exact
Theory420 baseline, complete26-test view and all current qualifications are
pinned by root/opening-validation-v1.json. No global manifest is changed here.
Previously completed operands are inputs. No local result closes its broad
parent or identifies the original marking without a comparison map.

## Actual cubic329 rational coordinates and an explicit flat open

Write the ten recorded equations in t0,...,t17. The first is exactly
(1+t0+t1)(1+3t5)-1. Each remaining equation has coefficient1 on precisely
one of t9,...,t17, with all other terms in t0,...,t8. Thus d=1+3t5 is a unit
on the entire equation scheme, t0=d^-1-1-t1, and t9,...,t17 are solved
successively. Conversely these formulas satisfy all ten equations. This is
an isomorphism of affine schemes with Spec Q[t1,...,t8,d^-1], not merely
an implicit or formal germ. Its eliminated-variable Jacobian determinant is d.
The saved actual matrix, quadric and cubic lift come from the retained18x81
slice basis; direct substitution verifies the fixed cubic identically.

The equation scheme still needs a flatness domain. Let C be the6x6 coefficient
matrix of the six linear entries of M, and C5 its first five columns. Save
its six signed maximal minors h_i. On the open where some h_i is nonzero,
C has rank5 or6. If rank6, its minors are the generic2x3 determinantal ideal
in six linear coordinates, hence a prime height2 Cohen--Macaulay ideal.
If rank5, its image is the hyperplane with coefficient matrix H=(h_i) of
shape2x3. Require one2x2 minor of H nonzero. Such a hyperplane section of
P1xP2 is integral: on each P1 fiber it cuts a nonzero linear equation on P2,
and the rank2 coefficient condition prevents a whole P2 fiber. Equivalently
row and column changes put its equation in the form z00+z11=0; the incidence
hypersurface is integral. Adding the kernel coordinate gives the same prime
height2 determinantal cone in the original variables. Save also the4x4
coefficient minor of the three matrix minors and Q in monomials
x0^2,x0*x2,x0*x4,x1*x4 (the exact machine-selected list is authoritative).
Its nonvanishing says Q is outside the degree2 minor span, hence outside the
prime ideal and a nonzerodivisor. This explicit sufficient open contains0.
Hilbert--Burch and its mapping cone for Q are fiberwise exact with unchanged
shifts; consequently they supply a flat projective family. Four changed
rational points independently have height2, colon(I:Q)=I and the correct
Hilbert polynomial. At the original point the previous tangent comparison
makes the map to the smooth Hilbert germ etale. Global injectivity and the
maximal flat boundary are not asserted. Every flat surface retains3h²-scroll;
this gives no independently marked outside-span H4 class.

## All2332 degree4 syzygies of the actual mixed P15 ideal

Keep the exact number field K=Q(zeta3,c), c³=3, and the previous minimal
8 quadrics plus256 cubics. In lexicographic order the quadrics have form
q_i=X_i²+tail_i(X8,...,X15), 0<=i<8. Their pairwise coprime leading monomials
make them a Groebner basis. The quotient is free of rank256 over
K[X8,...,X15], with squarefree monomials in X0,...,X7 as basis; in particular
they form a regular sequence. This is a new proof, stronger than merely
observing distinct square pivots. Their degree4 relations are exactly the28
Koszul relations and their degree4 multiple span has dimension1088-28=1060.

Reduce all4096 linear multiples of the256 actual cubics by this monic basis.
Construct the bipartite support graph of these coefficient rows and degree4
monomials. Its128 connected components give genuinely independent exact
matrix blocks over K. Their left kernels have total dimension2304 and row
ranks total1792. For every kernel vector, sum its corresponding cubic
multiples, divide the resulting polynomial by the monic q_i while recording
quotients, and subtract those quotient multiples. The result is an explicit
relation on the original264 generators. Every one of the2304 saved sparse
relations is checked as an exact polynomial identity over K. Their cubic
components are independent because they are bases of the block kernels.
The28 Koszul rows have zero cubic components and are independently known.
Thus all2332 rows are independent. They exhaust the degree4 relation space,
whose previously proved dimension is2332. Since there are no degree3 first
syzygies, these are minimal degree4 first-syzygy generators. Nothing here
asserts that later degrees have no additional first syzygies or supplies a
whole minimal resolution. Source2609.17513v2 explicitly distinguishes
Hilbert alternating sums from an actual syzygy computation; the latter is
what has now been carried out on the live receiver. The original coupled
fivefold polarization and original134/Work2 markings remain separate.

## Same nonzero W: remove a false pole and normalize both infinities

On Eplus, Z²=(T+2)(T³-3T+10/3), exact reduction simplifies the previous
rational norm to N=4S-4, where
S=3/2*(T³-3T+(T-1)Z)+5. The T+2 denominator was removable, not a geometric
boundary. At(T,Z)=(-2,0), S=2,N=4. Both n=2,tau²=6 and n=-2,tau²=-2 give
etale factor neighborhoods with units2n,2tau, and the same factorization
(t²-tau*t+n)(t²+tau*t+n). This uses the actual same D and W.

Moreover N(T,Z)N(T,-Z)=16, so N has no zero on this affine Eplus. Put q=1/T,
V=Z/T² and A=q³S=3/2*(1-3q²+(1-q)V)+5q³, B=4A-4q³. Then
V²=(1+2q)(1-3q²+10q³/3), and B(q,V)B(q,-V)=16q6. At V=+1,q=0,
A=3,B=12. The opposite chart has Sminus=1+4q³/B and Nminus=16q³/B.
Thus N has valuations-3 and+3 at the two infinities. Any sqrt(N) cover is
ramified there; the finite etale n,tau chart cannot simply be extended.

For the actual ramified branch use q=r². At plus infinity t=u/r³ satisfies
u4-A(r²,V)u²+r6B(r²,V)=0, with u0=±sqrt3 and unit derivative±6sqrt3.
At minus infinity t=r³u satisfies
r6 B u4-(B+4r6)u²+16=0, with u0=±2/sqrt3 and unit derivative∓16sqrt3.
Hensel's lemma gives the actual normalized local branches. The sign pairs
are exchanged by r→-r and describe one degree2 ramified point each, not two
separate normalization points. Two additional unramified branches have
original t0=±2 at plus infinity and t0=±1 at minus infinity; the saved
polynomials have respective unit derivatives∓12 and±24. These are exact
algebraic local equations, not a finite-order interpolation. They still must
be glued to the six nonfree W stalks, collision and eight-doublepoint ambient
resolutions before any global Cech Hom, d2, Ext or reduced semiregularity
calculation. The same-object full semiregularity obstruction is unchanged.

## Universal parabolic P1 bundle and actual elliptic boundary translation

Let nu:E→C be the actual relative elliptic normalization and D its finite
flat conductor of length2. On E×Pic^d(E) take the basepoint-normalized
Poincare line bundle P. The pushforward V=p_*(P|D) is locally free of rank2.
On the projective bundle of line quotients V→Q define
F=ker(nu_*P→i_*Q). Both the middle term and quotient are flat over the
parameter base; the kernel is flat and its exact sequence commutes with
arbitrary base change. On geometric fibers F is rank1 torsionfree, and
chi(F)=chi(L)-1=d-1, so its degree on the genus2 curve is d.

In the actual conductor algebra k[s,z]/z(z-s), the quotient has form
q(f0+f1z)=a f0+b f1. Its kernel line is generated by b-az, whose norm is
b(b-sa). F is locally free exactly on this unit locus. The boundary equation
is b(b-sa)=0; at the cusp it retains the double boundary b²=0. For s nonzero,
the b=0 section over L gives nu_*L(-p0); the b=sa section over Lprime gives
nu_*Lprime(-ps). These sheaves agree exactly when Lprime=L(ps-p0). Thus the
node boundary identification is translation by the actual elliptic point
ps-p0. On the nodal stratum V=P_p0⊕P_ps and its projective twisting is
P_ps⊗P_p0^-1, the nontrivial Poincare line corresponding to ps-p0. The elliptic
extension has not been split. A changed base Q[e]/e³,s=e,b=2+e has an explicit
unit inverse for z-b. The source normalization-kernel/base-change argument
2609.17103v1 is used with elliptic H1 retained; its rational n-gon Picard
classification is not transferred. Proper moduli equivalence, cusp pinching,
full stack/gerbe descent, theta and the original15/6 maps remain obligations.

## A ternary Jacobi homotopy with its true coefficient boundary

The actual cellular complex has C0=C1=sl2 and d=Ad(I+gE)-1. In the basis
H,E,F, dH=-2gE,dE=0,dF=gH-g²E. The previous projected bracket satisfies the
arity2 differential identity exactly (all basis pairs), despite its nonzero
Jacobiator. Source2609.23527v1 distinguishes the ternary homotopy from strict
Jacobi and requires a genuine contraction; it does not supply our receiver.

Over Q(g) retract C onto H0=<E>,H1=<F> by p0(aH+bE+cF)=bE,
p1(aH+bE+cF)=cF and h1(aH+bE+cF)=-(b+ga)/(2g)H+(a/g)F.
Direct computation gives dh+hd=1-ip. For the tensor cube take
h_tensor=h⊗1⊗1+ip⊗h⊗1+ip⊗ip⊗h with Koszul signs. The Jacobiator J is a
chain map and vanishes after projection on the cohomology tensor. Therefore
H3=hJ+ip J h_tensor obeys J=dH3+H3 d_tensor. Using only hJ fails on six
basis triples with F-component±2g; retaining these failed values records why
the source tensor correction is necessary. The full formula works on all216
basis triples. Graded antisymmetrization also obeys the same identity and is
saved explicitly. Its final coefficients lie in Z[1/2,g], although the
intermediate contraction used1/g and antisymmetrization1/6. Therefore the
polynomial identity extends to g=0. The standalone public checker actually
verifies g=0 and g=7 and rejects coefficient ring Z: entries1/2 and g/2 occur.
This particular rational ternary homotopy does not prove no integral choice
exists. It is arity3 data, not a coherent L-infinity structure; arity4 and
higher, divided/integral operations, Floer/brane/quilt/Novikov maps and all six
physical insertions remain open. The rational twisted polynomial de Rham
interval model supplies a possible strict source, but its comparison and
integral transfer are not asserted.

## Actual nonpolarized target O action, exact map obstructions and extensions

Exact point counts of y²=x^d-1 over F3^n for n=1,...,d-1 determine, by Newton
identities and the standard curve Frobenius characteristic-polynomial theorem:
A5: F4+9=0; J7: F6+27=0; C11: F10+24F5+243=0. The saved counts are independent
of the inherited finite-precision differential reduction.

For A5, FV=3 and F4=-9 give F²+V²=0 and (F+V)²=6. There is a unique k in Z3
with k²=-2,k=1 mod3. Set B=(F+V)/k and sigma=(-I+B)/2. This is an integral
endomorphism of the actual original Z3 crystal, commutes with F,V and obeys
sigma²+sigma+I=0. Thus it supplies a nontrivial O=Z3[zeta3] action, removing
the old missing-action subclause for this exact crystalline target. Original
basis calculations at precision5,8,12 and a public changed precision7 check
agree with these identities. Frobenius and Verschiebung are Rosati adjoints,
so sigma is selfadjoint and sigma†sigma=sigma² is not1. This does not contradict
the previous absence of order3 polarized automorphisms. No algebraic Jacobian
endomorphism or filtered characteristic-zero lift is asserted.

For J7, factor F6+27=(F²+3)(F²+3F+3)(F²-3F+3). Each quadratic defines
Q3(sqrt(-3)). The characteristic polynomial is squarefree, so its Frobenius
centralizer is exactly Q3[F], a product of these three fields. A norm-zero
order3 action is equivalent to a square root of-3, choosing either sign in
each factor. Rational CRT gives all eight polynomial candidates. Every one
fails integrality on the actual original lattice; explicit numerator residues
mod3 or27 witness this. This excludes all F-commuting unital O actions on this
lattice, not merely the earlier F³/3 candidate. It does not exclude geometric
residue extensions, an isogenous different lattice or a non-F-commuting map.

For C11 the Newton polygon has slopes1/5 and4/5, each multiplicity5. The two
slope factors are irreducible of degree5 (a root valuation denominator5
forces ramification degree divisible by5). Squarefreeness again gives a
centralizer equal to a product of degree5 fields. No quadratic field embeds
unitally in either, so there is no F3-Frobenius-commuting unital O action even
on this rational isocrystal. This is not an assertion about its geometric
endomorphisms after residue extension.

The actual AS3 source v³-v=y4-y² has counts10,10,28,82,190,892 and Weil
polynomial P=(u²+3)(u²+3u+3)². An exact Bezout identity with Q=u4+9 proves
gcd(P,Q)=1. Any F-commuting AS3→A5 rational crystalline map is therefore zero:
apply the identity through an intertwiner. The new target action alone cannot
supply that missing map. Exact characteristic polynomials of F^n for1<=n<=24
first acquire a common A5 factor at n=8 (degree2); all A5 factors agree at
n=24 (degree4). This is a concrete residue-extension reopening, not a supplied
integral, O-equivariant or filtered map.

## Changed CM carriers and arithmetic Kummer detectors

To repair the former CM15 Alb0 ansatz, take an ample smooth double cover of
S×A, where S is the original Kummer K3 and A an abelian surface. The anti-
invariant structure-sheaf summand is an anti-ample line bundle on a fourfold.
Kodaira vanishing and Serre duality give H1=0 for this summand; hence q(Y)=2
and Alb(Y) is isogenous to A. This now has nonzero Albanese, but every map to
the original simple CM fourfold X15 is still constant, since an abelian
surface cannot have a nonzero image in that simple fourfold. This is an
obstruction to the stated ansatz regardless of whether its fibers vary.
Carriers whose Albanese contains X15 and general codimension2 cycles remain.
The full J(C15) receiver and its simple exceptional X15 factor are not
identified by dimension or by ambiguous historical names.

For CM19 consider a genuinely new auxiliary cyclic cover f:Y→C_lambda and
its new Prym projector e_new. Since f_*tau=f_*, f_*e_new=0 and e_new f*=0.
Thus a return route using only f*, a new-Prym operator, and the same f_*
vanishes. Exact regular-representation checks for degrees2,3,4,5 retain the
norm/projection algebra. A useful route needs an independent correspondence
from the new Prym to J(C_lambda); it is not supplied by adding the cover alone.
This does not exhaust arbitrary correspondences or provide an effective bound.

For the actual CM11 horizontal functions±2r over Q(zeta11)(r), curve residues
are1,-1 mod8, but there is also arithmetic constant information. The prime2
is inert and unramified because ord_11(2)=10 and the discriminant is supported
at11. Its Gauss valuation sees v2(±2r)=1 mod8. The ratio is-1, which is not an
8th power in Q(zeta11): an eighth root would be a primitive16th root, and the
exact polynomial x8+1 has no root in this cyclotomic field. Thus erasing the
signs or constants loses a genuine source Kummer class. Over an algebraic
closure these constants vanish, so that base change must be declared. These
source detectors do not manufacture the promised target detector D or the
55 localization homotopies realizing the known degenerate target cubes.

## Current NS donor and full-function descent

The current root25 holomorphic forms on C25 give explicit two-dimensional
subspace maps: multiplication by r(p+zeta^j s)/a sends omega/v_j and
(p-zeta^j s)omega/v_j into the first two displayed t_j-character forms,
because v_j=r t_j/s². This changes the actual r-character and is an exact
identity of regular forms on these specified subspaces. It is not an abelian
variety map, a period comparison or a polarization-preserving operator.
For c=s²r/y, r²=a=s³+1, the original function is r-odd and cannot descend to
C13, but dlog(c)=1/2 dlog(c²) is r-even. Its coefficients are
(2/s+3s²/(2a))ds-dy/y. Thus even a correct differential descent cannot replace
the original174/312 function and Chow descent. The root25 forms remain the
h-even part of genus49; the other24 forms, original18/84/134 markings,
Picard0/Brauer and compact torsion/factor equations retain their own debt.
