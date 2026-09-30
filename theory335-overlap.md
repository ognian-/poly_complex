# Theory335 — actual torus homomorphisms, native chains and guarded law transport

Baseline: `356588eb99e2352a48da994fb4ac23d5d40635b0` (Theory334 closure).
Inherited native input is `apoly/theory334_overlap.py`, SHA-256
`e686cd4da538105e5932cd5fc7c8c0a5e9efebac20d7ffc8f4c9c604305de1da`;
the original Work2 direction is retained in `theory331-work2.md`, SHA-256
`e4eba6620033afa811ed88bd88faec114d3e2f8cad4a7d9e68b8029f365d5501`.
The blind packet was frozen before corpus intake: `theory335-blind-sentinel.json`,
SHA-256 `aeb3d40a86513e781e0d718737e54f2472e1eaf4bb604b95320ee70060e13dd0`.
This fresh native-constructor/attacker packet is advisory; the root adjudicator
owns authoritative atlas and grammar integration. `automatic_promotions=0`.

The advance is an actual map of compact oriented real tori with a constructive
cellular chain pushforward, its integral cochain pullback, native binary cup
comparisons, corrected law-filler transport and a native composition chain
homotopy. It is not an arbitrary triangulation functor, a cover transfer,
cohomological Gysin cochain map, all-arity coherent transfer, algebraic-cycle
adapter or kernel-checked topology theorem. Those inherited debts stay open.

## 1. The actual map and the entered carriers

For N≥3 retain Theory334's diagonal square lattice triangulation K_N of
T²=R²/Z², with physical grid coordinates (i/N,j/N), integer covering-grid lifts,
globally ordered quotient vertex labels, signed face incidences and the actual
fundamental chain z=Σ_t s_t[t]. Source and target are the same supplied carrier,
not complexes replaced by their homology ranks. Let A be an integral 2×2 matrix.
The continuous smooth map is

    f_A([x])=[A*x].                                               (1)

This is well defined because A Z²⊆Z². On the fundamental loops h,v, its lifted
endpoint displacements are the columns of A. Consequently its homological
degree-one map in that *actual* cycle basis is A, and its cohomological period
map is Aᵀ. These conclusions are also independently checked on the emitted
native edge chains, below; they are not the constructor's substitute for them.

If d=det A≠0, A is locally invertible. Every target point has a finite inverse
fiber indexed by Z²/AZ². A lattice fundamental parallelogram has area |d|,
so comparing the disjoint lattice-coset fundamental tiles proves that this
index is |d|. The map is a |d|-sheeted covering, each sheet having orientation
sign sign(d); hence its signed degree is d. If d=0, A has rank0 or1, and its
image has smaller real dimension. It is still a genuine map of tori but is
not a finite covering. A negative determinant reverses the fixed dx∧dy
orientation; neither degree nor covering cardinality is replaced by the other.
These statements concern f_A. Its homotopic cellular representative below
need not have the same pointwise derivative rank or image subset.

## 2. A genuine cellular representative, with geometric homotopy

For a globally ordered source edge e=[u,v], take its retained lift p,q with
q-p equal to the entered edge displacement. Set y0=Ap,y1=Aq in covering-grid
coordinates. P_e is the unit lattice path that moves in x first, then y from
y0 to y1; if they coincide, it is the constant path. Parametrize it at constant
speed in the edge parameter. Changing the common source lift by N*k changes
the path by N*A*k. Therefore it descends to a continuous edge map g_A, and
reverse traversals use the reverse of this same path, not a newly chosen path.

For a source triangle [v0,v1,v2] use its three retained ordered lifts. On its
boundary use P01,P12 and reverse P02. Extend the boundary map radially from
the triangle barycenter, sending that barycenter to A times its covering-grid
barycenter. This gives a continuous PL disk map, including collapsed edges.
Explicitly, for barycentric λ=(λ0,λ1,λ2), let μ=min λ_i and r=1-3μ. If r=0,
g_A is A times the barycenter. Otherwise (λ_i-μ)/r are the barycentric weights
of a point on the boundary. Evaluate the retained constant-speed boundary path
there and take (1-r) times the image barycenter plus r times that value.

