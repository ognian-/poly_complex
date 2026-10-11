# Independent skeptical reconstruction of the integral candidates

This advisory review reads the fixed integral-history advisory
`97d7696064ee157dc7abf2d83c21d4a992e5f3b70572273feb3aaeaa0d632f78`
and seal `c685e790c1938c112fbee65c63f5456180f487533a51139498768cc64356d382`.
All 44 files in that seal match. The two additional root proof files and their
cellular receipts are separately pinned in this review. No atlas admission,
grammar edit, native port, or formal-verification claim is made here.

## Native signed maps and the higher module

Use integer microgrid coordinates upstairs, so the deck translation t_i adds
3e_i. A positive oriented edge [a,a+e_i] maps under Ae_i=m_i e_sigma(i)
to the oriented interval from Aa+b to Aa+b+m_i e_sigma(i). If m_i<0 its
chain is minus the sum of increasing edges with origins y+m_i through y-1.
Thus its boundary is the image endpoint minus the image startpoint for either
sign of m_i. Tensor these four one-dimensional chain maps. Exchanging axes to
increasing target order introduces the sign of sigma restricted to the active
axes. The tensor differential then gives dF=Fd in every degree of the full
comparison grid. In particular it gives a cellular map on the actual native
three-skeleton. A source cell lying on a grid face has at least one fixed grid
coordinate; the monomial image keeps its corresponding target coordinate fixed
on the grid. This is the actual cellularity argument, not merely a chain model.

Reducing an infinite-grid origin w modulo 3 expresses its coefficient as
t^floor(w/3), including negative floors. Translating the source by 3u moves
the image by 3Au. This independently recovers the exact semilinearity
phi_A(t_i)=t_sigma(i)^m_i. It also proves that replacing b by b+3u changes
the lift by t^u. Composition on oriented one-dimensional intervals subdivides
the same total interval; tensoring yields F_(B,c) F_(A,b)=F_(BA,Bb+c).
No interchange of cochain and chain variance is used.

The full lifted four-dimensional grid is a CW decomposition of contractible
R^4. Its chain complex is exact, and it has no five-cells, so its d4 is
injective. Removing the four-cells preserves pi1 and pi2 of this universal
cover. Consequently the lifted three-skeleton is 2-connected, and Hurewicz
identifies pi3 with ker d3=im d4, hence with R^81 via this injective d4. This
reconstructs precisely the necessary inherited input. It does not attach native
four-cells or assert an H-space structure.

Let D=product |m_i|. As a module over R_A=phi_A(R), the target R is free of
rank D, with exponent residues modulo |m_i| on the paired target axes.
The 81 source microcubes subdivide one fundamental parallelepiped for 3Z^4.
Their images subdivide one translated fundamental parallelepiped for 3AZ^4,
with a common orientation sign. After reducing target origins modulo the
rectangular periods 3|m_i|, every one of its 81D positions appears exactly
once among those 81 image columns. Each column has D positions and unit
coefficients over R_A. Selecting one position per column and dividing by its
unit gives a left inverse. Subtracting the selected coordinate from the other
D-1 positions gives a free complement. This proves split injectivity and free
cokernel rank 81(D-1) over the declared ring, including all negative signs and
grid translations. It is not an ordinary same-rank R-linear assertion.

For the extension calculation, resolve Z by the four-variable Koszul complex
over the abstract source ring R. In the target restricted module the four
Koszul operators are t_sigma(i)^m_i-1. Therefore Ext_R^4(Z,phi_A^*M) is the
quotient M/sum_i(t_sigma(i)^m_i-1)M, a free abelian group of rank 81D.
The source extension cocycle is the fundamental cube sum. Its image under F
is the oriented parallelepiped just described. Each quotient position receives
sgn(det A), exactly once. The resulting signed all-ones vector is primitive
and nonzero. Translation permutes these positions; it does not change
primitivity. The augmentation of F0 is the identity on Z, so the native chain
map compares the pushed source and restricted target four-extensions. This
justifies the Yoneda naturality assertion, not only the vector computation.

For b=0, the one-dimensional Koszul coefficient is the Laurent integer
N_m=(t^m-1)/(t-1). When m<0 this is -sum_(r=m)^(-1)t^r, so
(t-1)N_m=t^m-1 with no rational denominator left in the coefficient ring.
Tensoring with the permutation sign proves the displayed Koszul square.
With translation, its based augmentation path must remain marked; the
untranslated square cannot simply be reused with b erased.

## Translation lifts and anisotropic cochains

