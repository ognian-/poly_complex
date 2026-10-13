# Theory397 geometry: receiver-local derivations and guards

This is an advisory mathematical packet. The root agent alone adjudicates atlas
changes. Baseline is Theory396 commit `16fbd11e58ea8b0a8c6aeca1f7769331277d83dc`.
No original parent, whole binding, or hard gate is declared closed here.
The scripts are reproducible campaign probes, not registered strict-input APIs.

## Original H1 and a topology-preserving changed donor

Removing finitely many points from a smooth complex surface does not change H1.
Thus the literal U=E_i² minus its translated 3-torsion has H1 equal to two copies
of the weight-one Gaussian Hodge structure of type {1}. To compute arbitrary
rational Hodge maps, split both cyclotomic representations over their common
Galois closure. A matrix entry between embeddings may survive only when the
holomorphic/antiholomorphic labels match. The support of a rational matrix must
be Galois stable. Any Galois orbit containing a mismatched pair is therefore
zero. This computes all rational Hodge maps, without imposing CM-linearity.

`actual_hodge_hom_v1.py` applies this test to the actual C15 factors: CM3 type
{1}, CM5 type {1,2}, and primitive CM15 type {1,2,4,7}. Each Hom space from the
Gaussian source is zero, including every conjugate primitive CM15 type. The
positive Gaussian self-Hom control has dimension two. A rational map from U
to J15 extends across the deleted points to its abelian surface (resolve a
rational map; abelian varieties contain no rational exceptional curves).
Its induced abelian homomorphism is consequently zero, so the map is constant.
This is stronger than a dimension comparison. It does not exclude higher tensor
correspondences or a different complex structure on the same real manifold.

For the latter, take C5:y²=x5−1 and A5=J(C5). Let delta_j be the two-sheet lifts
of consecutive polygon edges between 1,zeta5,...,zeta5^4, oriented so adjacent
intersection is +1. The ordered cycles
(a1,b1,a2,b2)=(delta1,delta2,delta1+delta3,delta4) have the standard integral
symplectic matrix. The change of basis has determinant one, checked exactly.
Uniformization sends the original coordinate x_i modulo 3 to x_i e_i/3. It
transports the entire cubical skeleton and all 85 marked chains. The puncture
coset becomes sum(e_i)/6+A5[3]. This preserves marked topology while changing
complex structure, periods, metric and Hodge decomposition.

The actual degree-three map q:C15→C5, (x,y)↦(x³,y), extends over infinity.
Its pullback j=q*:J5→J15 and norm N satisfy Nj=[3]. The inherited marked
integral transfer is primitive by Smith form; its induced polarization is
3Theta5. The exact projector jN/3 has rank four and least denominator three.
The four maps j,j zeta5,j zeta5²,j zeta5³ span the lower CM5 Hom space, but all
land in that same factor. Hom to the original primitive CM15 factor remains
zero by the same Galois-support calculation. No original four-switch tensor
or ball-quotient surface is produced. Compact A5 has the standard nonzero
fourfold volume cup; the ordinary fourfold cup on U5 is zero because H4(U5)=0.

The three endomorphisms id,zeta5,2+zeta5 give a new actual theorem-of-the-cube
construction. The last has CM norm 11. Delete from A5³ the inverse images of
the 81 punctures under all seven nonempty subset sums. On this dense common
open W5 all eight maps, including the constant zero map, land in U5. The
alternating tensor of pullbacks of any rigidified line bundle is integrally
trivial. This is not a total operation on U5³. The original monic ideal and
higher-product pullback still require their own comparison. Although jN/3 is
integral at five, its H1 image has rank four, so it cannot be the original
rank-ten state. The already completed J11² rank-ten/NS25 projector is retained
as a different input. Neither map constructs the original connecting class.
At three, J5 is supersingular since 3²=-1 modulo 5; its 3-torsion cannot retain
81 distinct geometric punctures. No unchanged characteristic-three marking is
asserted.

## Literal K3: symplectic symmetry, quotient and period integrals

