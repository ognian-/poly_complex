# Theory314 — a non-product admissible ball and its mixed integral cap square

Baseline `1e1f4b9be4e50ef5af3a9d0f988155d41af599a4`, closed Theory313.
This is a post-blind native geometry construction in the Theory314 campaign.
The prior wave40 reviewer was reused as a constructive geometry attacker;
this is not claimed to be another independent blind discovery. No atlas or
grammar promotion is made here; `automatic_promotions=0`.

## 1. A literal new chain in the old algebraic graph

Retain the actual Theory313 graph

    j:P1_z x P1_w -> P1_x x P1_y x P1_z x P1_w,
    j(z,w)=((bz-a)/(z-1),(dw-c)/(w-1),z,w),

for distinct finite endpoint pairs a,b and c,d. Work in its octahedral
ordered-product triangulation L=K x K, with the prism/shuffle meaning of
product used in Theory313. The normal-crossing faces are the two zero and
two infinity coordinate divisors. The deleted support remains z=1 or w=1.
Use the complex orientation and integral simplicial chains throughout.

Let v=(4,4)=(north,north), the z=w=0 corner. Define B to be the closed star
of the original vertex v in the barycentric subdivision sd L. Give B the
orientation induced by the subdivided graph fundamental chain. This is an
actual semialgebraic chain under the same graph parametrization, not a
formal symbol with prescribed boundary. It is not an algebraic subvariety.

Here is its complete finite definition. For every oriented top simplex
sigma=[v0,...,v4] of L containing v, retain the barycentric flags obtained
from permutations pi of its five vertices with pi(0)=v. Order each flag by
reverse inclusion:

    [bar(sigma), bar(pi0,...,pi3), ..., bar(pi0,pi1), bar(pi0)].

Its coefficient is coefficient(sigma)*sign(pi). In degree k the general
formula additionally multiplies by (-1)^(k(k+1)/2), the sign reversing the
standard increasing flag; in degree4 that sign is +1. The vertices of every
original face retain their original ordered-simplex order. The code
implements this formula, not a floating point barycentric triangulator.

The complete face complex of B has f-vector

    (433,3168,7344,6912,2304).

There are2304 oriented top simplices and2304 nonzero oriented boundary
tetrahedra. Its link at v is sd(link_L(v)), a triangulated3-sphere, since L
is a PL triangulation of the product of two2-spheres. Thus B is a PL4-ball
and delta B is its nonzero oriented3-sphere. Every top flag contains v
as a singleton, and every one of its barycentric vertices is a face
containing v. Consequently B misses z=infinity, w=infinity and both deleted
divisors altogether.

## 2. Why this carrier really is non-product

Restrict to the square formed by the edges [1,4] in the two factors. Let
s,t in [0,1] measure distance from the north endpoint. The prism diagonal
joins (1,1) to v. In either of its two triangles the barycentric weights
are

    1-max(s,t),  min(s,t),  abs(s-t),

with the first weight at v. The derived star of a vertex in a simplex is
the region where its barycentric weight is maximal. Therefore membership
in B on this square is precisely

    1-max(s,t) >= max(min(s,t),abs(s-t)).                 (1)

Both (3/5,3/10) and (3/10,3/5) satisfy(1), but their recombination
(3/5,3/5) does not. The square is a subcomplex, and barycentric subdivision
and taking this vertex star restrict to it, so these are also statements
about the full B. A Cartesian product support contains every recombination
of its two projections. Hence B is not a product support or a scalar
multiple of a product fundamental chain. It has a sloping boundary, not the
product boundary of a pair of disks. It is nevertheless a local PL ball;
non-product here does not mean that the ball has exotic topology.

The coarse minimum-vertex map below sends B to the product of the two north
hemispheres. That identifies a useful pushforward, not the fine geometric
carrier with its coarse product shadow.

## 3. An actual good ambient subdivision and transported Thom tables