This construction agrees on common edges, including periodic seams, and is
equivariant under covering-grid deck translations. It defines a global
cellular map: source vertices go to target vertices and source edges to the
target 1-skeleton. The emitted receipts retain every edge path, mapped affine
triangle vertices, exact rational fan center, native triangle occurrences,
and the disk rule. `cellular_triangle_value` implements the displayed formula
over exact fractions for independent geometric probes.

There is an explicit homotopy to (1): in each covering triangle set

    H(x,t)=(1-t)*A*x+t*g_A(x).                                   (2)

Boundary values agree and (2) is equivariant, so it descends globally to the
torus. On an edge it is precisely linear interpolation between its straight
affine image and the entered constant-speed Manhattan path. Thus g_A is not
merely declared to have the same H¹ matrix: (2) relates it to the actual map.

## 3. Native integer chain maps from lifted winding fillings

F0 sends each entered vertex to Ap modulo N. F1(e) is the signed projection
of the retained unit-edge path P_e, using the target's actual ordered edge
basis. Its endpoint boundary is F0∂e. To construct F2(t), first remain in R²:
the lifted loop L=P01+P12-P02 is closed. For the unit square with lower-left
corner (i,j), define its integer winding multiplicity w(i,j) by counting
upward vertical crossings minus downward crossings of the rightward ray from
(i+1/2,j+1/2). Only finitely many squares in the loop's bounding rectangle
can be nonzero. Fill each square w times by its two positively oriented
native lattice triangles and project them, with their actual sorting signs.
This is the emitted F2 column, with all lifted occurrences retained.

Here is an exact proof of the filling identity, including self-overlapping
loops. The difference of the winding values on the left and right of an
oriented vertical edge equals its signed traversal multiplicity. The analogous
jump across a horizontal edge follows by endpoint cancellation of the closed
loop: winding can change only across the loop, and a counterclockwise square
has value1 inside and0 outside. Equivalently, sum the vertical crossings strip
by strip; cancellation at each lattice vertex forces the horizontal jumps.
Thus the boundary of the signed square sum is exactly L. Internal diagonals
cancel when a square is split into its two native triangles. The implementation
checks this identity on every lifted edge *before quotienting* and checks the
signed polygon area by a separate shoelace sum. Projection then gives

    ∂F1=F0∂,  ∂F2=F1∂.                                         (3)

There is also a geometric identification of these integers. The relative degree
of the PL disk g_A(t) at a generic point of a target triangle is the winding
number of its boundary around that point. A proof uses the barycenter fan:
sum the signed indicator functions of its affine triangle images; interior
fan edges cancel, the boundary jump is L, and the sum is0 outside a compact
set. Hence it is the winding function. Since L lies in the unit-square edges,
that function is constant on both target triangle interiors of each square.
Therefore F2 is the genuine cellular chain map induced by g_A, not an arbitrary
solution of an incidence equation. The tests independently count the oriented
fan triangles containing rational interior probes; this does not reuse the
vertical-crossing implementation.

The chain F2(z) is a target 2-cycle by (3). The oriented target dual graph is
connected, so a 2-cycle has one common oriented coefficient and is a multiple
of z. Its total signed area is d: replacing each straight mapped source edge
by P_e changes the area of an incident triangle by an edge-strip area, and
those strips cancel on the fundamental chain. The remaining affine areas
are multiplied by det A and the original total area is1. It follows that

    F2(z)=d*z.                                                   (4)

This supplies an additional direct degree proof. Every column of (3), the
fundamental image (4), and the actual pushed period cycles are checked exactly.
Chain pushforward is F, not a transfer summing inverse sheets; no native
cohomological Gysin map is claimed.

## 4. Integral pullback and binary cup comparison