The lift of a coordinate grid translation adds one microstep, so its third
power adds three microsteps and acts as t_i on M. Every geometric alternative
lift is t^uT_i. Translations commute with deck translations, giving
(t^uT_i)^3=t^(3u+e_i). The exponent cannot vanish, and a nonidentity Laurent
monomial does not act identically on nonzero free M. This obstructs a strict
order-three action by these geometric lifts with fixed deck marking. The
downstairs translations remain a strict (Z/3)^4 action. An unrelated abstract
finite action on M is outside this obstruction.

For the 27 declared I012 unit atoms, diagonal pullback gives a tensor product
of three signed visit-count functions. If 3 divides m_i, its factor is the
constant m_i/3. Otherwise its three label functions are distinct: they are
signed cyclic translates of a proper nonempty interval indicator plus a
constant. Each factor sums over its three source residues to m_i, which is
nonzero. Taking partial sums of a proposed equality of tensor products
therefore recovers each individual factor multiplied by a fixed nonzero
integer. No extra tensor collisions occur. Hence exactly 3^r outputs have
3^(3-r) original labels each. Source translation permutes these outputs by
the actual equivariance f T_u=T_(Au) f. The pushforward of the uniform atom
law is uniform on this orbit and has entropy r log 3.

The compact period is m0 m1 m2 and all puncture charges remain zero because
the pulled cochain extends to a cocycle on the full torus. For (9,1,1,1),
the nine natural outputs exceed the minimum three-point orbit; for
(27,1,1,1), they exceed the minimum one-point orbit. These are statements
about this fixed atom family and integral Shannon laws. They supply neither
all minimizer representatives nor an original Work2/Fold operation.

## Arbitrary prescribed fundamental-group matrix

For a map T^4 to X, the four pulled H1 generators have cup product zero since
H4(X)=0. Their product in H4(T^4;Z) is det(A) times the generator. Thus det A
must vanish, for arbitrary continuous maps and arbitrary integer matrices.

Conversely choose a nonzero integer covector k annihilating A on the left.
Set alpha=(sum k_i+1)/6 and take a rational c with k dot c=alpha. For a grid
cube center p_v=(2v+1)/6 the character k dot(Ax+c-p_v) equals
(1-2k dot v)/6 modulo Z. Its numerator is odd, so it cannot be zero modulo
Z. This avoids every puncture for every x; the conclusion is not inferred
from the finite rational samples. On each punctured cube the radial map
p+(y-p)/(6||y-p||_infinity) lands on its boundary and fixes that boundary.
Its radial interpolation remains away from the center and inside the cube.
Boundary agreement supplies a continuous global strong deformation retraction.
Composing with Ax+c gives a continuous T^4 to actual X map. Its composite
with inclusion is homotopic to Ax+c, and inclusion induces an isomorphism on
pi1 since only four-cells are added. It therefore induces exactly A.

The construction is unbased until a path is chosen. Since pi1 is abelian,
the resulting marked pi1 matrix is independent of conjugation; the based
higher action can still depend on the path. The alternate integer factorization
A=BC through T^r for r<=3, followed by cellular approximation of B, independently
proves existence. Neither route supplies a complete addressed chain matrix for
singular A, a smooth seam law, or a classification of homotopy classes.

This theorem answers exactly the remaining nonscalar prescribed-pi1 existence
operand in facet t375-unpunctured-positive-scalar-pi1-map-obstruction-remaining-operand
(inspected bindings 173,394,441). Local closure is justified with that existence
scope and the new higher-action/choice residual. The older t374 facet includes
other carriers and full Postnikov comparisons and remains pending. All broader
original parents remain pending.

## General N subgroup descent and sharp entropy

For H of order m, the translated grid quotient is the torus R^4/L_H with its
quotient cells. Translations act freely on cells and preserve their orientations,
so invariant integral cochains identify with integral quotient cellular cochains.
Zero charge on every four-cell says that the degree-three cochain is a cocycle
on the full torus. Pullback on cohomology is the inclusion Lambda^3 L_H^* into
Lambda^3(Z^4)^*. No averaging or coefficient inversion is used.

Take Omega in the declared positive orientation. The positively oriented
integral top generator for L_H is m Omega, since covol(L_H)=1/m. In any
positive basis of L_H, contracting m Omega with its basis vectors produces
the integral degree-three basis with the alternating omission signs. Thus the
image of quotient cohomology is exactly {i_(m l) Omega:l in L_H}. This proves
the iff criterion k in mL_H. Cellular representatives of quotient cohomology
give sufficiency on the actual cells, even though a GL4(Z) lattice basis
calculation need not be a physical grid automorphism.