Use the actual smooth weighted double sextic
V²=YX(X−Y)(X−2Y)(X−3Y)(X−4Y)−U6.
In affine centered coordinates t=x−2, f=t(t²−1)(t²−4), the map
(t,u,v)↦(−t,iu,−iv) extends to the homogeneous automorphism
[X:Y:U:V]↦[4Y−X:Y:iU:−iV]. It has order four, preserves dx∧du/v, and commutes
with sigma:u↦zeta3 u. The script checks the defining polynomial and multipliers.
Its four fixed points are (x,u,v)=(2,0,0), [1:0:0:0], and [0:0:1:±i]. Its
square fixes the five affine root points and the same three boundary points.
In local compact charts the tangent eigenvalues are i,-i or -1,-1, respectively;
all fixed points contribute +1 to the topological Lefschetz number.

The H2 eigenvalue multiplicities of g are therefore (8,6,4,4) for
(1,-1,i,-i). The rank-fourteen coinvariant space is orthogonal to the period
and consists of rational (1,1) classes. By the Lefschetz (1,1) theorem it is
algebraic. The six known sigma-invariant divisor classes are H,C0+,...,C4+.
g fixes H and reverses the five ordered roots, so its nontrivial part on this
space has rank two. Their sum with the g-coinvariant space has dimension
14+6−2=18. Thus rho(S)≥18, and twelve of the rank-sixteen sigma coinvariants
are rational algebraic directions. The graph projector
(1−(1+g+g²+g³)/4)(1−(1+sigma+sigma²)/3)
has rank twelve and denominator dividing twelve. This proves divisor existence,
not explicit equations, an integral ordered marking or a Kummer16 configuration.
Since sigma acts through Q(zeta3) on T, the transcendental rank is even; the
literal surface has rho=18 or 20, never the source's Picard rank 19.

The quotient by g² is explicit: z=u²,w=uv gives w²=z f5(x)−z4. Its eight A1
points come from the eight fixed points and its minimal resolution is a K3.
The form relation is dx∧dz/w=2 dx∧du/v. This is a real degree-two quotient
producer for the KS and marking consumers, without claiming a Kummer isomorphism.

For ordered root intervals j→j+1 and chosen sixth-root sheets, the fiber
vanishing-cycle calculation for x^a u^b dx∧du/v gives
(1−zeta6^(b+1))/3 · B((b+1)/6,1/2) · zeta6^(k(b+1))
 times integral_j^(j+1) x^a f5(x)^((b−2)/6) dx.
Choose argument zero or pi according to the interval's sign of f5; both endpoint
exponents exceed -1 for b=0,...,4. The four b=2 forms are sigma invariant;
the other sixteen are the coinvariant forms. These are exact Euler-integral
expressions on literal matching cycles. They are neither certified numerical
period enclosures nor an identification with the original transported ordered
Pham basis. That identification, orientation audit, invariant gluing and
Poincare/KS normalization are the next exact operands.

## All perfect kernels on the current E0 donor

For E0:y²=x³−x+1, j=-6912/23 is a rational noninteger. A CM j-invariant is an
algebraic integer, so E0 has no CM. Its weight-one Hodge group has derived group
SL2, and every simple constituent of H*(E0^512) is a Tate twist of Sym^r H1(E0).
A constituent of Hodge level two must be Sym², whose Hodge endomorphism algebra
is Q. The transcendental Hodge structure T(S) is simple: any polarized direct
summand without the unique (2,0) line would be rational (1,1), contradicting its
definition. The six-dimensional sigma-fixed space is already algebraic, so
sigma has minimal polynomial Phi3 on T(S); hence End_HS(T) contains Q(zeta3).
A nonzero Hodge map from T to any Sym² constituent would be an isomorphism,
which contradicts these endomorphism algebras. All such Hodge maps vanish.

