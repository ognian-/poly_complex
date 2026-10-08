# Theory359 Work2 exact attacker packet

This is advisory receiver-local mathematics. The root performs promotion and
integration; `automatic_promotions = 0`. The prospective questions, inherited
full facets, baseline and physical input pins were frozen in
`question-freeze.json` before construction. No external corpus was consumed.
The original retained 324-cell top module, its 486 second cells, and its 85
periods remain the correction receiver. The ambient degree-four cells are
used to name existing three-cycles and to discuss a **separate** completion.

## 1. A genuinely multi-edge sharp cone

Fix an ambient address v and write B=B_v for its actual oriented boundary,
regarded as an integral cycle in the retained receiver. It has eight distinct
coefficients b_a in {+1,-1}, satisfies boundary(B)=0, and has l1 norm 8. Fix
epsilon in {+1,-1}. Let A be any subset of its faces with 2<=|A|<=8, and let
positive rational amplitudes t_a have S=sum t_a<=1/2. The admitted literal
inputs are

    f = epsilon sum_(a in A) b_a t_a e_a + delta h0 + J0,
    h0 in C^2(Q), J0 in C^3(Z).

The supplied h0 and J0 are operands checked against the entire addressed f;
membership is not inferred from a period label. Dense operands are allowed.

This is a rank-|A| period family, not a disguised one-edge example. Each
selected face a has a different opposite neighboring ambient address w_a.
The retained cycle B_(w_a) meets this star's support only in that face, with
opposite incidence sign. Thus its input period modulo integers is
-epsilon*t_a. Since there are at least two positive amplitudes, every t_a
is strictly below1/2 and the centered neighbor period recovers it uniquely.
These |A| independent receiver-local period tests also reject a cast of the
multi-edge inputs into a single-edge phase family.

For each a the pinned exact one-edge certificate, transported by the actual
signed coordinate permutation and deck translation, gives cochains g_a,h_a
with

    g_a-e_a = delta h_a,       ||g_a||infinity=1/8.

Its pairing with B is b_a because B is closed. Now

    1=|<g_a,B>| <= sum_(c in supp B)|g_a(c)| <= 8*(1/8)=1.

Every inequality is equality. Since every term in the oriented sum is at
most 1/8, equality with sign b_a forces, for each c in supp B,

    g_a(c)=b_a*b_c/8.

This is a proof of common-cycle saturation, not an inference from an LP.
The implementation additionally checks these exact addressed equalities.
Define

    g = epsilon sum b_a t_a g_a,
    h = epsilon sum b_a t_a h_a-h0,
    J = -J0.

Then g=f+delta h+J on all 324 actual cells. Triangle inequality gives
||g||infinity<=S/8, and on every face c of B one has
g(c)=epsilon*b_c*S/8. Thus its norm is exactly S/8. The correction preserves
all 85 retained periods modulo integers, with a literal 486-cell primitive.

For any other rational or real feasible correction g'=f+delta h'+J', closure
and integrality of epsilon B give

    <g',epsilon B>=S+k, k in Z.

For 0<=S<=1/2, every integer translate satisfies |S+k|>=S. Hence

    S <= |<g',epsilon B>| <= 8*||g'||infinity.

Together with the constructed upper bound this proves the global optimum
S/8 over **every** integer branch and every coboundary primitive. It does not
require enumerating integer branches. The same proof works over real
coefficients if the supplied h0 is real and a corresponding real ingress
is defined; the present executable ingress is rational only.

An alternate upper proof uses convexity: the positive combination of the
normalized b_a*g_a lies in the infinity ball of radius S/8. An alternate
lower proof is duality with the explicitly supplied closed integral cycle
epsilon B. Neither alternate depends on a numerical solver.

The changed dense three-phase input uses addresses 0,3,111 at root 0 with
amplitudes 1/10,1/7,1/12. S=137/420 and the exact optimum is 137/3360. Its
entire f,g,h,J is stored, not just their ranks or norms. Tests cover actual
two-phase inputs at all 81 stars in both orientations, selected full
eight-phase centered walls, and a changed multi-edge deck translate.

### Necessary guards, actually falsified when omitted

