# Theory381 integral/history advisory mathematics

Baseline a049d86ac, with the complete original/current input in
`full-input-v1.json.gz`. All results are receiver-local and require independent
review and root adjudication. The read-only source spans and digests are in
`source-reread-v1.json.gz`. No native composition port or automatic promotion is
claimed. The two public services are new implementations; their source
mechanisms motivate the interfaces, while the proofs below establish their
particular integral receivers independently.

## Signed original Work2 rectangle

Retain the original addressed cubical X3, its 324 three-cells, 486 two-cells,
81 puncture periods with their relation, and four compact periods fixed at
(1/9,-1/10,1/11,-1/12). Put the puncture periods (a,b,-a,-b) on labels
0,1,40,41. For 0<=a<=1/2 and -1/2<=b<=0 the exact unrestricted integer-sector
optimum is

    R(a,b)=max(a/8,-b/8,(1/9-b)/27).

Every integral correction has integral periods. The two single-star cycles
therefore give lower bounds a/8 and -b/8. Let Z be compact cycle81 plus the
sum of puncture boundary cycles2,5,...,80. Its actual addressed chain has
l1 norm27, and its period is 1/9-b: the a coefficients cancel, while the
b coefficient is -1. If 1/9-b<=1/2, its distance to any integer is 1/9-b.
If 1/9-b>1/2, then -b>7/18, and the star bound -b/8 already dominates
(1/9-b)/27. Thus the displayed maximum is a lower bound for every integral
sector, with no restriction on the other period choices.

Write c=-b. The square [0,1/2]^2 is the union of three closed polygons:
the compact-slice region c<=8/171 and 27a-8c<=8/9; the star-a region
a>=c and 27a-8c>=8/9; and the star-c region c>=a and c>=8/171.
On each polygon the formula is affine. The twelve exact vertex certificates
in `work2-signed-v1.json.gz` retain J=0, all original primitive/residual
coefficients and the 85-entry dual. They verify all original equations.
Convex interpolation preserves the fixed integral sector and gives the
formula throughout each polygon. This matches the unrestricted lower bound.
Arbitrary added integral cochains and exact real cochains preserve the radius.

The naive sign extension max(1/243,|a|/8,|b|/8) was falsified at
a=-b=8/243: the true radius is35/6561 rather than1/243. The obstruction is
the translated compact slice, not a failed numerical search. The other
negative/sign quadrants, dense84 phases, general weights and all minimizer
orbits remain separate obligations.

## Next integral multiplicative coherence on original cubes

Consume the admitted integral cubical power F and binary diagonal homotopy H,
with dH+Hd=Delta F-(F tensor F)Delta. Delta is the ordered AW diagonal and
is coassociative. With the ordinary graded tensor-map sign define

    T=(Delta tensor1)H-(1 tensorDelta)H
      +(H tensorF)Delta-(F tensorH)Delta.

In the Hom complex, the boundary of T is zero. Indeed the first two terms
have boundary -(Delta F tensorF)Delta+(F tensorDelta F)Delta, and the last
two cancel these terms; their remaining triple-F terms cancel by
coassociativity. Thus dT+Td=0. This is the actual associativity defect of
the binary comparison, retaining all ordered factors and signs.

There is an integral explicit degree-two filler Q. On each product of twelve
interval coordinates use the chain contraction k to the lower vertex.
In one coordinate k(v_t) is the sum of edges from the lower vertex to t,
and k(e_t)=0. On a tensor product use sum P_before tensor k tensor id_after,
where P projects to the lower vertex. Hence dk+kd=id-P, over Z.
Define Q on vertices and successively on higher source cubes by

    Q(c)=k(T(c)+Q(dc)).

The argument of k is a cycle: dT(c)=-T(dc), and induction gives
dQ(dc)=T(dc). Its positive degree makes P vanish. Therefore

    dQ(c)-Q(dc)=T(c).