Consequently every homogeneous cap-trace component for every perfect kernel on
this literal S×E0^512 is zero. The source's manuscript lines 4671–4686 explicitly
formulate the homogeneous components as maps from T0 into Tate twists of H*(B),
so this argument covers the full degree range, including the degree-(2,2) test.
Todd correction does not create a transcendental component. This excludes
nonzero tau on this fixed receiver, far beyond the earlier graph/twist orbit.
It does not exclude a changed KS abelian donor, or the original Picard19 source
with its own elliptic factor. The full18 prescribed kernel still requires a
compatible donor and all the source's simultaneous Ext/support conditions.

For the actual line L=O(2C1+−2C0+), the retained Gram matrix gives c1(L)²=-24.
Choose the K3 deformation kappa with contraction into Omega equal to c1(L).
The Atiyah obstruction to lifting L pairs with Omega as -24, and is nonzero.
The line-preserving tangent hyperplane has dimension nineteen. This is an
actual obstructed S direction, separate from the previously unobstructed B-Picard
mixed family. It does not compute the three original rational Cech lifts.

## Crystalline and nonharmonic donor probes

The C11 script constructs a polarized 3-adic normal-form candidate whose
reduction is the actual complete Cech F matrix. The two Frobenius weight cycles
are (1,3,9,5,4) and (2,6,7,10,8), with slopes 4/5 and 1/5. Their F5 eigenvalues
are -12±3sqrt(-11). Correcting one unit by the corresponding Weil-root ratio
and its paired unit reciprocally yields integral F and V, F^t J F=3J, FV=3,
and characteristic polynomial T10+24T5+243. Exact mod-three comparisons and
3-adic precision checks pass. A naive ±1/±3 lift fails the Weil polynomial.
The missing geometric CM eigenbasis/unit-cocycle comparison prevents promotion
of this candidate to the actual integrally marked crystalline module.

For CM19, the genuinely different donor y19=x(x−1)(x−3)^5 is smooth at the good
prime 191. Norm-compatible multiplicative-character counts over F191 and F191²
produce the rank-two character Frobenius polynomial. Its discriminant is not a
square in Q(zeta19), so there is no F191-rational eigenline for that polynomial.
This does not exclude a line after extension or an arbitrary characteristic-zero
factor. The original six CH2 supports and same-surface maps remain unconstructed.
The source family semipositivity statement is not inferred from this isolated fiber.

## Finite-field integral Chow progress

The new primary source is Kerz–Saito, arXiv:1304.4400v4, Theorem III and Corollary
IV. Its finite-field characteristic-not-two and smooth proper hypotheses apply
with empty modulus to the present characteristic-three abelian varieties.
It identifies degree-zero Chow with the geometric abelianized fundamental group.
Pointed finite etale covers of an abelian variety are separable isogenies, so
the geometric fundamental group is the product of its etale Tate modules.
Arithmetic abelianization takes Frobenius−1 coinvariants; the Lang isogeny
identifies these with A(Fq), including the etale p-part. Reciprocity on point
classes is the Albanese map. Hence CH0(A)^0→A(Fq) is an isomorphism here. The
prime-to-three portion alone suffices for all newly asserted torsion cycles.

For the original F3-rational second 2-torsion point v on J11, put a=[v]−[0].
The inherited bound is 10a=0. Then 2a is 5-torsion with zero Albanese image, so
2a=0 over F3. Thus Delta_v=a*[C11] has order dividing two, and the inherited
nonzero divisor/Albanese detector proves order exactly two. The previous
Z_v=5Delta_v is Delta_v itself. More generally all point differences on J11(F3)
are additive, and the theta detector is 5t. Since 5 is invertible on the group
of 268 points, its translates give exactly Z[C11] plus Z/67 plus (Z/2)^2.
This classifies that whole F3-rational translate family, not all CH1(J11).

On C13/F3 the point (2,1) gives a Jacobian class of exact order 106 by direct
Mumford arithmetic. Its double has Mumford pair (x²+2x+1,2x) and order 53.
The cycle T_t C13−C13 has order at most 53 by the same CH0 theorem and exactly
53 because its theta/Albanese image is 6t. Embedding it into J13×J11 and projecting
back detects its exact order. It is a new F3-defined sector outside 2,13,67;
all integral divisor pairings are zero, including all 43 retained NS functionals.
Rational Chow kills it. No characteristic-zero CM15 H1 comparison follows.