The opposite-cycle-sign input f=(e_0-e_111)/10 at root 0 lies outside the
aligned cone. The exact superposition correction has norm 17/720, strictly
below the false unsigned-sum optimum 1/40. Its B period is zero. The packet
does not claim its actual optimum; the feasible witness already falsifies
that proposed extension.

For the input f=(1/2)B, all eight individual phases are centered but S=4.
The inherited general constructor, applied to this **changed hostile input**,
gives an exact feasible correction of norm 55/162<1/2=S/8. This falsifies an
extension that centers individual phases but drops the total-phase guard.
The old general producer is needed here to expose the changed guard failure;
old one-edge inputs were not replayed as a trust ritual.

Both hostile examples retain all 85 periods and literal f,g,h,J. They supply
no claim of sharpness outside the admitted cone. Non-star faces, missing
orientation, altered literal f, half-integral J0, and automatic promotion
are rejected. No C4 is inserted into the retained receiver.

## 2. A new chosen kernel module and higher comparison

Retain the pinned 41-vertex/54-edge graph G and its actual spanning tree.
Collapsing the tree is a legal graph homotopy equivalence. The 14 ordered
chord loops at vertex 29 are reconstructed as literal signed native edge
words; their free basis gives pi1(G)=F14. The inherited chosen quotient map
q sends the first four marked generators a_i to the positive meridians of
Z4 and kills the other ten. Its chord/tree choices are operands, not a
canonical construction.

Let R=Z[T0^+/-1,...,T3^+/-1] and N=ker(q). The cover of G corresponding to N
has, after lifted tree collapse, one vertex orbit and 14 edge orbits. Its
cellular differential is

    d1:R^14 -> R,   d1(a_i)=T_i-1 (i<4), d1(a_i)=0 (i>=4).

This follows directly from the two endpoints of each lifted directed edge.
The conjugation action of Z4 on N/[N,N] is well-defined: changing a lift by
an element of N induces an inner automorphism, which disappears after
abelianization. Therefore H1 of this graph cover gives

    N_ab = R^10 directsum ker(d1:R^4 -> R).

Use the integral Koszul differential on increasing exterior words,

    d(e_(i1)...e_(id)) = sum_k (-1)^(k-1)(T_(ik)-1)
                                  e_(i1)...omit e_(ik)...e_(id).

The sequence T_i-1 is regular in the Laurent polynomial ring: successively
setting earlier T_j=1 leaves an integral Laurent polynomial domain and
T_i-1 is a nonzero non-zero-divisor there. One can also reconstruct its
exactness by tensoring the augmented cellular chains of four contractible
universal-cover lines, or by the explicit polynomial contraction in part 3
followed by localization at the T_i. All three routes keep coefficients
integral; no field syzygy theorem is required here.

Consequently ker d1=im d2 and ker d2=im d3, with ker d3=im d4. The top map
d4 is injective: its nonzero coordinates T_i-1 multiply in a domain. Thus

    N_ab = R^10 directsum im(d2:R^6->R^4),
    0 -> R --d4--> R^4 --(0,d3)--> R^16 -> N_ab -> 0.

This is new information about the chosen original kernel, beyond its
previous normal generating set and countably infinite free group rank.
Its fraction-field rank is 16-4+1=13. Its underlying abelian group still
has countably infinite rank, consistent with the original kernel being a
countably-rank free group. The R module is not identified with that group.

Each of the six commutator words [a_i,a_j] is retained in order. Walking its
actual lifted path produces

    (1-T_j)e_i+(T_i-1)e_j = d2(e_i wedge e_j).

The code checks this equality from the signed ordered word and retains its
original based native 54-edge word. A zero ordinary one-chain alone is not
accepted as an attaching disk.

Adjoining the ten killing disks and six actual commutator disks gives the
**separate** chosen quotient source X2. After tree collapse each killed
generator/defining disk can be eliminated as a legal 1/2 cell cancellation.
The remaining source is the standard six-commutator presentation two-complex
of Z4, namely the minimal CW two-skeleton of the four-torus.

