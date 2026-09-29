# Theory317 — transverse three-graph realization and a first comparison obstruction

Advisory proof and exact finite construction; main adjudication pending.
The geometric object is supplied by three actual Möbius graphs. It is not
the nested simplex of Theory316 and not an arbitrary PL-to-Chow producer.

## 1. The actual variety, relative support and shuffle refinement

For three distinct integer endpoint pairs (a_i,b_i), let
`f_i(x_i)=(x_i-a_i)/(x_i-b_i)`. The intrinsic compact graph carrier is
Y=(P¹)³, with coordinates z_i. Its literal embedding into (P¹)^6 is

    j(z_0,z_1,z_2)=((b_i z_i-a_i)/(z_i-1), z_i)_(i=0,1,2).

The Möbius determinant a_i-b_i is nonzero; all arrows are holomorphic and
preserve complex orientation. The relative deleted support is
`D=union_i {z_i=1}`. The six divisors z_i=0,infinity are actual normal-crossing
coordinate divisors; opposite poles of one coordinate are disjoint.
Their residual intersections have the stated complex codimension, not a
formal face label.

Use the inherited outward-oriented octahedral K→P¹ map, explicitly radial
normalization followed by stereographic coordinate
`z=(r_x+i r_y)/(1+r_z)`, with reciprocal chart at the south pole. Poles
are vertices4,5 and the deleted point is vertex0. The facewise smooth
semialgebraic comparison to P¹ is actual; no claim that an abstract finite
matrix already contains continuous geometry is needed.

For factor simplices, the iterated signed shuffle map sends their tensor
to the sum of monotone lattice paths. Flatten ((v0,v1),v2) to (v0,v1,v2).
This is the explicit prism triangulation of |K|³. On the product of three
oriented fundamental spheres it has

    8³ * (6!/(2!2!2!)) = 46,080

distinct top6-simplices and ordinary boundary zero. It extends to the
actual six-factor ambient triangulation in coordinates (f_i(x_i),z_i);
the graph diagonal sends `(v0,v1,v2)` to `(v0,v0,v1,v1,v2,v2)` and is
simplicial. The ambient top simplices are specified by that rule, not
claimed exhaustively enumerated. D and coordinate faces are subcomplexes.

The map from the external tensor cellular model used in Theory316 to these
shuffle chains is therefore an explicit comparison on all27 graph/point
generators W/A/B in three factors, not merely equality of Betti numbers.
Product cells and product simplicial chains are different native objects;
the shuffle map is the retained arrow between them.

## 2. Integral Thom caps and all triple orders

In each factor let t0([0,1,4])=1 and tinfinity([0,1,5])=-1, zero on other
ordered triangles. Pull these actual normal Thom cocycles back along each
coordinate projection, evaluating zero on degenerate projected triangles.
They are closed and have normal integral1. Use the front-face cap, retaining
the degree2 real normal orientation.

On a product of fundamental factors, only shuffles that complete the chosen
factor's two steps first contribute to its cap. The remaining suffix is
exactly the shuffle product on the residual face; crossing an even degree2
factor contributes sign+1. The chosen north/south fundamental triangle
coefficient cancels the north/south Thom sign. Consequently each single cap
is literally the corresponding oriented face chain, and any ordering of
three coordinate caps gives the selected corner with multiplicity1.

The exact implementation checks54 face comparisons over all27 generators,
and all8 pole triples times6 orders:48 triple corner comparisons. Selected
faces have384 top4-simplices, double faces have8 top2-simplices, and triple
faces have a single vertex. These are actual integral chains.

With p fixed coordinates, the real chain degree is6-2p and the retained
total degree is6-p. The signed graph face differential lowers that total
degree by1. Its source sign at remaining position r is (-1)^r. As in the
native tensor comparison, multiply the image at fixed-index set I by
`sigma(I)=(-1)^(sum I)`; the tensor Koszul sign is
`(-1)^(number of earlier fixed coordinates)`, and their ratio is the exact
required sign. Thus the shuffle refinement commutes with the existing
signed face comparison, not just with ordinary topological boundary.

Every product fundamental generator and its ordinary boundary are
admissible: a residual codimension-r face intersects in real dimension
`6-2p-2r`, or not at all, and the ordinary boundaries vanish. Caps preserve
D. This permits the direct integral statement on this explicit submodule.
It does not upgrade the source's general rational inductive-limit commuting
face theorem to arbitrary integral simplicial chains.

The retained hostile is the actual simplex

    [(0,0,2),(1,0,2),(4,0,2),(4,1,2),(4,4,2)].

Taking first-coordinate then second-coordinate north caps gives [(4,4,2)],
while reverse order gives0. Its topological boundary meets that residual
corner improperly. The third coordinate makes it a native chain of our
threefold, not a replacement synthetic complex. Generic cap commutation
remains false.

## 3. Exactness prevents the proposed nested-to-geometric identification

Theory316's corrected nested-simplex cochains have `a_i=d e_i`. Our actual
coordinate Thom cocycles T_i are not exact on the absolute carrier: on the
coordinate sphere with other coordinates fixed at vertex2 (outside D),

    integral_(coordinate sphere_i) T_i = 1.               (1)

Suppose a chain map F:C_*(Y;Z)→C_*(Delta6;Z) supplied the proposed
decoration-preserving pullback, even up to a cochain homotopy:
`T_i=F* a_i+d beta_i`. Then
`T_i=d(F* e_i+beta_i)`, whose value on every2-cycle is zero, contradicting
(1). Therefore this particular map-and-decoration comparison cannot exist.
The same obstruction survives rationalization. It is cohomological and
comes before asking to carry the Theory316 triple primitive K.

This is a precise directional obstruction: it excludes pulling the nested
exact decorations back to these geometric Thom classes. It does not
exclude a local restriction, a different comparison direction, a supported
relative replacement, a higher correspondence, or a new independently
constructed geometric correction. On the named product fundamental
submodule, caps already commute, so adding a fictitious nonzero triple
correction would not be progress. A non-product admissible chain with
transported support and higher data remains a real frontier.

Independently, the frozen blind involution g=(0 1) of the nested simplex
preserves R and every face, but `(Dg-gD)[0,2,3,6]=[3,6]` in fixed component
{0}. The new receiver reconstructs that exact defect. Any action-compatible
comparison must therefore retain invariant cochains/corrections or higher
equivariance data; invariant face labels alone do not suffice.

## 4. Source scope, native API and nonclaims

The Kimura mirror supplies precise admissibility, ordering, support,
subdivision and general rational face-map hypotheses. The exact passages
and hashes are pinned separately. The new finite integral proof above
uses the displayed maps and all27 supplied generators, not an unimplemented
moving lemma or a blanket source theorem.

`apoly/theory317_geometry.py` reconstructs each actual algebraic graph from
three endpoint pairs before producing the chain receipt. `fixture()` and
`receive_packet()` use exact fixed-key JSON, endpoints in [-100,100] with
distinct pairs, and selected-face labels -1,4,5. Boolean/float endpoints,
wrong coefficient or receiver IDs, extra assertions and unknown face labels
are rejected. Output carries degrees separately, literal chain digests,
executed face checks, the period obstruction, and the action defect.

No arbitrary PL→Chow return, integral comparison on all varieties, universal
subdivision invariance of the Theory316 K, categorical Kähler hard discharge,
or equivariant building realization is supplied. Automatic promotions=0.