The carrier is the product of the same subdivided source cube in three
ordered target factors. On faces, previously constructed Q has support in
that carrier, so the induction respects all shared faces. Translating the
source base by a translates each target by m*a. The construction therefore
descends with every chosen triple of sign characters on the original period3
receiver; target characters are m times the input characters. No division,
averaging or characteristic restriction is used. In characteristic2 distinct
sign systems coalesce, which is a separate coefficient guard.

`cubical_ternary_v1.py` implements source dimensions0..2 and powers1..3,
returning actual integer chains T and Q. All33 degree/axis/power patterns
pass the exact identity. At power3 on an edge T has6 terms and Q has1;
on a two-axis cube T has216 terms and Q has54. These are nonzero new
components. Dual evaluation yields the next cochain coherence in the admitted
degree range. No full A-infinity structure, higher cone operations,
Whitehead/Postnikov realization or original X3-to-exterior map follows.
Sources18/32 supply comparison/cylinder mechanisms with explicit antecedents;
their universal resolution theorems are not imported as this cube proof.

## Non-top degree integral correction

Source19 requires delta f to be an actual integral coboundary, not merely an
integral-valued cochain. The new degree-two examples satisfy this non-vacuously.
Choose two oriented edges of an actual two-cell, put signed values2/5 and1/5
on those edges, and call the resulting degree-one cochain h. Choose the
displayed integral degree-two J with nonzero delta J. Put f=J+delta h.
Then delta f=delta J is a nonzero integral coboundary on the324 three-cells.

The displayed f has coefficient distance at most2/5 to its unique nearest
integer cochain, but that cochain has a displayed nonzero discrepancy in
its next coboundary. Every coefficient lies in(1/5)Z, so any integer correction
with error strictly below3/5 must equal this unique nearest cochain.
It cannot preserve delta f. In contrast J itself preserves delta f and
has error exactly3/5. This proves the exact constrained optimum3/5 for
both changed examples, not a numerical infeasibility claim.

The source half-unit primitive construction is explicit here: h is already
centered, its modulo-Z cohomology class has zero lift, and the integral
correction f-delta h is J. The general marked boundary estimate is
||delta h||_infinity<=4*(1/2)=2, whereas these cases attain3/5. This is
genuine degree-two execution with nonzero next differential; it is distinct
from the previous top-degree1/2 rounding theorem and from Work2 minimax
correction modulo all integral/exact cochains.

There is also an exact original degree-two lifting-volume constant. Consume
the admitted integral H2 coordinate basis of X3, of rank6. Each coordinate
two-torus has l1 norm9. Center the six lifted R/Z periods in[-1/2,1/2]
and put the coefficient p_I/9 on every two-cell of axis type I. These six
supports are disjoint, the cochain is closed, and its norm is at most1/18.
It has precisely the desired six periods. Conversely a half-period on one
norm9 coordinate cycle forces norm at least1/18 for every real lift.
Thus L2^R(X3)=1/18, and the source general correction bound is
2+1/18+epsilon=37/18+epsilon. The constructed harmonic representatives
attain the lifting bound, so the epsilon can be omitted in this finite
receiver. `degree2-lifting-volume-v1.json` checks all six actual cycles
and half-period cocycles. This universal bound need not be the optimal
coefficient correction radius for an individual f; our3/5 examples show
the constrained optimum separately.

## A marked nonaugmentation integral exterior module

Let E=Lambda_Z(x1,...,xn), n=2 or3, and let ell=sum a_i x_i be primitive,
gcd(a_i)=1. For positive integer content d take the nonaugmentation module
M=E/(d ell). It has a free E-resolution

    ... --ell--> E --ell--> E --d ell--> E --> M -->0,

where the marked differential sends a*e to a*ell*e and retains exterior
signs on the left coefficients. Since ell is primitive it extends to a
unimodular basis of Z^n. In that basis E=A direct-sum A*ell as abelian
groups, so right multiplication by ell has kernel=image=E*ell, and this
submodule is saturated. Multiplication by the nonzero integer d does not
change that kernel. This proves exactness of every positive degree.

