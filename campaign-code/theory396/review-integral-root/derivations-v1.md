# Theory396 independent integral/history and root review

This is a skeptical, receiver-local review, not atlas admission. It covers every
one of the 24 integral/history records and nine root records, and the three
source-surprise inputs. The per-record receipt distinguishes independent exact
reconstruction, a new-input execution of primary code, mathematical proof
inspection, and inspection of serialized computations. The entire original
campaign is not replayed. No parent, benchmark gate, or native constructor is
closed by this review.

## An actual correction: intermediate objects in the groupoid

The 81-object fundamental groupoid has arrows v to w labelled by n in Z^4.
Multiplication m acts on their labels by

    n -> m n + floor(m w/3) - floor(m v/3).

The original `original_groupoid_v1.py` tested the proposed missing factor only
among loops based at source object zero. For m=3 this is insufficient. The
source arrow from zero to w=(1,0,0,0), with n=0, maps to the target loop of
winding e0. Its reverse maps to winding -e0; their composite is the identity.
Thus the asserted absence of a lift for this particular identity factorization
is false. The independent probe enumerates all 81 intermediate objects and
finds precisely this lift.

There is a small exact repair to the broader obstruction. Factor the target
identity at zero through target object e0, using an arrow and its inverse.
Multiplication three maps every one of the 81 source objects to zero. Hence
this factorization has no source intermediate object, so it has no lift. For
m=2,6,7,9 the originally proposed winding-e0 factor still has no lift after
all intermediate objects are considered. The identity inclusion X to U is
unaffected: it fixes every object and winding label and is an isomorphism of
these fundamental groupoids.

Root must supersede the failed m=3 witness additively in test 2 and any
source/binding statement relying on it. Neither the original geometry nor the
broader nonunit-power guard must be discarded. The corrected statement must
not silently retain the failed loop-only test as evidence.

## A new all-multiplier certificate for the Work2 wall

The primary receipt's exact PPL optimization maximizes the parameter over all
equality multipliers. Independently inspecting its endpoint feasible
multipliers would prove interval validity but would not alone prove the
endpoint maximal. The review now supplies a separate rational upper witness.

Write u(t) for the retained scaled 324-vector, B for the original independent
equality matrix after weighting, and u_new for the released optimizer at 1367.
Normalize v=u_new-u(1367) so its coordinate 167 is the inward unit direction.
The serialized 324-vector verifies, exactly:

    B v=0; v_i=0 at every other active coordinate;
    sign_167 v_167=-1;
    2 u(t).v=c(t-t*) with c<0.

Here t* is exactly the primary receipt's large rational endpoint, not a rounded
approximation. For any feasible KKT multipliers on the retained branch, free
gradient coordinates are zero and the inward coordinate contributes a
nonnegative directional derivative. The equality multiplier term vanishes
against v. Therefore 2u(t).v must be nonnegative. It is negative for every
t>t*. This is an exact separating linear combination of the KKT equations and
one inequality, proving maximality over *all* multiplier choices. Endpoint
feasibility proves attainment. It also explains why coordinate 167 releases.

The independent main probe reconstructs both endpoint KKT signs, all free
gradient equations, primal bounds and active equalities from the original
period matrix. It checks all 80 serialized energy-gap polynomials against the
winner's energy; their quadratic coefficients are nonpositive and both
endpoint values positive. It checks all 162 affine exclusion gaps at both
endpoints, both new-point KKT systems, and the rank-zero compatibility matrix
on 84 period variables. The derivation of the supporting competitor bounds
and the historical exhaustive integer-sector cover was inspected in the
primary code; those expensive earlier optimizations were not repeated.

The all-phase lifting section has a separate elementary proof. Center each
phase modulo Z and expand in the actual integral dual cochains. All 7056
pairings are independently checked to be the identity matrix. The largest
coordinate triangle bound is exactly 35/3. This is a feasible section bound,
not an optimal all-phase radius or a continuous global selector.

## Geometry and variance

The punctured-torus radial formula is well defined on each original cube,
fixes its boundary and stays on a puncture-avoiding ray. It therefore glues
across all periodic seams. Excision and the relative fundamental class give
the exact sequence with Z mapping diagonally to Z^81. Its quotient supplies
80 residue classes, together with the four ambient degree-three torus
classes. The lower ranks are 1,4,6. No replacement of the original marked
chain complex by a same-rank example is involved.

The explicit radial formula is continuous and piecewise rational. The word
`PL` in the serialized `smoothness_guard` should not describe this particular
formula; it is not piecewise affine. The main derivation correctly uses
piecewise rational. An additive editorial qualification suffices.

