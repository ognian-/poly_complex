# Theory344 — integral square fillings and the ordinary-dimension Hom hierarchy

Baseline `0f1ce7377c7e119d811b1a3617b83ff320656bc0`; foundation and frozen
questions `14f680b01682bc7cae1e88d740a04c0c9626b7be`. This lane only read and
planned before the explicit committed-foundation release. Its constructions,
proofs and runs are new advisory evidence; root owns all authority admission.
`automatic_promotions=0`. The historical237 graph and343 evidence are inputs
to the new proof, not retrospectively rewritten objects.

## 1. Actual square attachments, actual native triangles

Write G for the historical graph with lexicographic vertices
`v in (Z/3)^4` and positively directed edges `e(v,i):v -> v+ei`, for
`0<=i<4`. There are81 vertices and324 distinct oriented edges. Let X be its
CW square completion with486 addressed2-cells `s(v;i,j)`, one for every
vertex and increasing axis pair. The orientation is `ei wedge ej`, and

    ∂s(v;i,j)=e(v,i)+e(v+ei,j)-e(v+ej,i)-e(v,j).             (1)

Every attaching map is the actual four-edge coordinate loop, not merely a
declared vector in an ambient chain group. We adjoin NO3-cells to X.

In the native343 Freudenthal4-torus with periods(3,3,3,3), write `a(v)` for
its native integer vertex ID. Map the directed edge to
`[a(v),a(v+ei)]`, where an entered bracket means the sorted simplex times
its permutation sign. Map the square to

    i2 s(v;i,j)=[a(v),a(v+ei),a(v+ei+ej)]
                       -[a(v),a(v+ej),a(v+ei+ej)].          (2)

Both triangles are actual faces in the native triangulation. The common
diagonal cancels, and deletion of the other vertices proves
`∂i2=i1∂` with every seam sign retained. The two triangles of each square
are distinct from those of all other squares. Thus X's subdivision has
81 vertices,810 edges(324 coordinate+486 diagonal), and972 triangles, all
embedded in the native4-torus. This is a subcomplex, NOT the full native
2-skeleton: the other native diagonals and triangles are not silently added.
The square CW model and its subdivision are recorded separately.

Translation by each of the81 elements of `(Z/3)^4` sends the addressed square
to the translated square. Translating each OLD sorted simplex multiplies it
by the new permutation sign. Entered brackets consequently intertwine the
deck actions in every degree. This proves equivariance; the finite checker
checks all39366 square/action diagrams, every486 two-triangle boundary, and
all native memberships. Erasing the graph's seam signs corrupts108 edges;
replacing both triangle coefficients by+1 fails on every486 square.

Subdivision preserves integral chains up to a directly visible elimination.
For each square, its added diagonal and one triangle form a coefficient-one
acyclic pair after subtracting the two-edge coordinate path from the diagonal.
The other triangle, with the stated signed change of basis, has boundary(1).
These486 disjoint eliminations reduce the triangulated complex to the cubical
one integrally. In particular they add486 to the rank of boundary2, not to
the homology rank. This is a primitive basis elimination, not an appeal to
matching rational Betti numbers.

## 2. Primitive graph cycles and their integral native fillers

At each vertex choose the rooted path p(v) entering coordinates in order
3,2,1,0, using only coordinates0->1->2 and never a seam. Their union is an
80-edge spanning tree. For any edge define

    z_e=p(v)+e(v,i)-p(v+ei).                                (3)

The244 z_e for edges outside the tree are an integral cycle basis: their
non-tree coefficients form the standard coordinate basis. For any cycle z,
subtracting its non-tree coefficients times these z_e leaves a cycle on a
tree, and a tree has no nonzero cycle. This also proves their integrality and
uniqueness, without a rational Gaussian-elimination inference.