The image of d1 is d*E*ell and is saturated exactly when d=1. The quotient
has free Z-rank2^(n-1), and for d>1 has2^(n-1) copies of Z/d torsion.
The changed ell=(2,-1,3), d=3 has four Z/3 summands. Thus integral
saturation of the first syzygy cannot be substituted for saturation of
the presentation image. Rational localization forgets precisely this debt.

For any integer m, x_i maps to m*x_i and e_k maps to m^k*e_k.
On the actual underlying basis x_I*e_k the comparison is diagonal
m^(|I|+k); each differential preserves |I|+k, including d1, so the
semilinear chain equation holds over Z. Zero and negative m are admitted
with 0^0=1. `exterior_principal_v1.py` emits all matrices, Smith invariants
and comparison diagonals through the requested bounded degree, including
the next differential. Positive, changed and hostile CLI inputs are pinned.

Source8 motivates retaining left order, square-zero augmentation and exact
syzygy equations. This direct principal-module proof does not import its
field/Groebner correctness theorem over Z, nor settle arbitrary module
presentations, a cubic receiver DGA comparison or integral Lie saturation.

## Next rational Heisenberg matching layer

Use the actual admitted degree2 free Lie object and its three face maps,
with x,y of weight1; A,B,C,D of weight3; T of weight4. The weighted Lyndon
basis at weight8 has282 elements. Expanding it in the free associative
algebra and applying every actual face gives a joint-face kernel of
dimension24 over Q. Its full basis is retained, not merely a rank count.

The brackets of the six admitted weight7 cycles with x,y span12 independent
kernel vectors. Their actual lifts are the same brackets with the retained
degree3 U_i and the fully degenerate x,y. Select12 complementary kernel
vectors and freely adjoin V_0,...,V_11 in simplicial degree3, giving each
faces(cycle,0,0,0). Every face-face identity holds because all three faces
of each cycle vanish. Existing degree3 faces and degeneracies are retained;
the new degenerate extensions use the usual labelled free simplicial
construction. Both constant cylinder copies remain, with actual labels
0000,0001,0011,0111,1111. Positive weighted completion preserves continuity.

Every normalized degree2 cycle through weight8 is now a boundary. We do
not assert that twelve is the minimal number of new generators: other old
degree3 normalized boundaries might cover part of the chosen complement.
The bounded H2-vanishing claim needs only the displayed lifts. Higher
weights, higher matching maps, integral saturation, augmentation section
and original geometric/native attachments remain open.

## Actual initialized tag states exclude every affine Hénon encoder

Use the original marker encoding with m=2, deletion v=2, productions
P0=[0], P1=[1], and initial history h=1. The three actual length4 inputs
(16,1),(20,1),(24,1), all with deleted prefix0, map exactly to
(8,4),(9,4),(10,4). The stored words and exact inverses are checked.

Suppose an affine real encoder E(s,h)=A(s,h)+c with det A nonzero intertwines
these three transitions with H_k(x,y)=(y,12k*y^2-x), k nonzero. The first
coordinate's first differences give a11=4*a21. The second coordinate of
E after the tag step has zero second finite difference, whereas the second
coordinate of H_k after E has second difference24*k*(4*a21)^2.
Consequently a21=0 and then a11=0, contradicting invertibility of A.
This excludes every affine encoder already on three initialized tails;
it does not exclude nonlinear or merely set-theoretic encodings.

A separate changed two-tail example has equal next tape state and different
history registers, verifying the actual loss caused by erasing history.
On the declared fixed-prefix/fixed-length affine interpolation
T(s,h)=((s-p)/B+C,B*h+p), the inverse is explicit, the Jacobian is
diag(1/B,B), and the full Euclidean pullback metric is diag(B^-2,B^2).
Its Hessian and third derivative vanish. Changed binary and ternary rational
inputs check these registers. These charts agree with the original marked
integer fibres; gluing real floor seams, arbitrary-tail encoder/decoder,
and the original prescribed physical forcing remain unsupplied. Equal
determinant1 cannot supply any of those missing comparisons.