Collapsing the complement of an oriented ball in an oriented Heisenberg
nilmanifold gives a degree-one map to S^3. Composing with a linking sphere
and the actual retraction sends its fundamental class to the specified B_v.
Eighty such components and four coordinate T^3 components give the stated
rank-84 H3 map, with H0 rank 84 and H1,H2 rank 172. This is the opposite
variance from an X-to-nilmanifold proposal. Original H1 pulls back trivially
on the collapsed components; their Massey classes do not become original
degree-one products. On X, the injectivity of exterior-square H1 into H2
forces adjacent factors of a defined degree-one triple Massey product to be
dependent, and constant ambient forms supply zero primitives. This proves
that zero belongs to those Massey sets, not higher formality.

The algebraic abelian-surface identification, integral mixed-Hodge extension,
and log compactification claims imported from the geometry lane require that
lane's independent review and root adoption. This review independently checks
the topology and compatible variance, and does not duplicate authority for
those imported algebraic results.

## Actual AF conditioning, zeta and marks

The AF order criterion follows by evaluating the two expectations on matrix
units. Off-diagonal copy remainders vanish; the only remaining condition is
that the three endpoint-equality indicators for (0,3),(1,4),(2,5) coincide.
An independent implementation reconstructs the counts 720,288,432,720 for
endpoint types 1,2,3,6. The d=3 all-one case is an actual second commuting
class. The nine-component fraction 36/625 is a finite choice count. Strong
commutation uses the criterion at every stage and the inherited nesting;
the finite checker cannot supply an original physical core.

The hostile alternating expectation retains E03 with eigenvalue 1/3. Eight
iterations are independently reconstructed; the formula holds inductively
for every n. The nontracial base density stays in its own factor, giving
squared PF norm rho[b,b]/(6*9^n). Commutation with modular/gauge bands follows
from acting solely on the uniform copy factor and does not require the two
expectations to commute with one another. Two tail permutations generate
S3; a nonfaithful action of F2 is not the source's free minimal action.

For the zeta expansion, absolute summation first holds in Re(s)>2. The ratio
delta/u is below one and Pochhammer growth is polynomial on compact sets,
so the continued j-series is locally normally convergent away from its
denominator lattice. The derivative of each vanishing denominator is log 6.
The Pochhammer zero removes exactly the real j>=2 candidates. At every
nonreal candidate its two possible residue contributions cannot cancel
because 3/a^2 and 32/c^2 have different absolute magnitudes. The finite
formula at negative integers includes the derivative of the unique 0/0
term, with coefficient (-1)^m/((m+1)(m+2)); the written formula is correct.

The declared compact service domain has |s|<9, justifying the binomial
majorant. The ratio bound for its tail decreases with j; the denominator
bound and the bound u^(-Re s)<=46/5 both hold. The service correctly adds a
complex-enclosure error before optional rigorous Gamma multiplication and
checks final widths. Two fresh arguments, 7/2+2i and 15/4-3i/2, agree with
independent 100-level spectral sums with a separate majorant. This review
does not independently reimplement Arb. The API exclusion of removable real
points is an implementation restriction, not a new pole claim.

The mark hierarchy uses a fixed inherited all-prism classification. In that
class, one cube boundary contains every nonzero Fourier character. A proper
projection retaining it must be I-H_G and fixes all 81 boundary marks but
loses the unit. With the unit, only torus marks can remain; the union of four
coordinate Fourier axes retains all four. Adding coordinatewise positivity
makes the convolution an idempotent probability, hence uniform on a subgroup.
Retaining four coordinate axes then forces the trivial subgroup and identity;
one-axis averaging attains three torus marks. The maxima 81/4/3 are therefore
sharp for the specified projection class and changed guards.

Both new projectors and their actual 85 mark actions, DPP minors and the
Gram determinant are independently reconstructed. Rank 80 means the DPP
samples **80-element subsets of the 81 vertices**; the primary phrase
`81-vertex subsets with one vertex deleted` should be clarified accordingly.
The four-axis projector has negative entries and the stated -4/9 cup defect.
The conditional DPP's Schur residual deletes the whole selected orbit; on a
transverse edge its degree-zero change yields the stated boundary defect.
The lattice splitting quotient is (Z/3)^27, from one index-three splitting
per orbit. None of these DPP constructions implies a cup algebra map.

## Actual chains, signed bar recursion and the quotient metric