Let ℓ_i be the three-edge coordinate circle through the origin, and let w_i
count signed crossings of the seam in direction i. On a closed graph chain,
the total number of signed direction-i edges is exactly `3 w_i`: summing the
ordinary integer coordinate changes around a closed chain cancels at every
vertex, leaving only the multiples of3 on seam edges. The loops ℓ_i have
windings the four unit vectors. Tree paths have winding0, so

    w(z_e)=1_(v_i=2) times the i-th unit vector.              (4)

Four of the non-tree cycles are exactly ℓ_i. Their edge addresses in the
historical lexicographic basis are `(216,73,26,11)` in axis order0,1,2,3.
Replace each of the other240 basis cycles by

    k_e=z_e-1_(v_i=2) ℓ_i.                                  (5)

This is an integral unimodular basis change. The k_e form a basis of ker(w),
and the four ℓ_i give a split integral complement.

Here is a constructive filling certificate for EVERY k_e. In one subdivided
circle set `h(v)=e(0)+...+e(v-1)`, `P0(v)=*`, and
`P1(e(t))=1_(t=2) u`; let I(*) be vertex0 and I(u) be the full circle ℓ.
Then direct deletion gives

    ∂h+h∂=Id-IP.                                             (6)

Indeed it is e(t) on t=0,1, and e(2)-ℓ on the seam edge. On the product of
four circle complexes define

    K=Σ_(a=0)^3 (IP)^tensor a tensor h tensor Id^tensor(3-a),  (7)

with Koszul sign `(-1)^(sum of degrees preceding h)` on each entered tensor.
Expanding the differential cancels mixed terms; the four remaining terms
telescope to

    ∂K+K∂=Id-(IP)^tensor4.                                  (8)

On vertices K is exactly p(v). On a graph edge K(e) is an integral sum of
the ACTUAL coordinate squares(1). Therefore(8) reads

    ∂K(e)=z_e-1_(v_i=2) ℓ_i=k_e.                            (9)

The executable `cycle_filler(e)` decodes(7) at the supplied edge address and
checks(9), then(2) provides a signed native triangle filler. Thus all240
primitive zero-winding classes are killed by newly adjoined native squares.
Conversely every square boundary has winding0, so no combination of these
squares can kill a nonzero linear combination of ℓ_i. We have proved

    H1(G;Z)=Z^244,
    im(∂2_X)=ker(w)≅Z^240,      H1(X;Z)=Z^4.                 (10)

There is NO integer torsion. Independently constructed324x486 boundary and
244x486 cycle-coordinate matrices have240 nonzero Smith entries, all1.
The Smith computation checks the exact finite realization; the primitive
basis and certificates(5)–(9) give an independent proof path.

## 3. The retained H2 is not that of the full torus

Since X has486 squares, boundary2 rank240 and no3-cells,

    H2(X;Z)=ker(∂2_X)≅Z^246.                                (11)

It is free because a subgroup of a finite free abelian group is free. This
cannot be replaced by a torus Betti profile. In the subdivision boundary2 has
rank726 and972 columns, giving the same246-dimensional free H2. Its Euler
check is `81-324+486=243=1-4+246`.

We retain explicit generators and native higher fillers rather than only
this count. There are324 addressed coordinate3-cubes in the AMBIENT product
torus. Their alternating six-square boundaries are2-cycles in X. A cube on
increasing axes i,j,k has boundary

    s(v+ei;j,k)-s(v;j,k)-s(v+ej;i,k)+s(v;i,k)
                                  +s(v+ek;i,j)-s(v;i,j).    (12)

None of these cubes is adjoined to X. Nevertheless each has an actual ambient
native filler, the six tetrahedra obtained by its six axis permutations, with
coefficient `sgn(axis word)*sgn(entered native vertices)`. All324 six-term
native fillers and their signed boundaries are checked.

There are also six coordinate-plane torus cycles t_ij, each a sum of the nine
increasing-orientation squares in the indicated plane through the origin.
Apply(8) to any cubical2-cycle c. Minimal projection is the integer six-vector
which counts squares simultaneously crossing the two selected seams, and
minimal inclusion sends that vector to its sum of t_ij. We obtain

    c-I P(c)=∂K(c),                                          (13)