## Contact-compatible integral Heisenberg lifts form an index-three subgroup

Consume the admitted integral Heisenberg lift classification. A marked-contact
lift of M=[[A,B],[C,D]] exists exactly when AC and BD are even, and then the
origin-fixing contact lift is uniquely

    q_M(a,b)=AC*a^2/2+BD*b^2/2+BC*a*b.

For two admissible matrices M,N, direct pullback of theta shows the composite
preserves theta by det(M)det(N). Its horizontal action is MN and its origin
is fixed, so uniqueness proves canonical lift composition F_M F_N=F_(MN).
The polynomial identity is also checked on1125 changed integral triples.
For M in GL2(Z), reduction modulo2 has nonzero independent columns. The
column-product condition says that each column is e1 or e2; hence the allowed
reductions are the two permutation matrices inside the six-element GL2(F2).
Reduction GL2(Z)->GL2(F2) is onto (elementary matrices generate), so this
marked-contact subgroup has index3. This is a genuine retained-marking group
obstruction. It supplies neither the original Work2 presentation nor a
property-T/reductive arithmetic receiver or its boundary/building map.

## Remaining source controls and scope

The geometry lane now supplies an actual arithmetic producer independent of
the Heisenberg family: Gamma=SL3(Z), g=diag(2,1,1), and
H=Gamma intersect g Gamma g^-1={h:h12,h13 even}, of index7. Its integral
Schreier cocycles and both index-seven legs are consumed in a new exact
flag-building adapter. A rational complete flag is represented by primitive
integer vectors (u,v), with v dot u=0, for the line Qu and plane ker(v).
The map induced by g^-1 is

    B(u,v)=(primitive(u0,2u1,2u2), primitive(2v0,v1,v2)).

The dot product is multiplied by2 before primitive normalization, so incidence
is preserved. The inverse is primitive(2u0,u1,u2) and
primitive(v0,2v1,2v2). This is an automorphism of the entire rational
spherical building: it maps both types of vertices bijectively and preserves
all line-plane incidences. For h in H, phi(h)=g^-1 h g is integral with
determinant1, and

    B(h F)=phi(h) B(F)

holds on every flag by linear algebra, including the contragredient plane
action. The same homogeneous maps give an equivariant diffeomorphism of
the real complete-flag manifold. The actual correspondence is therefore

    Gamma\B <- H\B -> Gamma\B,

with the right map [F] maps to [g^-1 F] and phi on the subgroup. The two
group indices are7; no claim of a seven-sheeted covering on coarse orbit
spaces with stabilizers is made. The new CLI retains the exact flag,
subgroup element, conjugate element, inverse and two equivariance outputs.
All42 geometry-produced cocycles on48 changed marked flags give2016 exact
checks, and positive/changed/hostile public invocations are pinned.

This is a concrete rational spherical-building and real flag-boundary map
for the actual characteristic-zero lattice. The classical property-T
context is not used to prove these formulas. Source12's different extended
Bruhat-Tits apartments, framing, integral scaled rays, scalar-character
hypotheses and original Work2/group identification remain explicit residuals.
The lattice/cocycle and flag adapter constitute one cross-line mathematical
family; their dependent samples are not independent training examples.

The new four-crossedge conditional graph fibre has1134 equally likely fine
graphs and36 distinct next coarse outcomes under the same conditioning event.
It advances the full-fibre test without supplying an original all-box route.
The changed F13 Artin-Schreier classes x14,x15,x16,x17 have28560 nonzero
linear combinations whose leading degree is prime to13; their independent
classes give extension degree28561. Their derivative/Frobenius behavior does
not supply a characteristic-zero or original Milnor comparison.
The new Z/27 complex with differential9 and map9 has upper nullhomotopies
1,4,...,25, but none reduces to the valid retained residue2 modulo9.
Thus an existing homotopy again fails the retained lower choice; root owns
the general filtered and original geometric comparison. These bounded
families, source hypotheses and all precise reopening inputs are recorded
once in the full binding coverage, never counted as hundreds of independent
proofs or training examples.