The universal cover of X2 is simply connected. Its pi2 equals H2 by the
degree-two Hurewicz theorem, and H2=ker d2=im d3. The four increasing triples
therefore generate pi2 over R with its one degree-four relation:

    pi2(X2) = coker(d4:R -> R^4), via d3.

The four generators are **actual attaching maps**: the boundaries of the
four ordered unit triple cubes. Their six faces traverse precisely the
chosen commutator disks, with conjugating meridian paths on opposite faces.
Here is a direct version before tree collapse. Map each cube vertex to
original vertex29, each oriented edge in direction i to the literal based
native loop a_i listed in the packet, and each (i,j) face to the
characteristic square of its adjoined commutator cell. Give every such
square the four ordered boundary arcs a_i,a_j,a_i^-1,a_j^-1. Shared face edges
then have identical parameterized paths, so these six face maps glue to a
continuous S2->X2 map. This supplies the attaching map even in the original
41-vertex graph with its sixteen new relation cells; it does not infer it
from a zero chain boundary.

Under the chosen map to the native phase torus, each based a_i traverses its
meridian with pauses along its tree paths. Let alpha_i:[0,1]->[0,1] be that
continuous piecewise-linear phase lift, nondecreasing with endpoints0,1.
The commutator disk can be parameterized by (alpha_i(s),alpha_j(t)), and the
triple cell by (alpha_i(s),alpha_j(t),alpha_k(u)) in those phase coordinates.
These maps have exactly the selected boundary paths and faces and extend
the original graph map. Collapsing the tree recovers the usual unit-cube
formula. Subdivision into 3^3 native cubes is its addressed cellular image;
pauses change parameterization, not its oriented cell degrees. Thus the
literal continuous map and the exact cellular operator are compatible.
The opposite-face deck factors
T_i are essential and are retained in the universal-cover differential.

Adjoining these four actual three-cells gives a separate X3 homotopy
equivalent to the minimal torus three-skeleton. It has pi2=0. Its universal
cover is two-connected, so pi3=H3=ker d3=im d4, which is R. The four-cell
used to name the top boundary is absent from X3; that boundary remains a
nontrivial sphere.

For the native 3^4-subdivided torus three-skeleton Y3, the completed cover is
contractible and its degree-four module is R^81. Because the completed cover
has no top homology, d4^native is injective. Adding those four-cells changes
neither pi1 nor pi2. Hence Y3 has pi2=0 and

    pi3(Y3) = ker d3^native = im d4^native = R^81.

The chosen X3->Y3 map sends a minimal d-dimensional cell to the sum of its
3^d native subcells. Exact telescoping gives a chain map over R. At degree
four its comparison image is the sum of all 81 native four-cubes in the
fundamental block. Thus its actual pi3 map is

    R -> R^81,     1 -> (1,1,...,1).

It is injective; choosing one native cube coordinate splits it, and its
cokernel is R^80. This splitting is not asserted canonical. Only degrees
through three are cells/maps in the retained receiver; the degree-four
formula is an explicitly separate completion used to prove the sphere map.

The induced sphere is nonzero over the universal-cover ring but has zero
ordinary three-chain: augmenting T_i=1 kills every minimal d4 coefficient,
and the native sum of all 81 B_v is zero. This is an exact hostile example
against deciding higher homotopy from ordinary cellular chains. It supplies
no sphere nullhomotopy in Y3. On ordinary H3, by contrast, the four source
torus cycles map to the four native coordinate cycles in Z^84, with chosen
split cokernel Z^80. Neither fact identifies the original F14 graph with
the quotient, or the minimal X3 with Y3.

## 3. A literal finite integral filtered producer

This is a specific integral kernel/extension comparison, not a general
integral exterior-Schreyer transfer theorem. Work first over
P=Z[T0,T1,T2,T3] with the same differential T_i-1. For each N define the
finite free abelian subcomplex

    E_d(N)=span_Z{ T^alpha e_I : |alpha|+|I|<=N, |I|=d }.

Multiplication by T_i-1 raises coefficient degree by at most one and lowers
exterior degree by one, so this is an actual finite filtered complex.
The leading associated-graded differential multiplies by T_i. The constant
-1 term in the actual differential survives; casting the original kernel
as an unshifted homogeneous one is invalid.

