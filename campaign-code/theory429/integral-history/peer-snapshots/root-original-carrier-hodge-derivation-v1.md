# The original quaternion carrier and its integral Hodge obstruction

Candidate mathematics for independent review. The receiver is the actual
four-torus lattice and affine action underlying the retained original complex,
with the 81 punctures T+(Z/3)^4/3 and T=(1/6,1/6,1/6,1/6). Choosing a complex
structure is additional data. It is not evidence that an earlier geometric
marking or Work2 metric already had this structure.

## Literal polarizable carriers

Let I,J be the first two nontrivial literal matrices in Theory428's full affine
Q8 record. For e the first original lattice vector, put B=(e,Ie,Je,IJe). The
exact companion obtains

    B = [[1,-2,0,-1], [0,1,2,1], [0,-1,5,0], [0,0,-2,0]], det B=2.

Conjugation by B identifies I,J with left multiplication by i,j in the rational
Hamilton quaternions. Denote right multiplication by a*i+b*j+c*k by R, and put
N=a²+b²+c². For a nonzero integral triple the complex structure is

    J_q = B R B^(-1) / sqrt(N).

It commutes with every actual Q8 matrix. Set E to a positive integral multiple
of -B^(-transpose) R B^(-1), clearing denominators. Then E is alternating,
J_q^transpose E J_q=E, and E J_q is positive definite: in quaternion coordinates
it is a positive multiple of sqrt(N) times the Euclidean form. These are the
Riemann conditions, so the torus is an abelian surface. The precise classical
input is Milne, Abelian Varieties, Chapter I §2, Theorems2.8–2.9. No Euclidean
metric of an earlier receiver has been identified with this polarization.

The companion checks all eight matrices, positivity and Smith forms on seven
changed axes. Their polarization types are (1,2),(1,2),(1,2),(1,1),(1,6),(1,38),
(1,3), for axes i,j,k,i+j,i+j+k,3i+3j+k,2i+j+k respectively. These are exact
examples; they do not assert a universal elementary-divisor formula.

On the i axis, B induces a degree-two isogeny from the square torus with lattice
Z[i]^2 to the original lattice torus. Its kernel has two elements; the nonzero
one is (1/2,1/2,1/2,1/2) in quaternion coordinates. Complex coordinates are
(x0+i*x1,x2-i*x3). The determinant of (B e0,J_q B e0,B e2,J_q B e2) is -2.
Thus this complex orientation is opposite the original ordered real marking.
The entire sphere of right-quaternion complex structures has the same orientation.
Original cup and puncture-sphere signs must be transported explicitly.

The affine action is x -> T+Q(x-T). Its translation T-QT is 6-torsion, hence an
algebraic translation of the abelian surface, and Q is a holomorphic integral
lattice automorphism. The punctures form the algebraic torsion coset T+A[3].
Consequently this is an algebraic realization of the actual punctured carrier,
with explicit new Hodge data, not merely a rank match.

## The projective quaternion family has a real restriction

This is an application of Fujiki's established classification, not a new general
theorem: Finite Automorphism Groups of Complex Tori of Dimension Two (1988),
Lemma5.6 and Proposition5.7, with Proposition5.9 for the rational (1,1) space.
The source distinguishes nonalgebraic members from singular abelian surfaces;
the projective members are isogenous to squares of CM elliptic curves.

Here is a direct check in the literal coordinates. The commutant of left Q8 is
right H. A complex structure in that commutant is right multiplication by a
unit pure quaternion q. If the torus is projective, average an integral Riemann
form over Q8. The result is still integral, compatible and positive. The space
of Q8-invariant rational alternating forms is precisely the three-dimensional
span of the right-i, right-j and right-k forms above; the companion checks that
dimension by the full invariant equations. Compatibility with J_q forces its
pure quaternion r to commute with q, hence r is a nonzero real multiple of q.
Since r is rational, q has rational direction. Conversely every rational
direction has the displayed integral Riemann form. The field Q(r) is imaginary
quadratic. The rational quaternion space is a two-dimensional right Q(r)-space;
the actual lattice is commensurable with a sum of two lattices in Q(r). This
gives an isogeny to two copies of the corresponding CM elliptic curve.