where K(c) is an actual3-cube chain. Consequently the324 cube boundaries
together with the six t_ij generate all integral H2(X). P(Iu)=u, so the
quotient by the cube-boundary subgroup is split Z^6. In particular that
subgroup is primitive of rank240. Independent Smith tests check rank240
for the cube-boundary matrix and rank246 with all nonzero Smith entries1
after the six plane cycles are added. The324 generators are intentionally
redundant; we do not erase the different cube occurrences.

These statements explain exactly what adjoining native3-cubes WOULD kill.
They do not pretend that those3-cubes have already entered X. The full
native4-torus supplies a geometric receiver for these fillers, not an
identification of G, X or any building with the torus.

## 4. Bouquet obstruction and the honest integral deck quotient

The old graph fold f:G->B to the four-loop bouquet sends every vertex to one
point and every direction-i edge once around loop i. On an integral closed
cycle, its i-th edge sum is3w_i, hence

    f_* H1(G;Z)=3Z^4,   ker(f_*)=Z^240,
    coker(f_*)=(Z/3)^4.                                    (14)

This records actual integral image data, not only erased vertex labels.

The bare bouquet has a decisive native-realization obstruction AFTER square
attachment. The square's boundary becomes the reduced free-group word
`i j i^-1 j^-1`; for i!=j it is nonempty and not nullhomotopic in B. Thus
f DOES NOT extend to a continuous map X->B. Its degree2 zero extension is a
valid map of the abelian cellular chain complexes because(1)'s edge sums
cancel, but it is ONLY a chain map. All six reduced commutators are checked
as hostile controls. Abelian cancellation cannot authorize a bouquet disk.

The honest deck quotient Y=X/(Z/3)^4 retains one vertex, four loops and six
commutator2-cells. The coordinate translations act freely and the actual
quotient is a connected81-sheet CW cover. The periods1 quotient is NOT
decoded as a native Freudenthal simplex mesh: its loop vertices repeat, so
we retain its CW cells explicitly. Its cellular boundary1 and boundary2 are
zero; `H1(Y;Z)=Z^4` and `H2(Y;Z)=Z^6`.

The actual quotient q:X->Y maps each ℓ_i to three traversals of loop i.
Its H1 matrix is3I, so its kernel is0, image3Z^4 and cokernel(Z/3)^4. The
graph kernel in(14) was precisely removed by the square fillings; the
nonprimitive integral image was NOT removed. On H2, every cube boundary
projects to0 and every t_ij to9 times its quotient square, giving image9Z^6,
kernel rank240 and cokernel(Z/9)^6. These are cokernels of maps, not torsion
in X's own homology.

Over Q, the completed H1 map has rank4 and is invertible. Over F3 it is the
ZERO map: its integral matrix3I reduces to0. The graph map also has F3 rank0,
not its rational rank4. Source H0 is free, so no hidden universal-coefficient
Tor term changes this conclusion. Neither the rational comparison nor the
chain-only bouquet fold is a homology equivalence over Z.

## 5. All-finite ordinary-dimensional native carriers

Fix any ordinary dimension D>=1, any finite nonempty ordered stage list,
base periods at least3, and positive integral sheet factors. Stage r is the
actual torus R^D/L_r with its own periodic Freudenthal triangulation. Every
top simplex is a coordinate increment word; every face is a chain of ordered
nonempty disjoint axis blocks in a unit cube. Periods>=3 prevent both
vertex collapse and ambiguity between opposite unit displacements.

