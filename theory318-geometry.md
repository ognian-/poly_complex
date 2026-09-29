# Theory318 — supported relative/Čech comparison on a nonproduct surface

Advisory written construction and exact integral chains. Baseline
`bd5b584933c11071ea4db19db7654c45ce461434`; automatic_promotions=0.

## 1. Outcome and actual geometric receiver

There is now a concrete supported comparison on a nonproduct admissible
four-chain with **nonzero ordinary boundary**, rather than only the old
27 product fundamental generators. Its Thom caps are the actual divisor
chains, its two nontrivial face orders commute, and its local primitive
retains a Čech overlap period one. On a puncture the cocycle becomes
absolutely exact, but every primitive has boundary flux one; the relative
class remains nonexact. This is exactly the datum lost by an unsupported
exact-simplex identification.

Use the intrinsic three-graph carrier Y=(P¹)^3 from Theory317 and the same
holomorphic map to (P¹)^6, for any three supplied endpoint pairs a_i≠b_i:

    j(z0,z1,z2)=((b_i z_i-a_i)/(z_i-1),z_i)_(i=0,1,2).

Its deleted divisor is D=union {z_i=1}; coordinate faces are z_i=0,∞.
Inside Y take the algebraic nonproduct surface

    S={(z,h(z),w)}, h(z)=(z-i)/(1-i z), w in P¹.           (1)

The degree-one Möbius matrix [[1,-i],[-i,1]] has determinant2. It is
the spatial rotation (x,y,z)→(x,−z,y) in the inherited stereographic
coordinate. The checker proves this exact polynomial identity and its
six vertex values; holomorphic orientation is retained. Its graph is not
an exterior coordinate product, even though S is abstractly P¹×P¹.
In particular z0 and z1 vary together, not as independent coordinate
spheres. No generic nonproduct moving lemma is claimed.

The four first-two-coordinate face points have source coordinates

    z0=0: 0; z0=∞: ∞; z1=0: i; z1=∞: −i.                (2)

They are distinct and disjoint from z=1. The deleted first-two-coordinate
loci agree because h fixes1. Thus opposite choices and every simultaneous
z0/z1 face intersection are empty on S; a face from the third coordinate
can intersect either of them transversely in one point.

## 2. Literal triangulation, puncture and ordinary boundaries

Use the outward-oriented octahedral sphere of Theory313, with vertices
0,1,2,3 representing 1,i,−1,−i and poles4,5 representing0,∞. Its rotation
permutation for h is (0,4,2,5,3,1). Take its barycentric subdivision K'.
Each of the eight original triangles yields six flags. Order a flag as

    (edge midpoint, face barycenter, original vertex).

This is an even cyclic reordering of the usual vertex-edge-face flag.
Signs are obtained from the original outward orientation and the flag
permutation, not guessed from pole labels. K' has48 fundamental triangles.
The rotation extends by sending each barycentric face to its rotated face;
it preserves the three ranks and this flag ordering. Because the spatial
rotation commutes with radial normalization, these are the actual graph
maps on every triangle, not only matching values at vertices.

