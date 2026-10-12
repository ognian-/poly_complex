# Independent geometry and root review, Theory392

This is an advisory review of twenty geometry tests, five root tests, and the new
relative-gauge test71. It does not admit records, mutate the atlas, or close any
parent. The reviewer read the frozen producer derivations and inspected their
implementations, then wrote separate reconstructions. Reusing an actual marked
matrix as an input is distinguished from reusing its claimed conclusion. The
finite reconstructions, their exact invocation logs, source locators and pins
are included in this directory. No mirror content was changed.

The proposed statements survive with the qualifications below. In particular,
the broader tests17,18,20,21,23,24,32,33,43,47,51 still have substantial original
operands absent. Their changed bounded results are not completion of those
original constructions. The mathematical authority ranges from a written
conditional argument to independently reconstructed exact finite arithmetic;
none of this review is a Lean kernel proof or a native constructor admission.

## 69: universal quotient parity

The proof actually addresses every integral divisor and every integral Hodge
curve class on the declared complex quotient, rather than only the known
pushforward-curve family. This is the decisive improvement over a lattice-family
parity observation. Here are the separate steps checked.

The two CM types for conductors7 and11 have trivial stabilizers. For a Galois CM
field this is the primitive-type criterion, and the primitive-type classification
gives simple abelian varieties with their displayed rational CM fields as full
endomorphism algebras. The integral cyclotomic action already contains the full
maximal order. Different simple dimensions exclude Hom between the factors.
The relevant standard implications are independently source-checked in Milne,
*Complex Multiplication*, Corollary1.10 and Proposition3.13, pages12 and30 of
[the notes](https://www.jmilne.org/math/CourseNotes/CM.pdf).

For a divisor L on B, the polarization morphism of phi*L kills ker(phi). Under
the product principal polarization it is a pair of symmetric integral
endomorphisms, because the cross Hom groups vanish. Each branch class delta is
a cyclic vector for O_K/2: its orbit is the full branch module. If a kills delta,
commutation implies it kills that entire module. Faithfulness then says a is in
2O_K. Dividing by2 preserves symmetry, so the divisor class phi*L belongs to
2NS(A). This division is in the full endomorphism order; it is not division in
an arbitrary unsaturated selected-divisor basis.

For curves use homology, not degree2 cohomology. H_2(B,Z)=wedge²L_B, with
L_B=L+Z(h/2). Every class is k+h wedge w/2. Its cross-factor rational Hodge
component is zero, since that component identifies with Hom of the two weight1
structures after polarization. Reducing the zero cross tensor modulo2 gives
u tensor b=a tensor v. With both u and v nonzero, apply linear functionals
nonzero on u and v: a=lambda u and b=lambda v with the same lambda. Thus
w=lambda h+2w', and the apparent fractional wedge is integral in wedge²L.
Pairing with phi*L is consequently even. This is a necessary Hodge condition,
so no integral Hodge conjecture or algebraicity converse is being assumed.

The independent code checks both full branch modules, the full rank15 cross
map, and a changed non-coordinate h. Setting v=0 drops that cross-map rank to10
and exhibits exactly where the proof fails. Isogenous factors also invalidate
the cross-Hodge step. The special characteristic3 NS order cannot be substituted
for the complex CM order. The conclusion excludes a single integral
curve/divisor degree1 Lefschetz splitting, and its relative generic-fibre
version; it does not exclude every higher-rank projector.

## 50 and57: actual Chow torsion, including both bounds

The saved polynomials A and B were evaluated independently, using a fresh
coefficient-by-coefficient recurrence for the branch y(2)=1. The result has
vanishing order67 at P and pole order67 at infinity; the polynomial norm is a
nonzero constant times (x-2)^67. Odd pole order prevents cancellation between
the x-polynomial and y-polynomial leading poles. There are therefore no missing
zeros or poles, and div(f)=67(P-infinity). Mumford arithmetic independently
checks that t is nonzero, 67t=0 and4t is nonzero.

Pushforward of this principal divisor by the Abel embedding gives an actual
CH_0 relation on J. Proper Pontryagin multiplication by C gives
67(t_*C-C)=0 in integral CH_1. This step does not assume that an arbitrary
torsion point automatically makes its translated curve Chow torsion: the
explicit principal function is the supplied producer.

For the lower bound, pull back the intersection of theta with t_*C along the
translation. Its degree is5. Translating a degree5 zero-cycle adds5t to its
Albanese image. Jacobian autoduality with the infinity-based Abel convention
identifies i*(t_t*Theta-Theta) with -t. This yields4t. The minus sign is also
consistent with the elliptic normalization t_t*O(0)=O(-t), and with the
negative inverse convention in Lütkebohmert's *Rigid Geometry of Curves and
Their Jacobians*, Theorem5.1.6(d) and the discussion after2.9.16
([book PDF](https://math.bu.edu/people/yangzhe/Lutkebohmert_RigidCurvesJacobians.pdf)).
Thus a rationally trivial integral difference would give zero Albanese image,
contradicting4t. Since67 is prime, the exact order is67. Translation acts
trivially on NS, so all25 divisor functionals really agree. Tensoring with Q
kills this specified difference, including after division by5. These are
statements about the frozen translated pair, not the universal Chow kernel or
an integral degree1 cycle overF3.

## 43,51 and66: actual curves, projectors and descent

I reconstructed Phi and the integral R from the preceding actual marked
receiver, rather than using the new complement matrix as a theorem. A saturated
kernel basis gives a unimodular [Phi,K]. The action on K has order10, rank40,
four fixed directions and36 unit Smith factors for the cyclic H1 presentation.
Hence H1(C10,K)=0 integrally, including at2 and5. The regular/complement Rosati
cross block has rank9; an integral splitting has not become an orthogonal one.

The independently reconstructed orthogonal retraction
Ro=(Phi^t H Phi)^(-1)Phi^t H satisfies Ro Phi=I. Its projector is H-self-adjoint,
C10-equivariant and denominator11. Evaluating the rows in the actual selected
norm-curve pairing basis gives denominator11 for Ro and33 for R. The producer's
full retained-family basis supplies the corresponding least-denominator test.
Minimality is only in that retained curve lattice, and cannot exclude a curve
outside it. Exact covariance with the orbit of Phi was checked. On the full
five-dimensional fixed space Po-I has rank4; only the one regular fixed
direction is an identity direction.

There is no promotion from a numeric projector to a Chow projector here: actual
rational curves C_i and actual divisors D_i have deg(C_i.D_j)=delta_ij. For
Pi=sum C_i x D_i, the middle intersection in composition is a zero-cycle and
proper pushforward takes its degree. Thus Pi²=Pi in Chow even if that
zero-cycle is not equal to an origin in CH_0. This is the precise reason the
cycle-level statement follows. Degree reasons also show Pi acts only through
the corresponding even divisor cohomology and has zero H1 action.

Arithmetic descent requires actual orbit representatives, not arbitrary
representatives of NS coordinates. The stated D0=(1-zeta)*Theta-2Theta has
Rosati coordinate -(zeta+zeta^-1). The norm-curve representatives and all
integral order endomorphisms are F243-defined. Taking their sigma-orbits,
sigma=swap times Gal(F243/F3), gives a genuine finite orbit correspondence;
sigma^5=swap and sigma^6=Gal. The sum is therefore Galois invariant in Chow.
The rational descent step can be made explicit: apply corestriction and divide
by5. Restriction back is the original invariant class, and restriction is
injective on CH_Q because corestriction after restriction is multiplication
by5. The descended class is consequently idempotent overF3 as well. This also
explains why rational descent is sufficient and why no integral descent claim
has been proved.

For the c0 completion statement, every fixed finite integral matrix is bounded
over Z_p and preserves sequences tending to zero; the finite splitting extends
coordinatewise. Using Phi(e0) as the selected lift puts the connecting class
in the regular augmentation summand. The complementary H1 vanishing supplies
no invariant lift of1 and does not erase the inherited2/5 obstruction.

## 68: C13 marking and the signed product projector

The new algebra argument has the needed maximality guard. Zeta and pi generate
the crossed-product algebra with pi a=sigma(a)pi and pi³=alpha. Distinct
automorphism components give the three K-linearly independent pieces; the
dimension is36. On H1, pi³ has four distinct alpha-conjugate eigenvalues with
multiplicity3. Their distinct valuation vectors prevent every positive-power
collision. Any geometric endomorphism is defined over some finite extension
and commutes with a Frobenius power, so the36-dimensional centralizer is an
upper bound for all geometric endomorphisms. The displayed algebra reaches
it. This is stronger than finding only36 plausible algebra elements.

As an independent check on the curve/alpha identification, I counted the
actual curve points over F3,F9,F27 andF729; the latter traces agree with
Tr(alpha) and Tr(alpha²), and the first two traces vanish. The trace Gram has
rank18, as required for the Rosati symmetric space. Symmetric sums f+f†
are represented by (1+f)*Theta-Theta-f*Theta, so they are actual divisors;
the code is not silently calling arbitrary rational coordinates integral.
The marked signed functional has theta-degree3. Full rational NS is supplied,
while integral saturation at3 and13 remains absent.

On the dimension11 product overF3, the signed cycle
2 i13_*Z13-i11_*C11 pairs1 with the product theta divisor. Cross-factor theta
pullbacks to the other embedded curve have degree0. Thus2*3-5=1 is an actual
intersection computation. The exterior-product correspondence is integral
and Chow-idempotent by the same middle-degree contraction argument above.
The cycle is signed; no effectiveness claim is warranted. This product is
not the original CM15 surface and its divisor projector supplies no H1 map.

## 29 and31: two distinct integral markings

For29 I rebuilt all30 affine-hyperplane half sums and six coordinate pillowcase
classes. They generate exactly the published lattice, of index2^11 in the
natural marking, with even integral unimodular Gram. The source check in
Kumar's thesis, section2.4, pages15–16, explicitly identifies the affine-eight
half sums as integral Kummer classes
([thesis](https://web.mit.edu/abhinavk/www/thesis.pdf)). The other six glues use
the invariant oriented real coordinate tori: quotienting by inversion gives
the pillowcase, and its proper resolved topological class has half the torus
coefficient and the four prescribed half exceptional corrections. They need
not be holomorphic curves. Together these are actual integral classes, so
unimodularity certifies saturation in H2(Km(A6),Z), rather than merely an
abstract unimodular overlattice.

The marked graph map is integral in that basis. Keeping the180 new preimage
pairs per target exceptional curve, I multiplied the complete corrected Gram:
A G A^t-180 E E^t=361G. Here E already contains the multiplicity2 exceptional
coefficients. All sixteen groups, hence2880 terms, are included. This confirms
the local resolved-graph claim while leaving the original named Gale/K3 target
comparison completely open.

For31 the actual hyperelliptic consecutive-arc marking provides the nearest
neighbour alternating form. The companion action preserves it. I checked
(I+C)M=I, det(M)=1 and the complete transformed mod2 form. The mod2 meaning
c_i=delta_i+delta_(i+1) is compatible with the branch class relation. Thus
these are chosen integral lifts, not a canonical lift of every2-torsion class.
Prime-to3 specialization preserves the chosen local-system marking after
geometric choices. It does not lift the special-only NS25 directions to the
characteristic-zero NS5 group.

## 61: simultaneous nearest metric and original-adjoint hostile

Taking the transpose of H3d=dH2 and multiplying shows that H2 commutes with
d^td, and H3 with dd^t. All cross-eigenspace blocks vanish. On a positive
singular block, d/sqrt(lambda) is an isometry and the two metrics must be
conjugate. Minimizing the sum of their squared Frobenius distances reduces to
the ordinary arithmetic mean after that identification. Kernel blocks remain
unconstrained. This proves the displayed spectral formula is the orthogonal
projection onto the entire symmetric constraint space, not only onto a
selected family of metrics. Pinching and the mean preserve positive lower
bounds, so the unconstrained minimizer lies in the positive cone.

An orthogonal translation commuting with d acts equivariantly on these
spectral blocks. Reynolds averaging therefore commutes with this projection;
the composite is the orthogonal projection onto the intersection. I tested
the formula independently against a direct rational KKT nullspace projection
for a changed non-diagonal3-to2 differential with squared singular values1,3.
The two unique minima agree and are positive.

The separate actual-certificate checker reconstructs the486/324 pair from all
published low-rank terms, tests the eigen-relations against the actual signed
boundary, and recomputes the translation/intertwining identities and cost.
Its receipt reports the exact value17903148971/107616802500, the separate
Reynolds defect12 and the original-adjoint translation defect8. The latter is
a sufficient impossibility witness: invariant metrics and an equivariant d
force its metric adjoint to be equivariant. This construction preserves the
flat adjoint, not the original sheared one, and applies only in degrees2/3.
No infinite-domain or original-Psi statement is supplied.

## 56 and60: constrained chain choices and closed periods

For56 the Hilbert section formula is independently verified on a changed
non-diagonal metric and two composable surjections. With quotient target
metrics it composes. This alone does not imply the constrained chain optimum
composes: the actual serialized chain sections have directly multiplied defect
ranks5,1,1. The orthogonalized retained-splitting construction is different.
For V=[T,W], the positive congruence metric makes image(T) orthogonal to ker(p)
and gives the declared target metric on image(T). Orthogonal sums along the
three-step retained chain also split every composite kernel, so the selected
integral composites are simultaneous minima. The recorded zero defects were
independently multiplied. This is a constructive sufficient condition
depending on retained sections, not a canonical metric assignment on a whole
category, and the original geometric metric has not been preserved.

For60 the circle-times-cube topology gives torsion-free H0=H1=Z. I checked all
four serialized actual signed boundaries, all primitive integral basis changes,
all primitive chain projectors, and the retained primitive cycle. Tensor
determinants give the lattice index; augmentation and the normal cut period
give the separate H0/H1 image indices. The normal symmetric basis multiplies
H0 by3 but keeps the normal cycle primitive, hence the54-cell indices(12,4),
where tangential averaging alone gives(4,4). Choosing v0 rather than the
average is unimodular and gives(1,1). Positivity or orthogonal Haar averaging
does not follow from this asymmetric repair. The ordered product of three
primitive normal cycles has degree3 and27 terms; it can match the four
inherited harmonic marks. It is not a map supplying the other81 marks or the
full85/95 geometric attachment.

## 63 and71: state, Jones construction and relative gauge

For63 I independently multiplied every conditional expectation in both actual
states and all fourteen node towers. Conditional weighting gives orthogonality
for G=diag(masses), not automatically for the flat metric. Cylinder-depth
refinement and iterated basic construction have different algebras and must
stay distinct. At the first node, the central Watatani index is(1/p,1/q).
For unequal masses e1e2e1 has block weights p,q; it cannot be replaced by a
single Temperley–Lieb scalar. The matrix state has value p-q on[E01,E10].
Diagonal compression at the next inclusion has index2I, and the subsequent
mean-of-blocks relations really have scalar1/2. The interval factor is
untouched, so the chain action preserves all eight connected components.
Expectation of a child idempotent is not idempotent. No algebra-homomorphism,
connected-cube equivalence, Floer comparison or original recorder adapter is
produced by these identities.

For71 the source transfer is narrowly correct. Chambers2010 section2.2
constructs relative gauge averaging, and definitions6.1–6.3 give the two-sided
quasi-basis and index. I read those windows in the pinned local text; the
source's infinite Cuntz-tensor claim is not used as a theorem about the finite
receiver. The finite action here is independently constructed on actual prefix
vectors. The endpoint blocks were rebuilt from all307 literal end labels and
colour degrees, rather than accepted from their recorded dimensions. All35
endpoints contain exactly five grades. Direct matrix-unit multiplication
checks both quasi-basis identities on2901 units using1535 pairs. The index is
5I at every endpoint, hence5 times the unit of the direct-sum algebra.

An additional checker verifies each edge of every literal prefix against the
two subdivided roses, uniqueness of those paths, and all positive PF weights
using the positive real algebraic roots. Each of the six multidegrees has total
mass1/6 and the total is1. Since the expectation keeps every diagonal matrix
unit, it preserves this actual unequal state. Endpoint positivity preserves
all components; no graph relation or phase component is discarded. Prefix
inclusions, Cuntz relations, limits, original recorder maps, metric and cup
compatibility remain successor obligations. A finite Watatani index in a
nonfactor algebra is not automatically a subfactor Jones-index result.

## Other geometry clauses, with their authority limits

15: I independently rebuilt the three original ZZ polynomials and summed
every saved integral multiplier certificate against them. Each of the three
degree4 residues is exactly that sum. The leading coefficients are units and
every reduction uses a global monomial well-order; termination follows without
localization. No untested S-pair or global confluence assertion follows.

17: I rebuilt the eight-dimensional skew-Hermitian trace-zero space and used
new Cayley parameters5,7,11, rather than the producer's1..4. At all four places
the conjugation-difference span has rank8. This kills a conjugation-invariant
linear character of K1/K2. A character extending to the same K0 is invariant;
an arbitrary character on K1/K2 is not forced invariant. Matching the actual
chart lifts to honest K0 splittings and all ramified3/5 and H1/cup data remain.

18: I enumerated the two CM19 type orbits and stabilizers independently. Both
types are primitive and they are not Galois-equivalent. The standard
hyperelliptic factor therefore cannot map nontrivially to prescribed B19.
The branched-cover genus calculation is valid for the explicitly required
general transverse map with simple poles: the19 finite branch divisors and
the pole divisor give20d points. The slope argument is existential because
no numerical bound is supplied. Other Prym factors remain uncomputed. The
E/B cup parity obstruction uses vanishing cross Hom and the unchanged
componentwise maps and surface class; it does not exclude mixed replacements.

19: The Koszul gradient syzygies lie in the kernel of the normal map and span
it pointwise; quotient by the Euler line supplies global generation of T_X(1).
Three general sections of a rank4 generated bundle give the expected
codimension2 degeneracy locus over the rational parameter field. The twist
formula gives c2=6h²+3(3h)h+6h²=21h² and degree63. This is an actual generic
surface class in the old span. A serialized rational specialization, a
primitive surface class, and the source's nonzero-input amplification remain
absent. Nonsplitness alone cannot force a primitive Chern class.

20: The relative-spin character is evaluated on boundary homology. Doubling
the boundary doubles its mod2 evaluation, so the double-disk and broken1+1
signs are both unchanged. A relative Euler number changes by the winding of
the boundary trivialization; its complementary boundary contribution changes
oppositely. These are transformation laws. They compute none of the global
counts or determinant-line identifications that the original problem needs.
The numeric sign of the winding term depends on the stated orientation
convention, while cancellation is invariant.

21: In the quotient-line convention, P(O+M) has xi²-l xi=0 and pushforward
xi=1, xi²=l. Swapping summands identifies P(O+M) with P(O+M^-1) after twisting
by M^-1, so xi maps to xi-l and l to-l. Substitution preserves the relation.
The anti-invariant pushforward term is real data. This checks the stated one
normalization component and its endpoints; neither gluing all fine-moduli
components nor the final CH2 push is computed. Those missing global maps
cannot be recovered by averaging this one local relation.

22: At t=u²v the smooth-locus multiplicity2 component has two sheets, while
the crossing Milnor fibre is an annulus. The annulus has two oriented boundary
circles, producing the two exceptional-minus-main columns. The independent
Smith computation has two unit factors, so the global cellular model has
H1=Z^4 andH2=Z with no torsion. The recorded specialization commutes with the
displayed differential and retains(2,1,1). The zero-extension hostile instead
has ranks6,3. This is the stated topological/constructible model; an
étale/crystalline comparison and the original affine84/95 receiver are not
proved by these stalk calculations.

23: The full radical fractional basis is independently even and integral and
has index3^12. This validates an abstract overlattice candidate only. Matching
the index and discriminant cannot choose its embedding into the actual H2
marking. The quotient map deciding the geometric twelve-dimensional subspace
and the ordered weight1/KS normalization remain essential missing operands.

24 and32: For the spherical twist by O_S, the Mukai reflection gives
(r,c,s)->(-s,c,-r), which preserves algebraic Mukai support. A Fourier–Mukai
equivalence on the other factor changes only that factor. Their compositions
therefore cannot introduce a transcendental K3 coefficient. Equivalence gives
an isomorphism of graded Ext spaces, so it cannot decrease the actual inherited
Ext2 obstruction. This is a whole-operation-class argument for factorwise
equivalences, not an obstruction to all kernels or idempotent summands.

33: The sextic perturbation vanishes on the two defining lines, so the literal
curves and their difference persist. The two curves have the same ample
polarization degree, so neither nonzero signed multiple of their difference
is effective; the two opposite difference line bundles have no sections.
Riemann–Roch and base change
give the locally constant rank10 H1 family. The theta bundle has rank2 in the
polarized torus family. Over a small analytic polydisc both vector bundles
have frames, allowing any fixed central extension class to extend. Tensoring
the actual Cech cocycle and theta section gives a cocycle before truncation;
the mixed coefficient consequently has zero obstruction. The usual symmetric
off-diagonal heat equation gives1/(2pi i) times the mixed z derivative. This
is an analytic-family existence proof for the specified direction, not a
numeric rational Cech representative or the entire Hochschild obstruction map.

47: On the actual split cubic overF4, six mutually skew rational lines can be
contracted to a split rational surface, giving the integral Tate motive with
seven divisor summands. Blowing down the selected line removes one such
summand. Correspondences preserve that factorization, so every H1 map out is
zero and every degree2 image factors through algebraic divisor classes.
The characteristic obstruction is a base-field obstruction; lifting and
specializing would require a separate model. No char2-to-char3 correspondence
or target-specific desired divisor square has been supplied.

## Callable contract review

The two proposed service rows remain checked-instance candidates. Their
implementations, declared dependency pins and evidence pins were verified.
All eleven published literal calls were reexecuted via the exact Sage launcher
and their complete JSON mathematical outputs agree. A fresh upper-bound depth4
state with probabilities1/7,6/7 and unequal transition rows gives detail
ranks1,1,2,4,8 and fifteen node towers. Booleans, repeated axes, negative or
unnormalized masses, floats and extra fields remain rejected in the declared
tests. The byte/timeout limits are enforced by the public dispatcher after
admission, while the literal wrapper enforces its exact field/type/size rules.

The wrapper eagerly imports both routes, so its dependency closure includes
both tower and periodic implementations, the actual addressed cell backend
and inherited scale adapters. This explains their shared dependency lists.
The candidate registry was read and pinned; no admission/configuration file
was forged to run the public admitted dispatcher. Literal-call execution is
real, but public registered service availability and native composability
remain separately subject to root's admission boundary.