The retained C49 elliptic curve is E0: w²=(v²+1)(v²+9). The exact coordinate
2(v-i)/(v+i) takes its four branch points to 0,infinity,1,4. The Legendre formula
therefore gives j(E0)=35152/9. This is not an algebraic integer. Milne, Modular
Functions and Modular Forms, Corollaries12.15–12.16, gives integrality of the
j invariant for a CM elliptic curve. Thus E0 is not CM. A nonzero homomorphism
from a CM elliptic curve to E0 would be an isogeny and would preserve its rational
endomorphism field, a contradiction. The weight-one equivalence for abelian
varieties consequently gives zero for every rational Hodge H1 map from any of
the projective Q8-compatible carriers above to E0, even without equivariance.
Changing the complex structure so that Q8 is no longer holomorphic, using other
C49 factors, or seeking higher-degree correspondences is not excluded.

## Rational mixed-Hodge splitting and an exact integral obstruction

Use ordinary homology with its dual mixed Hodge structure. Removing the 81
points gives the exact sequence of torsion-free lattices

    0 -> Z(2)^80 -> H3(U,Z) -> H3(A,Z) -> 0.

The first term is the puncture-sphere quotient of Z^81 by the sum relation.
It has weight -4. The compact quotient has weight -3. The dual cohomology
sequence has compact H3(A) as its weight3 subobject and residue Q(-2)^80 as
its weight4 quotient. Matrices below use homology columns; cohomology uses
their transposes. The real/complex orientation reversal does not change weights.

All 81 translations by A[3] are algebraic on U. Their rational average E is
therefore a mixed-Hodge endomorphism. On compact homology it is the identity;
on the residue augmentation quotient it is zero. Hence E is a projector whose
image maps isomorphically to compact H3(A). This gives a rational mixed-Hodge
section. Q8 normalizes the translation group, so the section is Q8-equivariant.
The source inputs are Deligne, Theorie de Hodge II, Theorem2.3.5 for strict
morphisms and Theorem3.2.5/Corollary3.2.15 for functoriality and the pure compact
case; localization here also follows by blowing up the points and using the
normal-crossing residue sequence. The construction of E is receiver-local.

The integral/history companion derives the actual translation matrices from
moving the retained coordinate slices. For a,j in {0,1,2}^4, and with S0 equal
to minus the sum of the other spheres,

    F_a = [[I4,0],[B_a,P_a]],
    B_a(j,i)=1[j_i<a_i]-1[0<a_i],  P_a S_j=S_(j+a).

It checks all 6561 products and all 648 Q8 semidirect squares. Their average is

    E=[[I4,0],[K,0]],  K(j,i)=-j_i/3.

Thus the rational section is S=(I4,K)^transpose in block notation, and its
denominator is exactly3. The integral points of its graph project to 3Z^4,
of index81 in compact H3. This is not an 81 denominator for the section.

Any two rational mixed-Hodge sections differ by a morphism from a pure weight
-3 structure to a pure weight -4 structure. Strictness forces that morphism to
vanish, so this rational section is unique. Because K has nonintegral entries,
there is no integral mixed-Hodge section. But 3S is integral and is still a
mixed-Hodge morphism; it splits the pullback extension along multiplication by3
on the quotient. The integral extension class therefore has exact order3.

The independent integral Q8-module shear constructed in this campaign still
exists. It differs from S by explicit denominator-three entries and cannot
preserve this mixed-Hodge structure. This is a precise comparison between the
original integral marking and a genuine algebraic carrier. It neither supplies
a C49 comparison nor proves an arbitrary Hodge class algebraic. Native cellular
cup/de Rham maps, other complex structures and original benchmark markings remain
separate persistent questions.
