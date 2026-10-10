# Actual continuous realization of the marked punctured-torus three-skeleton

Author advisory for root adjudication; automatic_promotions=0. The independent
expected claims precede this construction in independent-construction-goals-v1.json.
The actual prospective metadata question and the root constructor gate precede
selection. Metadata retrieval did not verify a native guard or a theorem.

## 1. Literal carriers, root marks and necessary inputs

Let X be the cubical three-skeleton of (R/Z)^4 subdivided into three intervals
on each circle. Its retained cellular counts are81/324/486/324 and C4 is absent.
Increasing axes0,1,2,3 orient the cubes. Cube79 is the inherited omitted ambient
root; its absence from the boundary basis is a marking, not removal of its
boundary from X. For each v!=79 let B_v be the positively oriented boundary
of the literal closed ambient four-cube indexed by v. Each closed cube is an
embedded four-ball in the ambient torus: its coordinate intervals have length
1/3<1, including the wrap-around intervals. Its boundary lies wholly in X.
Consequently its boundary map S3->X is an actual oriented sphere, with cellular
fundamental chain B_v. No four-ball is attached to X in this construction.

The full95 actual primal/dual basis and the3998-column chain shadow from
Theory367 are necessary inputs, pinned in the construction receipt. They are
not reclassified as prior continuous maps. The source classes are the15
coordinate exterior classes through degree3 and the80 marked beta_v, with
beta_v(B_w)=delta_vw and zero coordinate-torus periods. Their ranks are1/4/6/84.

Lift each of the actual80 monic irreducible binary polynomials P_v to the monic
integer polynomial with the same0/1coefficients. Irreducibility modulo2 proves
irreducibility overQ by the monic Gauss reduction argument. Distinct lifts
have disjoint complex root sets, each is separable in characteristic0, and
constant term1 excludeszero. The Cauchy estimate gives every root modulus<2.
Every P_v(1)>=3, so no root is1. There are569 roots, partitioned by the retained
v label. Within each polynomial order its complex roots lexicographically by
(real part,imaginary part), and assign the existing finite root_index j to that
ordered embedding. This defines actual complex algebraic points, not just
abstract finite indices. Changing this order is a retained marking change.

Here is an actual, reproducible choice of meridians and joining paths. Include
zero and the external basepoint4 in the finite set of points. Choose a Euclidean
minimum spanning tree, breaking equal-length edge choices lexicographically by
the ordered endpoint labels. Its planar edges can be chosen without crossings
and no nonincident vertex lies in an edge interior; replacing such an edge by
its two shorter parts would contradict minimality. Choose a positive radius
rho smaller than1/100of every point separation, the separation from1, and the
distance of every tree edge from every nonincident vertex. If that last finite
set is empty omit it. Take sufficiently thin edge strips and pairwise disjoint
disks of radiusrho about the570 deleted points. Tree paths from4 are detoured
on the disk boundaries, in the positive planar orientation, when passing an
internal puncture. At each target disk finish at the point a+rho. The resulting
based path P_a avoids all punctures, and

    m_a=P_a * (a+rho exp(2pi i t)) * reverse(P_a)

is a literal positively oriented based meridian. The boundary of a regular
neighborhood of this planar tree with its puncture disks gives the usual cut
system: cutting along the retained paths leaves a simply connected planar
region. Thus these meridians form a free basis, and collapsing a spanning tree
in the associated planar spine gives a CW homotopy equivalence from the wedge
R of570 oriented circles to C minus the570 points. This supplies actual root
values, complex embeddings, planar paths and orientation choices. No Galois-
or permutation-equivariant choice is asserted. The radius and tree are retained
parameters; no numerical root-isolation service is claimed by the finite code.

Let Q=(R times T3)^(3), where T3 has its ordinary minimal product CW structure
and axes1,2,3. Graph factors precede increasing torus axes. Its cellular counts
are1/573/1713/1711 and its ordinary cellular differential iszero. This Q is a
literal CW carrier for the specified punctured product skeleton with the above
chosen meridian marking. It is not the full four-dimensional product, and it
is not automatically the specific Morse skeleton of an algebraic section.

## 2. A baseline continuous cellular map

Send the zero meridian circle ofR with degree+1 to axis0 of the ambient torus,
and send every root circle constantly tozero. On T3 use the identity on axes
1,2,3, sending the unique zero-cell to(0,0,0). The product gives a continuous
map to T4. On each d-dimensional product cell its image lies in the coordinate
d-torus when the graph factor is the zero meridian, and in a coordinate
(d-1)-torus for a root factor. The minimal coordinate tori are subdivided into
actual cubical cells but remain within the cubical d-skeleton. Restriction
therefore gives an actual cellular baseline b:Q->X.

Its cellular chains are precisely

    b_*(I)=C_I; b_*(g0,I)=C_(0,I); b_*(g_(v,j),I)=0,

where C_I is the sum of the positively oriented actual coordinate cubical
cells with complementary coordinateszero. These are literal subdivision
maps: each minimal d-cell covers each of its3^d coordinate subcells once.
The increasing-axis orientation matches the prescribed source orientation.

## 3. Relative three-cell insertions and all attaching maps