No higher-dimensional fake cells are needed. A sorted vertex tuple is native
exactly when its unique normalized(-1,0,+1) integer lift is a Boolean chain
in one unit cube. The coordinatewise least lifted vertex, modulo the periods,
and its successive nonempty axis blocks are unique. A k-cell's blocks are
encoded by labels0,...,k on the D axes, with each label1,...,k occurring and
label0 reserved for unused axes. The count per cube is

    b(D,k)=Σ_(j=0)^k (-1)^j binom(k,j)(k+1-j)^D,
    cell_count(k)=volume*b(D,k).                             (15)

This is inclusion-exclusion on the required labels. The indexed executable
uses lexicographic label words, then native origin IDs; its decoder rebuilds
every vertex, normalized integer lift, deletion incidence and top orientation
coefficient. This is a LOSSLESS alternative basis order to343's global sorted
tuple order, not a claim that the two numeric indices agree. The actual4D
restriction is independently compared to EVERY native343 simplex, lift and
orientation. The5D pilot never builds a global mesh.

For i<=j the interval cover has independent signed projection P_ij and
integral transfer T_ij from all full compatible lifts. The usual deletion
argument, applied to the unique face inside each selected full simplex, gives

    ∂P=P∂, ∂T=T∂, P_ij=P_ik P_kj, T_ij=T_kj T_ik.            (16)

Lift signs are permutation signs; different full lifts of one simplex have
disjoint vertex sets. Actual signed cells, rather than raw differently
anchored sheet digits, decide composition. Coefficients stay in Z.

On tensor chains use `d(x⊗y)=∂x⊗y+(-1)^|x| x⊗∂y`; on a map F of
Hom degree r use `∂Hom F=dF-(-1)^r F∂`. On one simplex product choose

    h=c_left⊗Id+η_left ε_left⊗c_right,
    dh+hd=Id-(ηε)⊗(ηε).                                    (17)

The right-cone summand occurs only in left degree0, so its Koszul sign is+1.
Expanding the augmented cone identity proves(17), with all mixed terms
canceling. Repeated-vertex cones are zero. It contracts positive-degree
LOCAL carrier cycles, not global torus chains.

The AW diagonal retains its entered front/back ordering and the signs of the
input and both output factors. The dimension-independent source order-change
homotopy, with the anchor of EACH face recomputed in that face, is

    W(σ)=h(Δ_native σ-Δ_target-order σ-W(∂σ)).               (18)

The inner chain is a positive-degree cycle by induction and the AW chain-map
law. Transfer every signed full lift and project the first factor to obtain
H1=L with

    ∂Hom H1=D_ij=(P_ij⊗Id)Δ_j T_ij-(Id⊗T_ij)Δ_i.           (19)

Nothing here assumes that a later cochain input is closed.

## 6. The complete signed arbitrary-stage hierarchy

For correctly typed maps put `A_a F=(P_a⊗Id)F T_a` and
`B_b F=(Id⊗T_b)F`. Equation(16) says these actions commute with ∂Hom,
with one another, and with their respective interval compositions. For an
n-block family define the STANDARD bar differential on n+1 blocks:

    (δF)(a1,...,a(n+1))=A_a1 F(a2,...,a(n+1))
       +Σ_(k=1)^n (-1)^k F(a1,...,ak*a(k+1),...,a(n+1))
       +(-1)^(n+1) B_a(n+1) F(a1,...,an).                  (20)

All internal faces and both outer actions are retained. Direct expansion
proves δ²=0: every pair of internal mergers occurs twice with opposite signs;
the two mixed outer terms cancel by A B=B A; double-left and double-right
terms cancel by interval composition. There are no untyped associahedral
substitutions in this argument. Also `∂Hom δ=δ ∂Hom`.

The telescoping diagonal difference(19) satisfies δD=0: the intermediate
`(Id⊗T_b)(P_a⊗Id)Δ_middle T_a` appears once with each sign, and the two
remaining expressions are exactly D_ab. Define Hom-degree-n maps Hn by

    C2=-δH1;             Cn=δH(n-1) for n>=3,
    Hn(τ)=h(Cn(τ)+(-1)^n Hn(∂τ)) in each full sheet.        (21)