## Local categorical geometry and other actual probes

For t=x²y, quadratic base change and normalization give y=z²,s=xz. The link
of the multiplicity-two stratum has cochains Z²→Z² with differential swap−1.
The annular node maps into it by degree-zero (1,1) and degree-one (1,0), a
quasi-isomorphism. Changing sheets changes degree one by a coboundary; retain
the explicit homotopy. The constant-base map has degree-one (1,1), of index two
on H1. The tail link map is identity, while projection to the multiplicity-two
base has winding -2. This supplies both local stars, not the global elliptic
branch-path gluing or the original 95-mark filtered comparison.

A rational bridge has plumbing xz=t1, y/z=t2. Stabilization gives xy=t1t2.
The actual Gm acts on t1,t2 with opposite weights. The tensor of the two normal
lines is T_pC tensor T_qC, with c1=-psi_p-psi_q. The stabilized divisor pulls
back to D1+D2, producing cross coefficient two. Division by two is justified
only for the actual degree-two ordered stack cover. The two universal conductor
normal lines M,M^-1 are exchanged; their determinant retains the sign character
even though their underlying tensor is trivial. The Poincare class survives.
The full fine-compactification CH2 stabilization push remains missing.

The explicit inner map B(z)=(z²−1/4)/(1−z²/4) has ramification at zero and
B'(1)=10/3. Relative to z² the boundary Jacobian is 5/3. This is an actual
changed chart datum, not the original Fourier-normal scalar or six energy
counts. On compact J5 the translation action is not Hamiltonian: contraction
of its translation-invariant Kahler form has nonzero periods given by the
symplectic matrix. Compactness/spin alone do not activate the moment-Floer source.

The literal cubic's ruled scroll parametrization
[b s²:b st:b t²:a s:a t:0] lies on its equation. The parameter P1 gives a
new actual degree-three Plucker curve in its Fano variety; its universal cylinder
is exactly the scroll S, still in V. The source amplification seed is zero.
A separate elliptic model y²+y=x³+2x+2, discriminant -2699, has good reduction
at two and three with the required supersingular fibers. Its generic non-CM
square has NS rank three, while both special squares have rank six. This real
spread therefore cannot transport all six NS directions as flat divisors;
it does not identify the completed F2 index-one map with the original F3 target.
On the actual dimension-eight quotient, diagonal complete-intersection curves
(mD)^7 pair with D as m7·8!·chi(D), always even. Norms of F9 curves also pair
evenly with every F3 divisor. These bounded new classes do not exhaust curves,
mixed complete intersections or the missing full NS40/isogeny equations.

## Root quotient carrier and retained relative topology

Let P256 be the product of coordinates {1/2,3/2,5/2,1/4} modulo 3 in E_i².
It contains the old 81 punctures; all 256 are 12-torsion and avoid the original
integer cubical three-skeleton X. In each original four-cube, choose an arc tree
joining its k puncture boundaries. The punctured cube is homotopy equivalent
relative to the outer boundary to that boundary wedge (k−1) copies of S3.
Glue these boundary-fixed equivalences. This gives (V,X) homotopy equivalent
to (X wedge 175 S3,X), with V=A minus P256, preserving every chain of X.
Arc paths and orientations must be retained to match the root's rational extra
projector basis with actual linking spheres. The root's exact rational SDR is
a co-consumed input, not an independently re-executed geometry result.

The MHS sequence is 0→H3(A)→H3(V)→Q(-2)^255→0; restriction from U retains
its old residues and the map forgetting the additional punctures removes 175
new residues. A[3] does not preserve the chosen P256. The cohomology ring has
the additional square-zero degree-three summand. Identifying the root's declared
cochain DGA with a geometric cochain model requires an actual comparison, beyond
this cohomology calculation. Its chosen augmentation, split cup and changed
metric do not descend the old fine Serre diagonal. No canonical MHS splitting,
original metric realization or integral quotient identification is asserted.
