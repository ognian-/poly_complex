# Actual C49 integral marking from its sphere cover

Receiver-local construction for independent review. The operative continuation
is **ns_sphere_monodromy_v4.py/output-v4**; the operative cellular construction
is **ns_ribbon_homology_v2.py/output-v2**. Earlier drafts retain failed guards
and earn no authority. The existing49 holomorphic forms and identification of
the selected coefficient curve are inputs from Theory422.

## A geometric Hurwitz system

Use the actual function field

    w²=(v²+1)(v²+9),
    t=((v²+1)w-8v)/(16v),
    h²=(t+1)/v, s³=1/t, p³=(2t+1)/t.

Its degree over C(v) is36: the established connected degree18 radical cover
of E0 followed by the degree2 elliptic projection. The finite branch values
are0, ±i, ±3i and the four roots of Q=v4+6v2−3. Infinity is unramified: the
old place table has t-pole order3, h²-pole order2, s³-zero order3 and p³-unit
on each of its two E0 points. The local finite profiles are independently
checked against the actual valuations:

- at0: twelve3-cycles;
- at each root of Q: eighteen fixed sheets and six3-cycles;
- at ±i: eighteen2-cycles;
- at ±3i: six6-cycles.

Their total defect is168 and Riemann–Hurwitz gives genus49.

Take base v0=4+5i. For each branch value b, the stem is the straight segment
from v0 toward b, stopped at `b+(b-v0)/|b-v0|*(-1/256)`. The circle is the
positively oriented radius1/256 circle at b, starting at that endpoint;
return on the same stem. Exact algebraic distance checks show the disjoint
branch disks miss every other stem, and distinct stems meet only at v0.
The argument intervals of b-v0 certify the recorded counterclockwise order.
The initial radius1/64 failed this test and was rejected. These are literal
paths on the v-line, not a formal presentation assigned to an unknown cover.

At the base, choose two certified w-roots and one h,s,p-root over each. Their
2×2×3×3 phase labels give36 distinct points. Continue two reference lifts;
root-of-unity equivariance supplies all36. Every accepted parameter segment
has a certified nonzero finite radicand and a radicand ratio in the open
right half-plane. Thus its principal logarithm determines the unique nth-root
continuation from the starting root. At each endpoint, direct isolated root
boxes reset interval width, with exactly one overlapping the predicted box.
All computations use192-bit outward-rounded real/complex intervals. Wide
segments bisect until the guards pass. This is not nearest-root sampling.

The equivalent identities

    ((v²+1)w-8v)((v²+1)w+8v)=Q²,
    2t+1=(v²+1)w/(8v)

avoid interval cancellation at zeros of t and t+1. A separate hostile check
rejects zero-containing v boxes, NaN and infinity. Sage's comparisons with
NaN were unsafe for the earlier drafts: explicit `is_NaN` and `is_infinity`
checks are mandatory in v4. The v2 global product test failed; v3's proposed
finiteness guard failed its hostile test. Neither draft is admitted.

The operative3583 accepted segments produce nine permutations with exactly
the above profiles, a transitive orbit of36 sheets, and ordered product1.
The independent profile/product controls reject omission of origin monodromy.
The base-root ordering is only a labeling convention: labels are transported
consistently and no geometric claim depends on their lexicographic choice.

## Integral cells and intersection pairing

Let T be the embedded star of full stems ending at the nine branch values.
Its inverse image is an oriented ribbon graph on the actual smooth compact
curve. There are36 vertices above the base,156 above branch values,324 edges
and36 complementary disks. Indeed P1\T is a disk containing the unramified
point at infinity; its unramified cover has36 disk components. Include the
unramified preimages of branch values as valence-one vertices.

At a base vertex the ribbon order is the certified counterclockwise star
order. At a branch vertex it is the cycle order of the positively continued
local permutation. The local coordinate v-b=u^e proves this orientation:
one positive circuit sends a lifted ray to the next counterclockwise ray.
This identifies the combinatorial ribbon with the actual complex orientation.

The exact cellular matrices satisfy d1d2=0. A spanning tree has191 edges;
the remaining133 edges give a free integral basis of graph cycles, each
recorded as its edge followed by the unique tree return path. Contracting the
tree splices the vertex orders and leaves a one-vertex oriented ribbon with
266 labeled half-edges. Two oriented free-edge cycles intersect+1 when their
outgoing and incoming half-edges alternate in the positive cyclic order,
−1 in the reversed arrangement and0 otherwise. A small disk perturbation
at the contracted vertex proves this formula, including its sign.

The resulting integral skew matrix has rank98. The36 face boundaries span
a rank35 **primitive** lattice: their nonzero Smith invariants are all1.
They equal the integral radical of the intersection form, not merely its
rational span. Hence capping the disks gives

    H0=Z, H1=Z^98, H2=Z, with no H1 torsion.

An explicitly saved unimodular133×133 basis change gives98 cycles with
unimodular symplectic pairing and35 face relations. Each resulting cycle is
an integral combination of the recorded geometric graph paths. Thus this is
a full integral geometric basis on the actual C49, not an abstract rank98
module or a rational completion of the old six-loop Gram matrix. Paths may
pass through ramification points on the normalized smooth curve; their local
u-coordinate resolves that passage. The construction also supplies explicit
cellular chains and integral cup/intersection data.

The source mechanism is the Hurwitz-to-homology construction described in
Frauendiener–Klein1510.09063§7 and Neurohr's thesis§4.6. We reconstruct it as
an actual ribbon CW complex, retaining face relations and their Smith test.
The original sources' numerical monodromy procedures are replaced here by
guarded interval continuation. Their general construction does not identify
any of our older K3, Work2 or octic markings automatically.

## Actual deck actions and retained integral gluing

The three phase shifts in h,s,p act on the36 labels and commute with every
branch permutation. They therefore act on the actual cells. Transporting
edge chains and reducing modulo the proved face lattice gives three integral
98×98 matrices. They preserve the symplectic form, commute and have orders
2,3,3. This represents the actual C2×C3² deck subgroup of order18; the other
members of the historical144-element action still require geometric maps.

Exact Smith reduction gives

    H1(C49,Z)_(C2×C3²) = Z² ⊕ (Z/3)^6.

The common invariant lattice has rank2, with restricted polarization9.
The separate invariant-lattice companion takes saturated integral kernels,
so it also records:

- the h-invariants: rank50, polarization type(1,2 repeated24times);
- s and p invariants: each rank26, type(3 repeated13times);
- sp invariants: rank18, type(3 repeated9times);
- sp² invariants: rank34, type(1,3 repeated16times);
- C3² and full18 invariants: the same rank2 lattice, type(9).

These exact pairings are new integral constraints for Prym composition. In
particular rational character projectors do not eliminate the six3-torsion
coinvariant factors. The unramified double cover Eprime→E0 has index2 on
integral H1 pullback. In C49→Eprime the actual inertia generates C3², so the
pullback H1 is primitive (a path lifts closed after multiplying by inertia
loops, whose projections are null-homologous). Consequently the E0 pullback
has index2 in the saturated invariant lattice. Its degree18 pairing agrees
with this index and the saturated pairing9. This statement uses the actual
cover and inertia; it is not inferred from equal dimensions.

The remaining work is to express the older elliptic lifts in this basis,
compute certified periods of all49 forms, extend the full144 action, and
construct the original18/84/134 and Work2/cochain/deRham comparison maps.
The sphere star succeeds as a different geometric construction from the
proposed elliptic cut polygon; that alternate route remains available. No
four relations among the older six loops are inferred merely from their
rank2 Gram matrix. No general Hodge or Chow conclusion follows here.
