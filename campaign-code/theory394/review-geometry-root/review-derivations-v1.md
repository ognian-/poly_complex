# Theory394 independent geometry/root review

This is a fresh advisory review of exactly the twenty geometry clauses and
eight root clauses in the assignment. It does not admit an atlas result,
change the grammar, close a benchmark gate, or close any broader parent.
`automatic_promotions = 0`. Primary evidence is preserved. The reviewer has
written only inside `campaign-code/theory394/review-geometry-root/`.

The exact calculations in the companion receipts are independently composed
checks using the specified frozen operands. They are not formal proofs. The
scope of each enumeration is stated; in particular the review does not claim
an independent enumeration of all 1296 subdivision cells or all AF path
matrix units. The source theorems remain imported theorems, and no new native
constructor is authorized by this review.

## 69: integral Tate descent to F9

I accept the F9 construction on its stated actual quotient. Its integral
step does not follow merely from the characteristic polynomial; the supplied
module argument is the essential bridge. Squaring the F3 Frobenius gives a
scalar factor -3 and the quadratic factor q=X²-3X+9. Their resultant 27 is a
unit at both 2 and 5. On the quadratic summand, q has discriminant -27 and is
irreducible modulo both primes. Consequently Z_l[pi] is the maximal unramified
quadratic order. A finite torsion-free module over this DVR is free, so the
actual rank-four Tate summand has rank two over that order. The actual trace-3
elliptic curve has rank one over it. The independently counted F9 model has
seven points. Thus inclusion/projection of one free rank-one summand supplies
the desired local maps on the actual Tate modules.