The special MINUS at n=2 preserves the historical secondary residual
`L_ab-A_a L_b-B_b L_a`; it is not extrapolated with the wrong sign. We
have `∂Hom C2=-δD=0`. For n>=3, δ² and the prior equation give
`∂Hom Cn=0`, including n=3 where the previous sign was negative.

Here is the full input-differential proof, not only a leading coefficient.
Assume(21)'s desired equation on all proper input faces and let
`u=Cn(τ)+(-1)^n Hn(∂τ)`. Since Cn has degree n-1,
`d Cn(τ)=(-1)^(n-1) Cn(∂τ)`. The face equation gives
`d Hn(∂τ)=Cn(∂τ)` because ∂²τ=0. Their two coefficients cancel, so du=0.
Unique face lifting ensures this holds SEPARATELY in every full sheet; it
does not cancel across or mix sheets. Apply(17) to obtain dHn(τ)=u, hence

    dH2-H2∂=-δH1,
    dHn-(-1)^n Hn∂=δH(n-1) for every n>=3.                (22)

H1 has left degree>=1. For(18), the two left-degree0 terms have equal
right-simplex coefficients and opposite signs, so their augmented right-cone
parts cancel; input-face terms already have positive left degree. Inductively
Cn has left degree>=n-1 and earlier input-face Hn terms left degree>=n.
The right-cone part of(21) is therefore inactive, and its left cone increases
the left degree. Thus Hn has left degree>=n. This proves Hn=0 on input
degree d<n, with no missing input terms. More explicitly Cn vanishes when
d<n-1 by degree; at d=n-1 it is a local top cycle in
`C(Δ^d)⊗C(Δ^d)`, whose top boundary is injective, so it vanishes there too.
The executable's zero shortcut is justified by this argument, and independent
oracles instead compute the unsimplified residual to check those zero cases.

For a fixed ordinary D, all Hn with n>D vanish, and δH_D=0 on every input.
The last assertion again follows from the local top-cycle injection, NOT
from global acyclicity. Identity stages and repeated intermediate occurrences
are allowed and retained. Arbitrarily many stage occurrences are meaningful;
ordinary dimension bounds the nonzero Hom degrees, not the number of stages.

## 7. Transported minima and gauge dependence

For a base input τ of degree d and an actual signed full lift σ, let
m0,...,mn be the least native vertices at the n+1 selected endpoints,
transported to the common base simplex. Let ε be the full lift sign. The
full-right-degree-d component is

    H1^(1,d)= ε[m0,m1]⊗σ,
    Hn^(n,d)=-ε[m0,...,mn]⊗σ for n>=2.                     (23)

For H1, the input-face terms of(18) have right degree<=d-1. Coning the
difference of the two least-vertex terms gives its displayed edge. For the
next step, every actual action transports orientation signs to the SAME ε,
and(20) is precisely the signed boundary of the next entered bracket. The
negative secondary sign changes+ε to-ε; subsequent signs preserve-ε.
The right-cone is inactive, and coning that bracket boundary at m0 gives the
next bracket. Input-face terms in(21) again have lower right degree. This
proves(23) inductively, including repeated minima, whose bracket is zero.

When n=d, only bidegree(d,d) is possible, so(23) is the WHOLE attachment.
When d>n, it is only the full-right component: all other bidegrees and the
Hn(∂τ) term must be reconstructed by(21). The5D H4 witness explicitly has
both(4,5) and(5,4); deleting input-face contributions fails.

These are chosen canonical carrier fillers, not a gauge-independence claim.
For n>=2 and a correctly supported degree(n+1) map U, changing Hn by
`∂Hom U` and H(n+1) by `δU` preserves(22), while the next residual is
unchanged by δ²U=0. At the H1/H2 boundary the compensating change is
`H2 -> H2-δU` because of the negative secondary convention. The tests retain
an all-identity tower with a nonzero degree5 gauge U: H4 changes by ∂Hom U,
and the five-block H5 changes by-U through the actual right outer face.
Canonical identity fillers are zero; legitimate gauged fillers need not be.
No proof occurrence is erased by equality of an observed value.