Use the Theory313 ambient ordered product K^4 in coordinates
(u=f(x),v'=g(y),z,w). Take its barycentric subdivision, ordered by reverse
inclusion on barycentric faces. This is a completely specified finite
ambient triangulation, although its entire8-dimensional simplex list is
not enumerated. The graph embedding (i,j)->(i,j,i,j) subdivides simplicially;
the above B is therefore an actual ambient subcomplex. Every union of the
specified coordinate faces and deleted divisors is a subcomplex before
subdivision and becomes full after it: a chain of faces whose barycentres
lie in that union has its largest face in the union. Once a reverse-ordered
flag enters such a union, every subsequent vertex stays in it. This is the
good terminal order required by the front-face cap convention.

Define r:sd L->L by sending a barycentric vertex bar(sigma) to the minimum
vertex of sigma in its original simplex order. Reverse inclusion makes
these minima weakly increasing, so r is an ordered simplicial map. The
same definition applies to the ambient ordered product. On each simplex,
r and the subdivision homeomorphism take values in that simplex and are
joined by its straight-line homotopy. For a pole face H, r(bar(sigma)) is
in H iff sigma is wholly in H: poles are terminal in each original
coordinate simplex. Thus the homotopy also respects the complementary
pair defining the local normal class, not merely the absolute sphere.

Transport the four actual Theory313 cocycles by

    T'_i^epsilon = r^* T_i^epsilon.                      (2)

Concretely, on a barycentric2-simplex evaluate the old cocycle on its three
minimum vertices; repeated projected vertices contribute0. This retains
the integral normal orientation, including the old south-pole minus sign.
The simplicial map proves dT'=0 and transport of the local integral Thom
class. No rational rescaling or source-scoped integral interchange theorem
is being substituted for this construction.

The executable contains the formula on the whole specified subdivision.
The companion JSON gives the433 actual barycentric vertices of B, the
2304 top and2304 boundary simplices by vertex id, and the full sparse
transported degree-two cochain tables on its face complex:225 nonzero
entries each for z=0 and w=0, none for the absent infinity faces. It also
contains the actual cap disks and their boundary cycles. The ambient
extension is proved from(2), not claimed exhaustively checked on K^4.

For independent normalization, normalized simplicial pushforward satisfies

    r_# Sd(c)=c,
    r_# B = N x N,                                      (3)

where N is the oriented closed north hemisphere chain. The first equality
holds since precisely the decreasing vertex permutation has distinct
minimum vertices, with coefficient+1 after the reversal sign. In the star
restriction the same permutation survives for every original top simplex
containing v. These simplices are exactly the hemisphere product. The
checker also verifies r_# delta B=delta(N x N).

## 4. Literal face disks, admissibility and nonzero mixed terms

Use the unchanged front cap formula

    T' cap [b0,...,bk] = T'([b0,b1,b2]) [b2,...,bk].      (4)

If this is nonzero then r(b2) lies in the selected pole face, so b2 is
itself a face contained in that divisor. Every subsequent flag face is
contained in b2. Hence(4) lands literally in the intended subdivided
divisor. The cap/boundary formula and dT'=0 give

    delta(T' cap c) = T' cap delta c.                    (5)

This is an integral chain identity. All80644 instances on the20161
nonempty simplices of B and four cocycles are checked. All27648 cocycle
equations on3-simplices and all80644 cap-support instances are also checked.

There are exactly two nonempty face disks:

    F_z = T'_z^0 cap B = star_v(sd({north} x K)),
    F_w = T'_w^0 cap B = star_v(sd(K x {north})).         (6)

The equality is checked as oriented integral chains against independently
subdivided face-sphere stars, not inferred from their ranks. Each disk has
eight2-simplices and its nonzero boundary has eight edges. Both iterated
zero caps give +[v]; any composition involving infinity gives0. Besides
exact enumeration, the corner normalization follows from(3), naturality
of ordered cap under r, and the hemisphere normal degree1. A0-chain
supported at the single corner is determined by that pushforward.

Admissibility includes the ordinary boundary. The intersections of B with
the residual codimension-one faces have dimension2; its intersection with
the zero-zero corner has dimension0. The boundary delta B intersects
those faces in the two boundary circles, of dimension1, and misses all
corners. These are exactly the bounds4-2r and3-2r. On each face disk the
only remaining corner has dimension0; its boundary circle misses that
corner. Infinity and deleted-support cases are empty. This also follows
geometrically by intersecting the derived star/link with the full face
subcomplexes. The checker independently computes every such support
dimension and records every empty and nonempty case in the JSON.

Unlike Theory313's fundamental cycle, both sides of each equation

    delta F_z = T'_z^0 cap delta B,
    delta F_w = T'_w^0 cap delta B                       (7)

are nonzero. Thus the mixed square is not passing because its ordinary
boundary column vanished.

## 5. Signed totalization and the retained hostile example

Keep every residual-face carrier separate. Let n count remaining cube
coordinates and p=2-n. The cubical operator is the alternating sum over
the remaining coordinates of their zero-minus-infinity caps. It has
bidegree(-1,-2) in(n,topological degree), whereas delta has(0,-1).
On B, its boundary, the disks in(6), their boundaries and the corner,
distinct-coordinate caps commute. This follows from the two computed
corner coefficients for B; in degrees below4 both orders vanish, and the
remaining-face versions have only one coordinate. The generated integral
submodule is stable under both operators. Therefore

    face^2=0,  delta^2=0,  face delta=delta face,
    D=face+(-1)^p delta,  D^2=0.                        (8)

The two mixed components of(8) are the nonzero eight-edge cycles in(7),
with their cubical signs. Replacing D by face+delta leaves precisely twice
those cycles. That hostile sign check is recorded exactly; no numerical
cancellation tolerance is involved.

Strict interchange is not true on every simplex of this good subdivision.
The JSON retains an actual top simplex of B on which the two zero-cap
orders differ, together with both outputs and its boundary-admissibility
failure. Explicitly let

    S=[(0,0),(0,1),(0,4),(1,4),(4,4)],
    s=[bar(S),bar(S[1:]),bar(S[2:]),bar(S[3:]),bar(S[4:])].

On the singleton chain +[s], first taking the w-zero cap and then the
z-zero cap gives+[v]; the reverse order gives0. Its boundary contains v,
violating the codimension-two bound0<=3-4. In particular, being a simplex in a good ambient triangulation
does not make its individual boundary admissible. Cancellation in the
whole oriented ball is essential. No extra homotopy correction is needed
on the displayed generated submodule, but no arbitrary-chain strictness or
general all-subdivision choice-independence is claimed.

## 6. Authority, limits and next step

The native output is `NativeNonProductAdmissibleThomBall`. Its service-ready
constructor `apoly/theory314_geometry.py:receive_cap_packet` consumes the
entire canonical derived Theory313 `NativeThomCapGraphSquare` service
packet, not a raw alleged cap witness. It reconstructs that precursor from
its guarded endpoints and compares canonical JSON, rejecting extra fields,
nested boolean/integer aliases, tuples and floats. It retains the actual
endpoint map and precursor digest, giving a genuine graph -> cap ->
non-product chain constructor. `certificate` constructs the fixed
combinatorial receipt independently of an input envelope.
The written geometric argument
and finite exact integer computations are complementary authorities; there
is no new Lean proof or imported general integral cap-commutation theorem.
The nine focused tests pass in the declared Sage/Python wrapper runtime,
including exact equality of the frozen JSON with the actual constructor.

B is a genuine non-product real chain in the fixed complex algebraic graph,
not an algebraic cycle with a claimed Chow preimage. There is no native
Chow return, universal integral moving/comparison theorem, arbitrary chain
interchange, or discharge of a standing benchmark hard obligation. The
four-client blind residuals therefore remain unchanged by this lane.

The strongest next geometry test is a supplied nontrivial subdivision
comparison between two such admissible mixed carriers, retaining the actual
transported cocycles and a chain-level comparison/homotopy for their caps.
The present min-vertex pushforward should not be relabelled as such a
general choice-independent equivalence.