The required theorem is integral: the finite-field completed Hom map is
bijective, not merely bijective after tensoring with Q_l. I checked the main
theorem and Lemma 1 in [Tate's original paper](https://pazuki.perso.math.cnrs.fr/index_fichiers/Tate66.pdf).
Since the integral Hom groups are finitely generated free abelian, their
reductions modulo 2 and 5 are jointly reached by CRT. Applying CRT separately
to f and psi gives actual F9 homomorphisms whose composite is invertible
modulo each prime. Its degree d is therefore prime to 10.

The rational order-two point delta7 is fixed by pi9. Evaluating q(pi)/27
on that mod-two class gives 1, so it belongs to the scalar summand. The
selected quadratic projection kills it, as does an actual map congruent to
that projection modulo 2. This is enough for the map to factor through the
actual order-two quotient; no numerical-isogeny-to-morphism inference is
being made. The inherited quotient construction produces the pairings d and
20, and Bezout gives an integral signed divisor/curve pair of intersection
one. Composition of product correspondences then gives the integral Chow
idempotent. The two F3 trace factors have resultant 108; their naive integral
splitting at 2 is unavailable. This does not prove that every F3 construction
is impossible. Explicit isogeny equations, full NS40, specialization, retained
t and original CM15 H1/cup interfaces remain separate.

## 50, 57, 68: genuine order-two Chow differences

The upper bound uses an actual rational equivalence. Pushing
div(x-1)=2(P-infinity) along the Abel map proves 2([s]-[0])=0 in CH0 of the
Jacobian, and Pontryagin multiplication by the Abel curve gives 2Delta_s=0.
The review independently checked that the branch classes in both actual
Jacobians J11 and J13 are nonzero of order two. A torsion point alone would
not establish the Chow upper bound; the principal divisor does.

For J11 the norm divisor (1-zeta)^*Theta has degree 11 on the Abel curve.
The Albanese difference is (11I-(1-zeta)^dagger(1-zeta))s. I independently
constructed the cyclotomic multiplication matrix and found this detector
invertible modulo 2. The formula also follows by translating the divisor
back to the curve: the translated intersection contributes degree(D.C)s,
while the degree-zero restriction contributes -phi_D(s). Thus the actual
difference is nonzero and has exact order two. The detector is F243-defined;
the two translated cycles themselves are F3-defined.

The new two-primary generator is independent of the inherited nonzero
67-primary generator. A mixed Pontryagin product is killed by both 2 and 67,
hence is zero. Also delta_s squared is -2delta_s=0. Together with the retained
principal-function presentation of the old t orbit, this proves the stated
presentation for the 134 translates. The three relation conditions are
necessary by degree and the two torsion detectors, and sufficient by the
displayed presentation. This is an orbit-subgroup theorem, not a universal
classification of the full functional kernel.

For J13 the theta detector is (g-1)s=5s=s, so its difference has exact order
two. Translation preserves the entire divisor functional, not just theta
degree. Projection from J13 times J11 proves that adding this difference to
the retained signed degree-one cycle gives a new exact order-two difference.
The inherited full divisor basis and the absence of cross-Hom terms are
inputs. None of these cycle comparisons supplies the original weight-one
map.

## 15 and 31: full geometric product Picard lattices

The product sandwich is sound. For a principally polarized abelian variety,
NS embeds integrally in the Rosati-fixed endomorphisms. In a product, the
diagonal entries of a Hermitian block matrix lie in the full actual NS,
and each upper off-diagonal entry is an arbitrary actual endomorphism.
The divisor obtained from (pr1+q pr2)^*Theta by subtracting its two diagonal
pullbacks has exactly the q/q-dagger off-diagonal block. Hence the inherited
full NS25 and End50 supply every block, not only an independent rational
subspace. This proves ranks 100 and 225 for the square and cube.

I independently checked all fifty arithmetic and fifty Rosati identities at
each precision 64 and 128, and the rank-100 mod-two matrix. The rank-225
claim is justified by the block construction rather than a new explicit
225-column review computation. The symmetric theorem-of-the-square relation
is an equality of rigidified line bundles and hence of CH1 classes; its
matrix shadow alone would not suffice.

These are full geometric bases defined over F243. The F3 Frobenius action on
them is not a statement that every basis divisor is F3-defined. The product
NS100/225 lattices are different from the disjoint-union NS50 receiver and
from F3-invariant sublattices. Original higher-product identification and
crystalline or characteristic-zero markings remain missing.

## 17: finite commutator products, not just their closure

The separate reconstruction starts from the inherited integral Lie basis
and every displayed actual K0 matrix. It verifies determinant one,
H-unitarity, p-integrality of each matrix and inverse, reconstructs every
Ad(g)-I image, and computes the complete local Smith valuations. Thus the
linear loss c is independently checked, with c=0 at 3 and c=1 at 5.

Here is the nonlinear implication in a form that keeps the finite-product
claim honest. Fix the finite displayed list g_j and consider the logarithm
F of the ordered product g_j exp(X_j)g_j^-1 exp(-X_j), on X_j in p^m L.
Its derivative at zero is the finite sum A of Ad(g_j)-I. A Smith splitting
chooses a right inverse R of A with denominator loss at most p^c. Write
F(X)=AX+N(X). On the stated odd-prime matrix logarithm domain, N has order
at least two and its difference on this ball gains at least m in valuation.
At p=3, m=1 still suffices: denominators in higher logarithm/BCH terms do not
erase the gain; the first possible p-denominator occurs in degree p, whose
remaining p-1 factors have valuation at least m. At p=5, m=2 gives still
more room.

For target y in p^(m+c)L solve X=R(y-N(X)) in the selected finite-dimensional
domain. The loss-c right inverse leaves a strict gain m-c>0, so this map
preserves the complete depth-m ball and is a contraction. Its limit gives
F(X)=y with the same finite list of commutator factors. No passage from an
infinite word to the abstract subgroup is required. Consequently
[K0,K_m] contains K_(m+c) at (p,m)=(3,1),(5,2).

A ratio of two honest splittings which extends to the stated K0 is a
character and therefore kills these commutators. This proves the two
triviality depths. It does not assert the existence of the surviving
order-five character, an exact conductor for the original chart, or any
unprovided chart/K0 identification.

## 18: all 89 families and the nonsemiample Hodge bundle

I independently enumerated all nonzero ordered branch quadruples with sum
zero modulo 19 and re-evaluated the signature predicate. The count is 1842,
with 89 sorted multisets. For every multiset I independently constructed the
k=1 companion pair, tested each eigenspace for a common invariant line, and
classified the three local projective transformations. The other embeddings
are Galois conjugates; the review does not miscount them as independent
families.

The period substitution is correct. With a,b,c in (0,1), the segment period
has the nonzero beta factor and hypergeometric parameters b,1-a;2-a-c.
All four numerator-minus-denominator differences are nonintegral because
the four branch residues are nonzero. [Beukers–Heckman's original Proposition
3.2 and Levelt theorem](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf)
identify the companion realization. The primitive-order-19 or nontrivial
unipotent alternatives exclude finite exceptional subgroups and the torus
normalizer. A proper connected algebraic subgroup would force a fixed point
or pair. The independent irreducibility check rules these out. Thus the
connected projective Zariski closure is PGL2. Restriction to finite index
preserves that identity component, establishing the finite-base-change
exclusion of a deck-equivariant rank-one local subsystem.

For the second application, the Fermat base has genus 153, degree 361 over
the lambda line, and local ramification 19. The actual five listed characters
have Hodge type (2,0), and hence polarized unitary monodromy. The finite local
monodromy is killed by that ramification. After choosing the permitted
resolved/semistable model, these systems extend over the compact base as
unitary flat Hodge factors. Their global monodromy remains infinite by the
finite-index argument. [Catanese–Dettweiler Theorems 1.1 and 1.2](https://www.mathe8.uni-bayreuth.de/de/team/prof-fabrizio-catanese-old/pdf/148.pdf)
give nefness and the finite-monodromy criterion for semiampleness. Since a
quotient of a semiample bundle is semiample, the infinite-monodromy quotient
obstructs semiampleness of the Hodge bundle.

This application is accepted with its allowed model/base-change convention;
the receipt does not serialize all resolution charts. No isolated CM fibre,
non-equivariant projector, prescribed CM19 variety, or original same-surface
mixed H1/cup problem is excluded or solved. The individual (1,1,5,12)
monodromy result is inherited Theory377, not a new independent discovery.

## 19: Fano incidence

The relative flag calculation uses the lines convention consistently.
Since c(Q)=1/(1-h), the relevant Segre pushforwards are 1,-h,0 in degrees
4,5,6. Multiplying the three residual cubic factors by (h+xi)^3 and pushing
gives 36h². I independently recomputed this polynomial and the separate
Grassmannian degree 108. The universal line over a general complete
intersection curve gives an actual surface cycle with multiplicities;
generality is over the indicated parameter field. Its full class remains
inside V, so it cannot activate a source mechanism requiring a nonzero
complement.

## 20 and 21: local gluing and integral wall torsion

For the conic family XY=tZ², relative dualizing O(-1) restricts to O(-2)
on a smooth conic and O(-1) on each central line. The normalization sequence
therefore identifies the node fibre with H1 on the central curve. Relative
duality and the trace-one normalization select the extension of the frame;
the identity comparison uses the explicitly ordered residues and matching
map. It is a result for that rigidified linear model. A value at the node
without the trace rigidification would not determine a unique holomorphic
frame. The retained Blaschke-to-model scalar and all six same-energy terms
remain uncomputed, exactly as required by the scoped statement.

On the wall component, the projective-bundle formula and the exact order of
M prove xi²=l xi, 2xi²=0, and pushforward(xi²)=l not zero. Thus the torsion
class has exact order two in integral CH2. Rationalization kills it. A
rational bridge with two special points has a Gm automorphism group; a
degree-zero line bundle on it does not remove that continuous stabilizer.
This is a real restriction on a proposed finite S2 quotient. Survival under
the endpoint identifications, stabilization choices for other degrees, and
the universal push remain distinct unresolved calculations.

## 22: the actual elliptic-base Rees cover and a changed log-CY open

The equation w²=tf is shorthand for the inherited branched double cover of
the elliptic curve E, not a new double cover of P1. Theory391/392 explicitly
records the genus-two cover C of E and its integral sheet marking. I first
tested the potential hyperelliptic interpretation; it would give -I on H1
and contradict the serialized swap, but it is not the inherited receiver.
This concern is resolved by the actual base E. A clarifying description
should retain that base, because the abbreviated equation alone loses it.

For the actual bielliptic cover, t=s^e gives the stated even/odd normalizations
and the inherited deck action to the e-th power. Nontrivial odd monodromy
obstructs good smooth proper reduction; even ramification explicitly gives
the constant normalized cover. This establishes minimum even ramification
two without altering the supported 2,1,1 multiplicities.

The new open in (P1)^3 has rational boundary degree (2,2,2), so its boundary
is ample and K+B is Q-linearly trivial. The SNC coefficients, including
the colliding coefficient 4/5, are at most one. Blowing up the two crossing
weight-2/5 components of the total family has crepant exceptional coefficient
-1/5; this is a failure for that crepant model and those weights, not a
universal impossibility. Finally, every degree-three class of the target is
a triple degree-one product. Rational graded commutativity makes such
pullbacks vanish on a receiver with rational H1 rank two. This proves the
specified target-route obstruction; it says nothing about vanishing of the
original H3 or completion of all 95 marks.

## 23 and 29: abstract K3 gluing and induced Kummer actions

The independent Gram calculation gives an even unimodular lattice of
signature (3,19), with glue index 81. Each discriminant group has order 81,
and the gluing graph projects isomorphically to both of them. An element in
the glued lattice supported on just one rational summand therefore lies in
the original summand lattice. This proves primitivity and removes the
abstract embedding obstruction. It supplies no geometric 3-adic marking or
membership certificate for the original generators.

For an affine lift normalizing inversion, the translation is 2-torsion.
If the chosen lift cubes to inversion, replace it by its negative to get an
order-three lift without changing the Kummer action. Its translation can be
removed because the norm-zero part of the C3 module A[2] is the image of
g-1. The possible rational fixed dimensions are zero and two. The rational
wedge-square fixed dimensions are four and two, while the exceptional-point
orbit counts are six and eight. I independently enumerated every allowed
translation for the two mod-two types. Each H2 fixed rank is ten. Thus the
retained rank-six target action cannot be intertwined by this entire induced
class. Non-induced Kummer actions and unmarked maps remain possible.

## 24 and 32: the nonexternal graph object

The map factors through the actual rational curve and an elliptic degree-two
map. On that curve, the tangent-normal extension splits because H1(O(4))=0.
Its pullback normal bundle is L plus L-inverse, with deg L=4 on the first
elliptic factor. Both normal Chern classes vanish: c1 cancels and c1(L)²=0.
GRR therefore contributes no omitted higher normal terms. The graph class
can also be computed first on P1 times E: its two divisor terms push to the
displayed point and twice-the-rational-curve classes. This justifies the
complete Chern character, rather than inferring it from a degree-two shadow.

The local-to-global Ext spectral sequence gives an upper bound from
H²(O_B), H¹(N), and H⁰(det N). Kunneth and the elliptic degrees give
binomial(512,2)+4*512+1=132865, below 523779. This requires no degeneration
claim. The one curve coefficient and zero tau prevent the full rank-18
predicate. The actual K3 carrying C0 is kept separate from the original
Picard19 source. Low Ext by itself does not produce the source object.

## 33: all seven rational boundary lifts

I checked every literal rational identity after reduction by
x(x-1)(x-2)(x-3)(x-4)=a(a+2iu³). Their denominators are units on the
specified overlap. The chart transition nB=(i/12)u²a modulo a² gives the
two stated coefficient formulas. Regularity makes A degree at most two,
B degree at most five, with the single relation B5=(i/6)A2. This produces
the eight-section triangular basis. Quotienting by the canonical global
section leaves seven independent connecting classes in the retained exact
sequence. The three-chart construction using zero on S minus C0 gives
actual cocycles, and the overlap sums telescope with the frame transitions.
The seven lifts are genuine progress; the three normal-class lifts and the
full mixed obstruction matrix are not supplied by this calculation.

## 43 and 51: H1 idempotents and coefficient boundaries

The actual geometric rational End algebra is the inherited division algebra.
A further skeptical check tested whether it could instead be M5 of its
quadratic center. It cannot for this receiver: in Q(g), g²=-11, the central
alpha=-12+3g has valuations 4 and 1 at the two primes over 3. The extension
Q(zeta11)/Q(g) is unramified of degree five there, so the cyclic algebra has
local indices five. A degree-five central simple algebra with such a local
index is division. The separate exact receipt checks these valuations and
the residue degree. The inherited Theory389 dimension sandwich identifies
this with the full geometric algebra, since no power of alpha and its
conjugate can coincide. Equivalently, an elliptic fifth-power isogeny would
contradict the actual Newton slopes 1/5 and 4/5. Thus an F3-only restriction
is not required for the argument below; the geometric receiver is essential
and has been checked, rather than inferred from its dimension 50 alone.
A swap-commuting idempotent has blocks (a,b;b,a). Its two diagonalized actions
a+b and a-b are idempotents in that division algebra and hence each is zero
or one. Thus the four possible rational actions are zero, identity, and the
two half-swap projectors. The latter are not integral on the actual Tate
lattice. An integral correspondence induces an integral Albanese/Picard
homomorphism; faithfulness of its Tate action rules out these halves. This
proves the claimed integral H1 restriction, while the rational half-swap
graph supplies the honest proper rational Chow projector.

The Cartier obstruction is likewise exact but coefficient-specific: every
Z-linear functor sends an order-five morphism to an order-five morphism,
and multiplication by five is invertible in the indicated characteristic-
three formal-group category. Its image must therefore vanish. An extra
integral or prime-five operand is required to retain that datum. No variance
convention is changed, and root66's divisor-factorizing projector cannot be
used as a missing H1 map.

## 47: changed F2 corestriction

The old specified contracted line is invariant, but its perpendicular
quotient has Frobenius multiplicities (3,3), whereas the target has (4,2).
An equivariant rational isomorphism with that exact kernel is impossible.
The new integral matrix N=M0+S M0 A has rank six, satisfies S N=N A, has
image index eight, and has a one-dimensional anti-invariant kernel; all
these claims were independently checked. Because the source Picard lattice
has the inherited unimodular dual divisor basis, M0 is realized by actual
product-divisor correspondences over F4. Corestriction realizes N over F2.
Thus this is more than a Frobenius-commuting matrix, but it deliberately
changes the old kernel and is not integral surjectivity, an isometry, an H1
map, or a characteristic-three bridge.

## 56, 60, 61: retained diagrams, marks, metrics, and the C4 boundary

For 56 the conjugating shear F_j commutes with B and sends the mean retained
vertex to the selected vertex. Conjugating the four nested commuting
idempotents makes them self-adjoint for F_j^-t F_j^-1. I independently
verified all twelve resulting projections and their common metrics.
Simultaneous self-adjointness is equivalent to orthogonality between unequal
joint eigenspaces, giving exactly the stated family of metrics. The cyclic
transition products telescope. The Euclidean inverse-Gram factorization
also proves the Cayley–Menger identities via the standard simplex determinant
identity; the primary numeric determinants were read rather than independently
enumerated again. None of these forms is identified with an original Work2
or CM polarization.

For 60, the circle contraction has two integral unit pairs and its two
primitive homology classes. Tensoring proves the T3 and T3-times-interval
homology and signed exterior cup statements. The full subdivision is on
four coordinates, each of period three, refined to period six; it is not a
three-axis torus. The factor formulas give ds=sd and ps=1 integrally.
The review independently checked every one of the 85 stored fine chains,
their boundaries, their exact collapse to the old columns, and the retained
sole relation. A split injection of free chain lattices preserves the
primitivity of the old rank-84 sublattice. The monotone factor collapse
preserves the ordered cup, and the cubical tensor sign rule preserves this
property. The full 1296-cell primary loop was inspected, not independently
repeated.

The completion caveat is essential. The factor homotopy can raise degree
three to four. In the period-six full four-torus 3-skeleton, H3 has rank
1299; in the old period-three 3-skeleton it has rank 84. These values follow
from unchanged lower Betti numbers and the cell Euler characteristics. Thus
there cannot be a homotopy equivalence of these entire retained skeletons.
This does not damage the exact split retention of the 85 selected chains.
The Haar and metric normalizations do not erase this distinction.

For 61, graded commutation with all exterior creation maps determines every
fiber block from degree zero. The adjoints give the same necessary structure.
The degree-one boundary forces the origin matrix to commute with all four
translations. Conversely a symmetric convolution matrix tensor identity
commutes with every specified operator. Its real dimension is 1+80/2=41.
Partial fiber trace followed by translation averaging is the orthogonal
projection for the fixed Frobenius norm and is positive and unital. I
independently checked all entries of the two projected origin metrics,
translation invariance, the strict Gershgorin bounds, and both exact
distances. This establishes the unique nearest metric in the declared
algebra. It cannot repair the missing C4 homotopies; the rank-80 top defect
and original attachment/polarization questions remain.

## 63: signed third coherence

Use the differential on homogeneous multilinear maps. Since delta F2 is
E m-m(E tensor E), applying delta to the four terms of R3 cancels the
E m terms in pairs; the two residual triple products cancel by associativity
in the target. Thus delta R3=0 with the displayed Koszul signs. The tensor
homotopy K3 has delta K3=1-P tensor P tensor P. The side conditions imply
R3 P^3=0. R3 has degree -1, hence
delta(-R3 K3)=R3 delta K3=R3. In particular F3 has degree -2, and this odd
sign in the composite rule is essential.

I implemented a separate ordered-path DGA, checked all basis triples on a
two-edge path, and repeated the stated three-control sample families on
both actual lengths 788 and 500. These validate the sign convention and
the actual finite samples. The general argument applies to the product
using h_X tensor identity and the algebra inclusion of the other path.
Neither set of samples is an exhaustive tensor-basis test on 394000 squares.
All higher coherences, an original primitive two-cell and physical/Floer
interfaces remain open.

## 66: Chow composition and descent with the same image

I independently verified the full C W=M and C W C=C identities, rank 14,
the displayed coefficient denominator 330, the action denominator 10, and
all ten serialized conjugate factorization matrices. Actual product
curve/divisor correspondences compose by their middle intersection degree,
so C W C=C proves equality in rational Chow, not just equality on a
realization.

For the averaging step, merely having the same numerical image would be
insufficient. Here rational symmetric divisor representatives supply the
needed stronger assertion. The kernel Pic0 of Pic-to-NS is anti-invariant
under inversion, so its symmetric rational part vanishes. Thus the
symmetric CH1_Q subspace identifies with NS_Q. Each conjugate correspondence
has image in the same actual symmetric divisor subspace and acts there as
identity. It follows as product correspondences that e_a e_b=e_b. Averaging
over the finite swap/Galois group remains idempotent, and transfer with
rational coefficients descends the cycle. This step does not cancel an
integral denominator. Any integral correspondence acts integrally on the
actual NS lattice and therefore cannot realize this exact denominator-ten
matrix. The displayed denominator 330 is a presentation bound, not a
minimality theorem. H1 and the 67-primary Chow difference are not retained
by this rational divisor projector.

## 71: corrected PF state, finite factors, Toeplitz, and nuclearity

Only v2 and the explicit correction receipt are eligible. I independently
checked all nine positive rank-one three-step incidence matrices and the
nineteen ratios of the six density exponents. The matrix-unit witness has
different PF diagonal weights, rejecting the v1 tracial claim. The finite
positive invertible diagonal D persists under the tagged embeddings.
Dividing by D makes the weights constant inside every endpoint block;
the algebraic trace identity extends by norm continuity. The resulting
trace is faithful, and its extremal phase restrictions yield factors.
The periodic rank-one incidence gives unique trace in each phase, and
unbounded matrix sizes exclude finite type I. The finite-dimensional
exhaustion gives hyperfiniteness. A bounded invertible density has the same
normal representation class, so the PF GNS algebra has the stated nine
II1 summands, with a nontrivial inner modular action.

The Toeplitz vacuum repairs unequal-length prefix multiplication: with the
vacuum between a prefix and the adjoint prefix, only exactly matching finite
words survive. Terminal-vertex matching gives each endpoint block, and the
sum of the selected diagonal matrix units is a finite corner projection.
Its change with stage prevents an inferred compatible unital limit map.
The Cuntz quotient kills the vacuum. The downward maps have positive scalar
weights on each common-tail partial trace, sum to the identity on an old
diagonal, and preserve the stated PF weights and grade/modular ratios.
These are CP, not multiplicative, comparisons. The review inspected the
complete loops but did not independently re-enumerate all 10092/34362 units.

Every automorphism permutes the nine extreme traces, so their uniform average
is invariant under any group action. The equivariant ucp trace map induces
a ucp retraction of the reduced crossed product onto C*_r(G), with the group
algebra inclusion as a section. Nuclearity passes to this retract. The
classical nuclearity/amenability theorem would then force G to be amenable.
The obstruction therefore applies to F2 actions with nuclear reduced crossed
product, including the source construction's kind of amenability. The
source 2610.01460 explicitly constructs a different AF algebra; its theorem
is not contradicted. Lance's theorem remains imported classical authority;
the supporting receipt verified a publisher abstract, not a newly read full
proof or a Lean theorem. The original state, cup, metric and generator maps
remain missing.

## 72 and 73: mode conditioning, perturbation, and the new metric qualification

Whole differential pairs reduce B and B-transpose. Removing them from the
rank-five K gives an orthogonal projection with nonnegative principal minors
summing to one. I independently computed every required-rank minor for
both single-pair removals and the double removal. These are literal coordinate
laws of the transported residual projector, but the conditioning event
was in the changed normalized mode basis. It has probability one there.
It is not an old coordinate event. The unital retraction additionally keeps
H0, has the claimed rational homotopy, and fails the explicit pointwise cup
test. All six earlier coordinate failures remain relevant.

For 73 I rebuilt the matrices over Q(alpha,beta), not just at finitely many
parameter values. Every SDR identity holds symbolically. The transferred
h1-to-u2 differential is -alpha beta; the displayed cycle is closed for the
changed D. The nilpotent source resolvents, including their signs, agree
with the pinned 2609.27799 formulas. Its geometric locality, G4/G5, cyclic
and continuum assertions have not been imported.

The additional cross-lineage metric obstruction has a full proof. Let
P=i'p'. The symbolic calculation gives

    P h1=h1-alpha v1,  P v1=0,  P u1=-beta u2,
    P u2=u2,           P v2=v2.

Suppose H is symmetric positive definite, [H,B]=[H,B-transpose]=0, and
H P=P-transpose H. A harmonic vector is H-orthogonal to both im B and
im B-transpose: commute H past B or B-transpose in its pairing. Therefore
the P-adjoint identity on (h1,v1) gives alpha times ||v1||_H²=0, so alpha=0.
The same identity on (v1,v2) gives <v1,v2>_H=0. Since u_i=Bv_i and
B-transpose u_i=3v_i, commutation gives
<u1,u2>_H=3<v1,v2>_H=0. Applying P-adjointness to (u1,u2) now gives beta
times ||u2||_H²=0, hence beta=0. Conversely H=I works at zero perturbation.

Thus a metric meeting all three requirements exists **if and only if both
parameters vanish**. The split metric supplied by the HPL service is a valid
positive metric making P self-adjoint, but it necessarily violates an
original B/B-transpose commutation guard at every nonzero perturbation.
This is stronger than testing four numeric controls. It is a mandatory
qualification when composing the new HPL producer with the original metric
lane; it does not reject the finite HPL construction itself. An actual
named attachment with its incidence, cup and markings remains the next
missing consumer.

## Corrections and limits

The sole new mandatory qualification is the universal metric obstruction for
73. Two nonblocking description clarifications are recommended: retain the
elliptic base in the Rees equation for 22, and describe 60's full original
carrier as four coordinates of period three. The initial hyperelliptic
concern for 22 was explicitly withdrawn once the inherited receiver was
read; it is not a defect in the actual bielliptic construction.

The review's first computation attempts had two harness errors: a Smith
test was initially performed over QQ rather than ZZ, and a tall integer
matrix's returned zero Smith entries were initially sent to a finite
valuation conversion. Both were corrected in the review code, and the
failed logs are retained. Neither was a fault in primary evidence. All
final computational claims refer to the successful receipts.
The initial topology/sign checker was stopped to replace repeated prefix
sums by the same exact linear-time cumulative sum; the successful v2 log
records that run. No mathematical fixture was changed.

No original benchmark gate or broad parent closes. Computational identities,
written geometric realizations, imported theorems, selective independent
reconstructions, formal proofs, and native constructors remain separate
authority classes. There are no new formal proofs or native admissions in
this review.