The tensor of the two nonzero native fundamental D-cycles is a nonzero global
degree2D cycle. It has no degree2D+1 native chain to fill it. This explains
why the LOCAL carrier contraction/top injection must never be promoted to
global Hom acyclicity.

## 8. New5D witness, nonclosed jets and exact executable bounds

Five ordered stage doublings w,v,z,y,x, written axis4,3,2,1,0, give periods

    (3,3,3,3,3) <- ... <- (6,6,6,6,6).

The addressed base5-simplex is
`τ=(0,162,216,234,240,242)`, index29040 in the NEW block-word basis. The
actual full source lift is `σ=(3110,3111,3117,3153,3369,4665)`, address
(1,1,1,1,1), with ε=-1. The stage minima are
`[0,162,378,774,1554,3110]`, their base images are exactly τ, and

    H5(τ)=+τ⊗σ,
    dH5+H5∂=δH4.                                            (24)

H5 vanishes on4-inputs, so this particular H5∂ is zero, but its PLUS sign is
still essential in the full ordinary-dimension law. There are twelve actual
signed boundary terms: the six right terms have the opposite deletion signs
because the left degree is5. Every one is retained in the evidence.

For cochains a of degree p and b of degree q, let K=(a⊗b)Hn. Evaluation of
the COMPLETE Hom differential gives

    (a⊗b)∂Hom Hn=K(δa,b)+(-1)^p K(a,δb)-(-1)^n δK(a,b).    (25)

No closed-input hypothesis occurs. On(24), p=4,q=5 gives values
`(boundary,K_da_b,K_a_db,dK)=(1,1,0,0)`; p=5,q=4 gives
`(-1,0,1,0)`, requiring the opposite Koszul sign. The degree-differential
jets are nonvacuous and not replaced by a closed-input sentinel.

The lower-level indexed class is callable for ordinary dimensions1..6, one to
eight ordered stage occurrences, positive integral factors, at most256 full
sheets per requested interval, and an explicitly supplied recursive
kernel-address budget at most100000. The PUBLIC literal receiver is narrower:
it freezes either the historical3^4 square client or the default5D indexed
recipe, including budget100000. A changed dimension, stage, occurrence or
budget recipe is rejected there; it is not a variable-rank public service.
The all-finite written proof has none of these execution bounds.
Execution checks the63 nonempty faces of ONE5-simplex and315 complete
prefix Hom equations; recursively forced kernel addresses are separately
listed. It neither builds the global5D mesh nor claims global Hom exhaustion.
The final carrier's exact cell-count vector in the indexed recipe is
`(7776,241056,1399680,3032640,2799360,933120)`.

Indexed coefficient recipes retain periods, grading, full coefficient count,
the exact new basis order and every entered coefficient. Sparse/affine rules
are exact rules, not approximation. Contiguous chunks encode arbitrary full
vectors WHEN they fit the UNCHANGED1MB/5000-list/depth/node ingress envelope.
All43740 arbitrary coefficients of a base5D degree2 vector are reconstructed
losslessly from bounded chunks; its flat list is rejected. A flat933120-entry
top cochain is rejected, and an oversized arbitrary full vector is not silently
changed into a sparse or affine input. Missing, duplicated, reordered,
misgraded, misoriented and nonintegral recipes fail before admission.

Authority: full guarded native derivations, exact bounded computations,
independent integer Smith and recursive reconstructions. Not Lean/kernel
certification, arbitrary-cover coherence, a constructed A-infinity algebra,
an algebraic-cycle/Hodge producer, a building map, or a standing hard-gate
solution. The bar-coherent signed comparison family does not supply the
additional operations or equations needed for an A-infinity identification.
