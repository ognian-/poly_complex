# Compact cells, an embedded two-torsion class, and the NS-cover Prym

Status: exact receiver-local computation and written construction, submitted
for independent reconstruction and root adjudication. These are actual cells
of the selected NS144 cover, not a guessed genus49 surface or an arbitrary
symplectic lattice. The source17703 polarization mechanism was frozen and
read before this implementation. It does not supply the receiver matrices.

Use the Theory416 certified based loops, with common basepoint a=2 and
whiskers in the upper half-plane. Around the real punctures −1,0,1 they run
counterclockwise. Removing their common whisker overlaps by a small isotopy
gives the planar three-petal rose, ordered −1,0,1. Its vertex cyclic order is
(+−1,−−1,+0,−0,+1,−1). The positively oriented outer path is the chronological
product of those three loops. The computation separately verifies that its
96-label permutation is exactly the certified outer-loop permutation, before
lifting the labels to the actual ordered-pair orbit of length144.

Lift the rose. Vertices are the144 ordered pairs. A positive edge (k,v) goes
from v to g_k(v), giving432 edges. Each edge has a positive outgoing dart
at v and a negative outgoing dart at g_k(v). Lift the planar cyclic order;
the permutation rotation-after-edge-reversal partitions its864 darts into
boundary faces. Cap all these boundary circles. This is exactly the smooth
compactification of the given unramified cover of the four-punctured sphere:
each local cycle of length e is filled by the standard branched disk z↦z^e.
There are192 faces:72 of length2,96 of length3,24 of length18. The last
length18 includes three rose edges per traversal of the infinity inertia,
whose ramification order is6. Face length is not itself inertia order there.

The central involution z comes from the actual Kummer tower. It commutes
with all three monodromies, preserves the cyclic orders, and acts freely on
vertices, edges, and faces. This directly realizes the previously proved
unramified double cover C49→M25. Its quotient cells number72,216,96.
Explicit signed D1,D2 are stored, with D1D2=0. Spanning-tree graph cycles
give integral bases before imposing the face relations. Smith reduction of
the face relations has only unit nonzero invariants, yielding torsion-free
H1 ranks98 and50. The complete cycles and boundary matrices are retained.

For clarity, the oriented intersection calculation uses the cyclic order,
not a freely selected standard symplectic form. If α_d and β_d are outgoing
coefficients of graph cycles at a vertex, twice their local contribution is

    sum_(i<j) (α_i β_j − β_i α_j).

This follows by separating the two paths slightly in the oriented vertex
disk and counting crossings of their incoming/outgoing arcs. Averaging the
two transverse push-offs gives the half formula; along each edge the two
endpoint corrections cancel. Kirchhoff's zero-divergence condition removes
dependence on the cut in the cyclic order. A face boundary bounds its disk
and has zero pairing. The implementation verifies integrality on every
spanning-tree cycle and annihilation of every face boundary, then descends
the pairing to the explicit homology basis. Both resulting skew forms are
unimodular. The orientation convention can reverse both forms globally but
does not affect the polarization elementary divisors; comparison with an
independent marking must preserve the chosen complex orientation.

The exact central action Z on H1(C) satisfies Z²=1 and ZᵀJ_C Z=J_C.
Its primitive anti-invariant kernel has rank48. Restricting J_C to that
actual integral sublattice has all48 Smith invariants equal to2; dividing
the alternating form by2 is integral and unimodular. The computed pushforward
F:H1(C,Z)→H1(M,Z) has Smith invariants1 repeated49 times and one2. Its
kernel is the same anti-invariant lattice. Thus these matrices realize the
induced Prym polarization of type(2,…,2), with24 entries; the half form is
the usual principal Prym polarization on this connected étale double cover.

There is also an explicit embedded class, rather than only its order.
Choose the least-index representative of each vertex z-orbit on M. For an
oriented quotient edge, set η(e)=0 or1 according as its lift starting at
that representative ends at the selected representative or its z-translate.
This mod2 cochain kills every capped face boundary, and evaluates nontrivially
on H1(M). Its50 coordinates are stored. It annihilates F(H1(C)) and generates
the dual of the computed index-two quotient. Therefore it is precisely the
character defining C→M, hence the kernel line of f*:J_M[2]→J_C[2]. Under
the intersection identification its embedded vector is m=J_M^(-1)η.

Apply source2609.17703v1, PrymTautological.tex lines2160–2440: the kernel of
the induced Prym polarization is (ker f*)^perp/ker f*. The code computes
ker(mᵀJ_M)/span(m), of dimension48 over F2. This independent source-derived
calculation agrees with the actual integral anti-lattice above. The curve
smoothness, connectedness, finite degree2 map, embedded η and intersection
form are all supplied here or by the pinned geometric tower. An abstract
order-two group alone would not provide its marking.

No period matrix or original18/84/134 cochain comparison is produced. The
Prym's dimension24 is still unrelated to the octic rank24 until an actual
map or correspondence supplies that comparison. Its explicit polarized
H1 lattice is a new geometric receiver for Work2/object and RDIC adapters,
not an identification of those carriers. The branch-compatible Haar
extension is computed separately on these same cells, retaining the chosen
subgroup chain and the rational/integral distinction.