Set y_i=T_i-1. Both the binomial maps T=y+1 and y=T-1 are integral inverses
preserving the degree filtration. In the y basis the differential removes
e_j with its Koszul sign and multiplies by y_j. There is an explicit
integral contraction. For y^alpha e_I, let j be the least active coordinate,
meaning alpha_j+1_(j in I)>0. If there is no active coordinate, or j is in I,
set h=0. Otherwise alpha_j>0 and put

    h(y^alpha e_I)=(-1)^#{i in I:i<j} y^(alpha-e_j) e_(I union {j}).

For fixed j the remove/insert operations at j give the identity; all
remove/insert operations at other indices cancel in signed pairs. Thus
d h+h d=id on positive total degree and zero on the constant. This direct
calculation proves

    d h+h d = id - constant_projection.

No integer scalar is divided, and h preserves total degree. Conjugating by
the two binomial basis changes gives the exact filtered T-basis contraction
with constant projection given by augmentation at T_i=1. Therefore the
augmented finite E(N) is exact above degree zero and has H0=Z. At N=4 the
dimensions are (70,140,90,20,1), with Euler characteristic 1.

The code checks every one of these 321 y-basis identities, every one of the
321 T-basis identities, and the two inverse integer basis maps. Every one
of the 251 positive-degree finite basis elements satisfies the literal
native universal-cover subdivision equation. T_i acts there as the actual
deck translation by three native edges. The original native target accepts
the maps in degrees <=3; the one degree-four basis element belongs only to
the explicit completed comparison. Omitting degree four retains the top
kernel and must not be called an acyclic degree-three source.

This supplies a named finite integral filtration/kernel example, an actual
deck/subdivision comparison, and a coefficient-safe local extension. It
does not solve general polynomial extension, arbitrary integral Schreyer
descent, or the full rank24 retained norm/difference splitting problem.
Localizing P at the T_i is exact; equivalently the affine contraction proves
the particular Laurent Koszul resolution used in part 2. The contraction
itself need not map arbitrary Laurent exponents into the same finite E(N).

## 4. Authority, residuals, reopening and a stable Lean kernel

The star theorem is a receiver-local mathematical proof with exact native
construction checks; its reusable inequality may be selectively formalized.
The executable checks are computational receipts, not Lean proofs of native
incidence or topology. The chosen group and higher results use explicit
maps plus standard cellular universal-cover, covering-group and Hurewicz
arguments; the packet does not promote these through source proximity.
The polynomial contraction is an integral algebraic proof accompanied by
finite exact checks; these checks do not certify arbitrary N by themselves.

The complete inherited parent questions remain pending outside these bounded
families: arbitrary rank84 modular optima; signed phases outside one aligned
star; inter-star phase combinations; all-degree polynomial extension;
canonical/comparison-compatible chord and circuit relifts; full source
BBG/OMG powered-presentation inverses; source-native higher attaching data
outside this chosen quotient; integral norm/difference index3^10 and full
retained choice-fibre transport; and general exterior-Schreyer descent.
No old obligation is closed by this local example.

Watched producers that reopen these residuals include a second integral
cycle exposing a larger saturation cone, a compatible noncanonical flow
choice improving mixed-sign branches, full-period branch data, original
source powered-relator attaching maps, a chosen integral all-degree
comparison, and a saturated lattice section preserving the retained rank24
choice fibre. Exact-source intake remains useful for the original source
group presentation and general integral exterior descent; no source is
needed to infer an unprovided geometric map.

A stable Lean extension of the inherited centered-integer-distance kernel
would prove this finite abstract lemma: if an integral cycle has l1 norm m,
and every candidate unit flow has norm <=1/m and oriented pairing 1, then
each flow saturates that cycle; positive superpositions of total S<=1/2
attain the sharp modular radius S/m. Keep the native certificate, the
transported incidence and topological higher comparisons outside that
kernel's claimed authority unless separately formalized. Another reusable
kernel is the explicit integer Koszul monomial contraction and its filtered
affine conjugation; its quantified combinatorics is stronger than finite
receipt replay.