Any stabilizer order m divides N^4 and every Nk_i, so it divides
M=N gcd(N^3,k1,k2,k3,k4). Conversely, k/M lies in N^-1 Z^4. Its class h0
has order dividing M. The finite abelian quotient G/<h0> has a subgroup of
order M/|<h0>|, because that number divides its order and finite abelian
groups have subgroups of every divisor order. Its preimage has order M and
contains h0. For this subgroup the descent criterion holds. Any cochain it
supplies has stabilizer containing it; the already proved divisibility bound
forces its full stabilizer to have order M. This also covers k=0 and N=1.

Every invariant law on the countable cochain set is a mixture of uniform laws
on finite G-orbits. Its Shannon entropy is H(w)+sum w_O log|O|, with extended
nonnegative values permitted. Minimum orbit size N^4/M yields the proposed
log(N^3/gcd(N^3,k)) bound. An attaining orbit exists by the preceding argument.
Equality requires exactly one orbit of that minimum size, since H(w)=0 only
for a point mass on the orbit space. This classifies equality laws and not all
their cellular representatives. The same contraction argument proves the stated
dimension-d codimension-one extension. All atomwise integrality, fixed compact
class, zero puncture charge, and full G-invariance guards are essential.

## Degree-two comparison

An invariant degree-two cocycle descends to an integral class in Lambda^2 L_H^*.
Reduction of L_H^* modulo 3 is ann(H). Hence its alternating form modulo 3
belongs to Lambda^2 ann(H), so contraction with any h in H vanishes. For
alpha=e1 wedge e2 the radical has order 9; for
omega=e1 wedge e2+e3 wedge e4 it is zero. Stabilizers therefore have orders
at most 9 and 1 respectively. The native cochain which is 1 on I12 cells
with v1=v2=0 is constant in transverse coordinates, so every native
degree-three coboundary vanishes. It has the required alpha profile and
stabilizer exactly the transverse subgroup. Adding the corresponding I34
cochain gives omega and trivial stabilizer, since distinct cell directions
prevent cross-cancellation. The entropy decomposition therefore gives sharp
log 9 and log 81 minima for these two primitive profiles.

Radical containment is necessary only. A fresh hostile is class 3e1 wedge e2
and H generated by e1,e2 modulo 3. Its reduction is zero, but its value on
(e1/3,e2/3) is 1/3, so it does not belong to Lambda^2 L_H^*. This independently
validates the proof's explicit refusal to assert sufficiency from reduction.

## Exact evidence and coverage boundary

The independent infinite-grid implementation passes 3,645 signed boundary
squares, 1,296 composition squares, 48 deck-substitution checks, 5,184
translation cubes, 135 anisotropic atoms, both complete 486-coefficient
degree-two witnesses with all 324 coboundaries each, and 324 rational radial
samples with three homotopy times each. Both sign-omission hostile formulas
fail as expected. Separate exact lattice-basis evaluation checks 1,463 profiles
across 56 subgroup families with N in {1,2,3,4,6,8,9}, and four sharp composite
examples. These computations support, rather than prove, the general arguments.

The root receipt's 4,464 cases consist of all 67 subgroups for N=2 and all
212 subgroups for N=3, each at 16 specified profiles. Its solver builds native
integer equations and verifies unimodular Smith transforms. This review does
not rerun that author solver. It independently checks the receipt's subgroup
arithmetic and all four stored cellular witnesses at every original coefficient,
top-cell charge, compact period, and translation. The new composite lattice
checks use exterior evaluation on a rational lattice basis instead of that solver.

The continuity audit verifies 30 parent cards, 250 facet IDs, 734 binding rows,
1,880 context payload digests, 22 literal source-action cards, and 16 retained
completed local inputs. The 788 frozen source requests are 734 bindings,
30 parents, 22 actions, and two frontier questions. The 250 facet rows contain
20 shared family arguments; they are not 250 independent mathematical proofs.
The sampled literal receivers preserve their exact missing operands and remain
pending. This review accepts structural coverage and bounded no-change passes,
not blanket resolution of every source premise or commitment.

All 44 literal primary spans match their mirrored source files and quoted
span digests. The 22 action guard cards and 20 facet-family guards have been
reviewed. Full universal source theorems, every one of 19,117 physical source
occurrences, and every selected-source proof have not been independently
certified. Source analogies do not supply original object/Fold, force, Work2,
field, filtered/prismatic, or higher-attachment comparison maps. The first
digest audit used UTF-8 literal canonical JSON where this author's local payload
digest convention uses ASCII escaping; matching that recorded writer convention
resolved the audit mismatch without changing any evidence or input bytes.

No blocking mathematical issue was found for the seven scoped results reviewed.
All automatic promotions remain zero. Root alone may adjudicate authority.