Let V0 be the closed star of deleted vertex0 and set

    P=[K']−[V0],   boundary(P)=−boundary(V0).              (3)

V0 has8 triangles; P has40 triangles and an8-edge boundary. P contains
none of the deleted point but contains all four points in (2). Its
oriented graph under (id,h), denoted G(P), is genuinely nonproduct.
Take the signed shuffle prism product

    Xi=shuffle(G(P),[K']) on S.                          (4)

This has40*48*6=11520 four-simplices and
8*48*3=1152 ordinary boundary three-simplices. Its boundary is
shuffle(boundary G(P),[K']), is nonzero, and has boundary zero.
The unpunctured companion has48²*6=13824 four-simplices.
The implementation retains actual integral chains and content digests.

The third-coordinate deleted locus remains as a relative subcomplex.
No claim that Xi avoids all of D is made. Coordinate face loci are full
subcomplexes: an original pole can only occur terminally in a factor
flag and remains fixed thereafter in a shuffle. The chosen relative
comparison preserves D. Six direct cap checks on G(P)×{third vertex0}
verify that the third cap vanishes and the first two keep the deleted
coordinate fixed.

## 3. Admissibility and the supported integral Thom comparison

On a factor K', choose the Thom cochain at pole p=4 or5 supported on
the single flag

    t_p=((1,p),(1,2,p),(p)), T_p(t_p)=epsilon_p,
    epsilon_4=1, epsilon_5=−1.                           (5)

Extend by alternation and zero to other triangles. It vanishes on the
costar of p, is a relative cocycle on (K',costar(p)), and evaluates to1
on the oriented sphere. Thus it is the normal complex-oriented integral
Thom class. Its support and terminal-pole ordering are literal. Pull it
back through the coordinate projections of (1); for z1 this includes
the actual rotation, not a relabelled independent factor.

Use the front cap. Completing the first factor before the second in a
shuffle gives, with the degree-two sign +1,

    T_(0,p) cap Xi = {(p,h(p))}×[P¹],
    T_(1,p) cap Xi = {(h^(-1)(p),p)}×[P¹],
    T_(2,p) cap Xi = G(P)×{p}.                           (6)

The first four images have48 triangles; the last two have40 triangles
and an8-edge ordinary boundary. All six equalities are checked as exact
chains, as is boundary(T cap Xi)=T cap boundary(Xi). Every z0/z1 double
cap is zero for geometric reasons. Each z0/z2 or z1/z2 double cap is
the same actual point in both orders, with multiplicity1: eight nonempty
cases and twelve pair/pole order comparisons in total. Triple caps are
zero because no z0/z1 face intersection exists. This construction does
not pretend to create a nonzero triple correction where the geometry
forbids one.

For every codimension-r face, Xi has intersection dimension at most4−2r.
Its ordinary boundary has intersection dimension at most3−2r: it misses
the first-two-coordinate faces altogether, while intersecting a third
face in its one-dimensional boundary curve. Empty intersections satisfy
every negative upper bound. The code checks all26 choices of distinct
coordinate faces by exact full-subcomplex intersections. These are
delta-admissibility checks, not simply closedness of the top chain.

## 4. Explicit supported Čech class and a changed exactness receiver

The local comparison is already visible on the nonproduct graph curve.
For any one of its four face points q in (2), write

    V=closed star(q), U=costar(q), L=U intersect V=link(q).

V is an8-triangle disk and L its8-edge circle. This finite-subcomplex
Mayer–Vietoris cover can also be thickened to a good neighborhood cover;
the finite cochain comparison is the receiver being computed. The pulled
back T is zero on U. On V define eta to be supported on the edge opposite
q in the single supporting flag, with value equal to that flag's oriented
coefficient. Then, on every triangle of V,

    d eta=T,     integral_L eta=1,     integral_[K'] T=1. (7)

These are literal cochain equations and integer sums. The comparison
between the relative Thom class and the overlap class is the connecting
map H1(L;Z)→H2(V,L;Z); (7) fixes its sign and generator. The local
primitive is therefore accompanied by a nontrivial Čech overlap, not
treated as global exactness. On the closed graph curve a global primitive
cannot exist, by its period one.

Puncturing changes the absolute receiver. On P there **is** an integral
absolute primitive eta_P: the implementation constructs one by choosing
a dual spanning tree rooted at boundary edges and solving successive
triangle equations with pivot ±1. It verifies every equation and Stokes:

    d eta_P=T on P,    integral_boundary(P) eta_P=1.      (8)

For example the first north class admits a three-edge primitive; all four
receipts retain their actual edge/value lists. Nevertheless T is not exact
in C*(P,boundary P;Z). If a primitive vanished on boundary P, Stokes
would turn its relative period1 into0. Thus no comparison that identifies
T with an exact decoration **and erases the boundary primitive** is
possible. An absolute local comparison is not forbidden; its mandatory
boundary/overlap memory is now constructed.

The factorwise cochains in (7)–(8) pull back to (4) and its supported
face models. The third-coordinate sphere still has absolute period1;
there is no simultaneous global exact replacement for all three Thom
classes. This preserves and sharpens Theory317's obstruction instead
of falsely declaring that its absolute obstruction survives unchanged
after a puncture.

## 5. Source challenge, exact authority and non-claims

The fresh source/adapter read occurred only after root announced the
strict four-client packet `theory318-blind-rdic.md`, SHA-256
`49fa96433ebc380926d3532648dde98ab914037850ed6949eca328c0db49f001`.
The mirror was read-only. The exact source was Kimura,
*Semi-algebraic chains on projective varieties and the Abel-Jacobi map
for higher Chow cycles*, arXiv:1907.01699v2 (revised2020-05-20), source
`../poly-assist/sources/arxiv/1907.01699v2/source/20190509.tex`.
Read lines350–445,460–495,608–812 and the metadata file.

The source requires a smooth projective complex carrier, named deleted
subset, strict normal-crossing faces, support for chain **and boundary**,
full face subcomplexes, a terminal-face ordering and compatible Thom
support. Its front-cap boundary sign is retained. The final general
commuting-face statement is on rational inductive-limit admissible chains;
its cited proof is not reconstructed here and is not promoted to a general
integral theorem. Our integral statement is independently proved and
checked on (4), its boundary and the displayed faces. The literature
contact supplies guard discipline, not a new imported source theorem or
an independently discovered second proof of the generated receipts.

API: `apoly/theory318_geometry.py` exposes `fixture()`,
`receive_packet(packet)` and `evidence()`. Inputs are the exact schema,
Z coefficient and named receiver, three distinct bounded integer endpoint
pairs, and nonzero integral multiplicity of absolute value at most10.
The actual algebraic graph maps and Möbius rotation are rechecked. Counts
and face digests refer to the unit generator; the represented-chain digest
and periods retain input multiplicity. Eight tests cover the construction,
admissibility, ordinary/relative boundaries, exactness distinction,
orientation, hard guards and copy isolation.

No arbitrary PL-to-Chow map, all-chain integral cap commutation, generic
moving algorithm, full higher-coherence comparison, or categorical Kähler
hard-gate discharge is claimed. The strongest geometric next step is a
higher-dimensional nonproduct family with nonempty triple intersections
and independently constructed overlap corrections, preserving the boundary
flux exposed here rather than reusing exact decorations without support.

## Pins (raw-file SHA-256)

```text
8e3079d58409c47307a334f121f2267b1383d002ffdf355236ec9a959e4d1ddc  ../poly-assist/sources/arxiv/1907.01699v2/source/20190509.tex
61545615cf7a2f6235c056c755dae0fc09a05adeac527a085f0eed2ca34512e1  ../poly-assist/sources/arxiv/1907.01699v2/metadata.md
9698c8a3990a5fb930518dda46e0d69ad23179daa52152525c395d6b3208c82f  theory317-geometry.md
ab5f10ea033b4faa995652fa6f5245656b07730910a120754f8a57efd2efa994  apoly/theory313_geometry.py
68df7c451f98a4334529bc0040e17a41b629a1ecbfd1b3ca874bee2774c6f6b3  apoly/theory315_geometry.py
```