Two graph contractions with common image and different kernels satisfy
PQ=Q and QP=P. Selfadjointness for one positive metric contradicts these
relations unless P=Q. The two actual recorder forests thus retain a real
choice obstruction. The new relators u^m,(uv)^n give the stated exponent
matrix and Smith factors. For even m,n, the full word polygon diagonal counts
prefix pairs. Cross-block pairs yield the claimed two F2 cup formulas;
64 pairs are independently recomputed. Agreement on squares with the
integral Bockstein is a useful second test but does not by itself determine
every bilinear cup product.

For the signed bar recursion, the retained image is a sub-DGA. The tensor
homotopy satisfies the contraction equation with suspended Koszul signs.
The lower morphism equations imply that R_n is a Hom cycle; R_n vanishes on
the retained tensor image. Consequently -R_n K_n solves its Hom equation.
This proves all finite arities by obstruction induction on the conilpotent
direct sum. The independent review checks d^2, Leibniz and the contraction
at a changed rational weight vector (1/5,1/5,3/5), then executes the primary
recursion on all 225 arity-two and 3375 arity-three basis inputs and 1296
declared arity-four inputs. Its honest depth is a new-input execution after
mathematical sign review, not a second implementation. Infinite analytic
convergence and physical stationarity remain distinct.

For the quotient metric, boundary commutes with the Fourier kernel, so its
positive quotient is a chain receiver. Four factors give 4^4 origins. At
each of its 255 nonzero Fourier modes the truncated four-direction Koszul
complex has one top kernel; the zero mode gives four. Thus H3 has rank259,
so the entire quotient is larger than the original rank84 receiver. The
null character chi1 pairs to 6 with the product chi2 chi3, proving failure
of the fine Serre diagonal to descend. Independently reconstructed marked
Gram determinant 2^56*3^116 gives the signed Cayley-Menger determinant
-2^140*3^116 for the declared 84-simplex of chain vectors. It says nothing
about geometric simplex positions or a Hodge polarization.

The disjoint-J11 retraction is an actual unital ring graph with NS rank25
after changing the old NS14 requirement. For the odd family, f_C e=0 and
f_C^2=f_C give E_C^2=E_C algebraically even without assuming e and C commute.
Its scalar-component H1 ranks are 0,10,20; this is not a classification over
all endomorphisms. Nonzero odd members still fail the full cup guard against
the retained rank14 NS action. Characteristic and denominators remain
explicit.

## Remaining inspected source families and review limits

The C5 normalized bar-three boundary is independently zero. The cyclic
extension's transgression to the class of T^5 and naturality are the correct
mechanism. Saturated ZZ module construction and Smith-coordinate convention
were inspected; the 4 and 6 mod10 computations themselves are retained
primary exact computations, not independently recomputed here. Their
inclusion factor 9 is consistent, and the global two-primary source is
still missing.

The split integral chain admits a deliberately chosen simply connected CW
realization by unimodular slides and unit cancellations. It does not realize
the original coefficient-ring action. The cone-on-path RAAG computation and
the obstruction to an equivariant finite-support augmentation section are
valid. The mixed tensor Hom identities follow from the signed Leibniz rule;
the large 2430-case primary receipt was inspected rather than replayed.
The Heisenberg transition and cocycle identities hold on the listed nerve
only. The translated metric and periodic-domain obstruction retain their
coefficient and global-degree guards.

The finite 4/9 selector uses nine atoms per old graph-pair fiber and is an
actual finite initializer; its whole-machine traces and inverse receipts
were inspected, not replayed. The JSON row label `conditional_mass: 1/324`
means unconditional mass in the 324-state law; conditional mass within a
graph-pair fiber is 1/9. This is a terminology correction, since the saved
law and its 4/9 assertion are correct. The hash/Hua construction explicitly
changes the language; its rational closure guard is essential. The finite
Witt quotient uses necessary projection relations, not Witt initiality.
The lci degree-minus-one direction survives because 10=0 in characteristic
two. The central counting result is an exact primary computation with
independent small-system controls; no total count follows from its timeout.

The source insertion tower's inverse limit is the intersection of images
because its bonding map is injective. Finite support forces the constant
tail to vanish; products permit it; weighted 3-adic c0 permits 3^j x. These
are distinct domains, and none identifies the original Ainf tower. The
read-only source windows support only the explicitly scoped mechanisms.

The advisory result is to accept the scoped mathematics after adopting the
explicit groupoid correction and the small editorial qualifications. The
separate geometry review, public runtime audit, full continuity closure,
search admission and trajectory evaluation remain root responsibilities.