Define P=F* by transpose on the actual native cells. Equation (3) proves
δP=Pδ in all degrees, even on nonclosed inputs. By Theory334's constructive
period-potential and dual-tree proofs, H⁰,H¹,H² are Z,Z²,Z with no torsion;
the concrete generators are α,β and γ=α cup β with γ(z)=1. Equation (4) and
the pushed period cycles prove the full graded cohomology pullback

    H⁰:1,  H¹:Aᵀ,  H²:d.                                      (5)

For two native integral 1-cocycles a,b let

    D_A(a,b)=P(a cup b)-Pa cup Pb.                              (6)

Ordered front/back AW is not strictly natural under the nonsimplicial F.
Nevertheless (6) evaluates to0 on z: its first term evaluates to d times
the target determinant of periods, while the second has periods Aᵀa,Aᵀb
and the same determinant. The inherited integral dual-tree flow consequently
produces an actual degree-one integer cochain Q_A(a,b) satisfying

    δQ_A(a,b)=D_A(a,b).                                        (7)

The output retains both products, their full difference, and every Q. This is
a constructive binary comparison on closed degree-one inputs, not a general
cochain A-infinity map or a strictly multiplicative chain pullback. Equations
(5) and the determinant identity prove a unital graded *cohomology* ring map:
degree0 uses constants, degree1×degree1 uses the determinant, and the remaining
positive-degree products vanish for dimensional reasons.

## 5. Corrected law transport and nonkillable filler ambiguity

Let δH=a cup b-kγ on the target. Let T_A be the dual-tree primitive of
Pγ-dγ. Equations (3),(7) give the native corrected transported filler

    H_A=P(H)-Q_A(a,b)+k*T_A,
    δH_A=Pa cup Pb-d*k*γ.                                     (8)

Both the target tree route and the target DGA-formula route are transported
with the *same* corrections. Their difference is P of their original closed
difference. For any closed native degree-one difference C, Theory334 proves
constructively and integrally that

    C=pα+qβ+δf,  f(basepoint)=0; C is a coboundary iff (p,q)=0.   (9)

Thus the output retains actual difference arrays, their period vectors, and
the potential of the zero-period remainder. For the default target laws the
target route residual is (8,-6). With A=((2,1),(0,1)), the transported residual
is Aᵀ(8,-6)=(16,2). No native0-cochain can kill it: every δf evaluates to0 on
the horizontal and vertical cycles. Equality of differentials does not change
that obstruction. Comparisons of each transported filler with the independently
selected source tree filler are also emitted with their own complete residuals.

The signed commutativity primitive h_ab(e)=-a(e)b(e) satisfies
δh_ab=a cup b+b cup a. Therefore P(h_ab)-Q_A(a,b)-Q_A(b,a) is a source
commutativity filler. Compare it to the native formula -Pa(e)Pb(e) using (9).
Likewise the square primitive h_aa=-a(e)(a(e)-1)/2 transports as
P(h_aa)-Q_A(a,a), and is compared to -Pa(e)(Pa(e)-1)/2. Both are integral
for all positive and negative coefficients. In the default fixture these
formula-comparison period vectors are (4,1), (-6,1), (-2,1), respectively.
They are residual gauge differences, not automatically promoted coherences.

The target cup scalar is7; the source scalar is14. The actual source/target
orientation, the two sheet count and the signed degree2 explain this doubling.
For the coordinate-swap control the signed degree is-1 and the cup scalar-7.
For singular controls the degree and source cup scalar are0, but native
degree-one pullback can remain nonzero. None becomes a finite cover by having
a chain map or an integer cup calculation.

## 6. Native composition homotopy and a second exact residual

For integral A,B let C=BA. The continuous maps satisfy f_B f_A=f_C, but the
chosen native representatives need not compose strictly. F_B F_A and F_C agree
on vertices. On a lifted source edge compose the retained A unit path with
the retained B path on each directed target edge occurrence; negative ordered
occurrences use the reverse B path. The difference from the direct C path is
a closed loop in R². Its signed square filling defines a native map
J:C1(source)→C2(target). The lifted boundary identity proves

    F_B F_A-F_C=∂J+J∂, with J0=J2=0.                           (10)