For each root circle g_(v,j), use its three-cell g_(v,j) times axes(1,2).
Choose a small closed ball in the interior of its characteristic product
cube, centered at(1/2,1/2,1/2); choose a larger concentric ball still inside
that cube. Characteristic maps are injective on these interior balls. Distinct
open three-cells have disjoint interiors. All569 modifications are consequently
simultaneously possible and cannot interfere on cell boundaries.

A radial map of the annulus collapses the inner ball to its center and is the
identity at the outer boundary. Compose b with this collapse. The inner-ball
boundary now maps constantly to c=b(center), which is in the coordinate12
torus inside X2. Join c to the origin by decreasing its axis2 coordinate and
then its axis1 coordinate. Join the origin to the selected cube vertex v/3 by
increasing axes0,1,2,3 through their literal subdivided grid edges. Both paths
are in X2; denote their concatenationlambda_v.

Change the basepoint of the oriented cube-boundary sphere alonglambda_v. The
usual whiskered sphere is explicit: its collar is collapsed to the interval
lambda_v, traversed outward and back, and its oriented sphere part is the
actual boundary of cubev. Equivalently use the path-change homotopy equivalence
from a basedS3 to the interval with the cube-boundary sphere attached at its
far endpoint. This map is based atc and has the same degree-three cellular
fundamental chain B_v, since the whisker lies in X2. On the inner ball modulo
its boundary insert this based sphere with degree+1. On the outer annulus use
the collapsed baseline, and outside the larger ball leave b unchanged.

This is a literal continuous f:Q->X. It equals b on the whole two-skeleton and
on every three-cell attaching map, because the modifications are supported
strictly inside open three-cells. All attaching maps, their overlaps and all
based whiskers are therefore supplied and compatible, rather than inferred
from chain commutation. No extension over a four-cell has been used.

By cellular approximation relative to Q2, f is homotopic, fixed on Q2, to a
cellular f_cell. Its relative cellular degree in a modified three-cell is the
baseline degree plus the oriented cube-boundary degree. The whisker contributes
nothing to the relative groupH3(X3,X2). Thus the complete chain prescription is

    f_cell,*(I)=C_I; f_cell,*(g0,I)=C_(0,I);
    f_cell,*(g_(v,j),I)=B_v for degree3,I=(1,2), andzero otherwise.

It is exactly the3998-column F already frozen in Theory367, now with an actual
continuous producer. In lower degrees the map is unchanged. Since X has no C4,
there is no hidden top boundary ambiguity. The new checker independently forms
the eight oriented faces of each literal sphere and compares them with the
actual B_v primal columns, then checks all corresponding baseline and modified
columns. This comparison is necessary input use for the new geometric proof.
It does not replay the old native backend as a trust ritual.

## 4. Singular-cochain DGA and finite cellular comparison

For every singular cochain c on X define

    f^#c(sigma)=c(f compose sigma)

on every singular simplex of Q. This is an actual map on the actual carriers.
The singular boundary and Alexander–Whitney cup use face restrictions of the
same simplex. Composition with f commutes with all those restrictions, so
f^#d=df^#, f^#1=1, and f^#(c cup d)=f^#c cup f^#d exactly. This is a genuine
strict singular-cochain DGA map overZ, with no supplied-form or finite-cell
multiplicativity assumption. It is a written geometric construction; the
current finite script is not a native interpreter for all singular simplices.

Cellular/singular cohomology comparison identifies its induced cohomology map
with the dual of the displayed cellular chain map. On the full95 marked basis
it is therefore

    xi0 -> e0; xi_i -> u_i fori=1,2,3;
    xi_I -> the increasing exterior product;
    beta_v -> (sum_j e_(v,j)) u1 u2; 1 ->1.

The entire primitive95minor and9025marked cup identities are necessary frozen
chain/cohomology inputs. In particular, choosing the first root cell for each
v gives determinantone in graded blocks1/4/6/84, so the full95image is primitive
and the pullback is integrally injective. The actual map supplies a new strict
singular lift of this previously cohomological statement.

The particular finite dualF remains nonmultiplicative on nonclosed cellular
cochains. Its existing zero-cochain/one-cochain hostile with values1versus0 is
preserved unchanged. The comparison of cellular and singular models is a
cohomology/derived comparison; a strict square involving that particular finite
cup model would contradict the hostile. No strict finite cellular DGA map or
canonical transferred higher operations are inferred.

## 5. Retained obstructions, choices and successor debt

The same assignment on the full graph times T3 would send the source's zero
fourfold coordinate cup to e0u1u2u3!=0. Each beta_v timesxi3 would also be nonzero.
All81degree-four cup defects remain. They obstruct that full-product assignment,
not this three-skeleton construction. No continuous extension of this assignment
or ring return is asserted. Additive evaluation gives a retained module observer,
not a multiplicative inverse, and root/whisker/pinch choices remain part of it.

This supplies actual continuousgeometry and singular pullback on the specified
Q and X. It supplies no algebraic mapQ->X, no V->X map, no same-open affine
Fermat MHS comparison, no GL10/74/native84 marking, no canonical deck-equivariant
averaging, no Floer/quilt product and no compiler/fold dispatch implementation.
Those questions retain their original full guards and completion tests. Changing
root order, paths, pinch choices or the receiver requires a new marked comparison;
none of these choices is silently quotiented. Imported foundations are standard
cellular approximation, planar cut-system topology and singular/cellular
comparison; no Lean kernel proof or standing benchmark discharge is claimed.