To justify the degree-two equality rather than infer it from finite matrices,
its difference has zero lifted boundary by (3) and the degree-one part of (10).
It is a compactly supported 2-cycle in the triangulated plane. Across each
edge a cycle has equal oriented triangle coefficients; the plane's dual graph
is connected, so all those coefficients are equal, and finite support makes
the common value0. Hence the equality holds before projection. Every J edge
loop and filling is emitted, and both identities in (10) are executed checks.

For closed target a,b, (10) implies P_A P_B a=P_C a and likewise b. In degree2
it gives P_A P_B c-P_C c=δ(J*c). Therefore the two degree-one fillers

    Q_A(P_B a,P_B b)+P_A Q_B(a,b),
    Q_C(a,b)+J*(a cup b)                                      (11)

have identical differentials. Their difference is a native closed1-cochain;
apply (9), retain its periods, and kill it by a0-cochain only if they vanish.
For the default N=4, A=((2,1),(0,1)), B=((1,0),(1,1)), the chain composition
is not strict, (10) holds, and the iterated-minus-direct-corrected filler
residual is (3,9). This is another explicit obstruction to the *selected*
zero-cochain comparison, not proof that every alternative comparison gauge or
higher coherent construction is impossible. Reopen with changed gauges or an
actual higher construction; do not freeze this bounded choice as ontology.

## 7. Interfaces, validation and unchanged debts

`fixture(mode,m=4,n=4,matrix=None,second_matrix=None)`, `analyze(packet)`,
`receive_packet=analyze`, and `certificate()` have the established literal
receiver shape. Modes are `torus-map`, `covering-map`, `singular-map`,
`filler-transport`, `map-composition`. The common square grid must have
m=n∈{3,4,5}; both input matrix entries lie in [-2,2]; target entered closed
edge cochains have integer values in [-64,64]. Boolean/float lookalikes,
unknown fields, changed geometry/lifts/incidences/order/orientation/coefficient,
nonclosed cochains and fake covering/singular profile claims are rejected.
The derived BA entries can reach8 and output cochains can exceed64: those
derived outputs are not incorrectly reparsed under the smaller input bound.
Inputs are copied, and output mutation cannot alias the caller's packet.

The written theorem above holds for every integer A,B and N≥3, with arbitrary
integral1-cocycles. Finite execution intentionally has the narrower public
bounds. Tests independently cover all81 matrices with entries in {-1,0,1},
actual PL local relative degrees for orientation/cover/singular controls,
deck equivariance and boundary maps, nonclosed pullback identities, exact
cup/filler differentials and periods, native composition, input hostiles and
output-bound discipline. Supplemental certificate controls cover six matrix
types across N=3,4,5. This is written geometric/integral proof with finite
companions, not a Lean proof or source-category theorem.

Keep rank coordinates separate: actual linear rank0/1/2; ambient real dimension2;
native chain ranks N²,3N²,2N²; integral cohomology ranks1,2,1; binary law arity2;
comparison primitive degree1; comparison potential degree0; two chosen proof
routes. None is the atlas relative-address rank. The standing benchmark gates,
arbitrary Čech-form transfer, arbitrary triangulation functoriality, all-arity
coherence, algebraic/Hodge cycle realization, noncompact/support variants and
other-category specialization remain unchanged.

Conditioned exact-source intake is separately pinned in
`theory335-corpus-overlap.md/json`. Binda–Saito's supported algebraic relative
classes and admissible proper pushforward sharpen the support/variance guard,
but do not provide (3), (7), (8) or (10) on this integral real torus. The strongest
successor frontier is a genuinely compatible higher comparison gauge or native
subdivision/transfer receiver with the residual class explicitly controlled.
