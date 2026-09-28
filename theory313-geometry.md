# Theory313 — an explicit integral Thom-cap realization of the graph square

Baseline `7c3180e319b03915b24ea2b0dbb0f32ff07733f0`. Fresh post-blind
source/geometry attacker; advisory receiver-local theorem and finite exact
check, not an atlas promotion. `automatic_promotions=0`.

## 1. The actual compactification, not a new abstract square

Let a,b,c,d be finite complex constants, a!=b and c!=d. The executable
adapter restricts to literal integer endpoints of absolute value at most100,
matching its Theory312 producer. Set f(x)=(x-a)/(x-b), g(y)=(y-c)/(y-d).
The compactified actual graph is

    j:P1_z x P1_w -> A=P1_x x P1_y x P1_z x P1_w,
    j(z,w)=((bz-a)/(z-1),(dw-c)/(w-1),z,w).

All formulas are projective: at z=1 the first coordinate is infinity,
at z=infinity it is b, and similarly for w. These are holomorphic Mobius
isomorphisms with nonzero determinant a-b and c-d, hence preserve real
complex orientations, even when a>b or c>d. The image Qbar is exactly the
Theory312 graph, not an inferred cycle from an observer.

Ambient deleted support is D={z=1} union {w=1}; the four ambient divisors
are z=0,z=infinity,w=0,w=infinity. They form a strict normal-crossing
divisor (same-coordinate opposite faces are disjoint). Their intersections
with Qbar are four spheres and four transverse points. The relative chain
is in C_4(A,D;Z), represented by the compact graph fundamental cycle;
it is not the ordinary singular fundamental cycle of a compact open graph.
The intrinsic pair is (P1 x P1, ({1} x P1) union (P1 x {1})).

## 2. Explicit finite sphere and ambient simplicial realization

Take the boundary K of the octahedron with vertices

    0=(1,0,0), 1=(0,1,0), 2=(-1,0,0), 3=(0,-1,0),
    4=(0,0,1), 5=(0,0,-1).

Its triangles are {i,i+1 modulo4,p}, i=0,...,3 and p=4,5. Radial
normalization r(v)=v/||v||, followed by
z=(r_x+i r_y)/(1+r_z), is a facewise smooth semialgebraic homeomorphism
|K| -> P1. Use the reciprocal chart at the south pole. Vertices4,5,0 map
respectively to 0,infinity,1. The outward sphere orientation is the complex
orientation: at the north pole (r_x,r_y) gives the holomorphic coordinate;
at the south pole 1/z=(r_x-i r_y)/(1-r_z) has the opposite planar sign
required by the outward orientation.

Order the equatorial vertices 0<1<2<3, put every equatorial vertex below
both4 and5, and leave4 and5 incomparable. Every simplex is totally ordered.
The integral oriented fundamental chain is

    eta=[014]-[015]-[034]+[035]+[124]-[125]+[234]-[235].

For each ordered triangle pair take all six (2,2)-shuffle simplices of its
product, with permutation sign. This is the standard explicit prism
triangulation: vertices are pairs, and each maximal simplex is a monotone
lattice path in [0,2] x [0,2]. Adjacent products agree on common faces.
It triangulates |K| x |K|, not the affine algebraic raw staircase of the
old Chow comparison. The fundamental product eta x eta has384 distinct
4-simplices; the full f-vector is (36,288,832,960,384). Its ordinary
topological boundary is zero by the oriented prism boundary formula.

An explicit compatible ambient triangulation is also available, without
appealing to an unspecified triangulation theorem. Use coordinates
(u=f(x),v=g(y),z,w) on A and the four-fold ordered product K^4, triangulated
by all monotone paths in the products of factor simplices. This has
1296 vertices and10,321,920 top simplices. It is specified combinatorially,
not enumerated by the finite checker. The graph is the simplicial diagonal

    (i,j) -> (i,j,i,j).

Indeed every chain of graph vertices is coordinatewise monotone and extends
to a maximal chain in an ambient product cell. Under the natural prism
homeomorphism it is exactly u=z,v=w. Coordinate face and deleted-support
subsets are subcomplexes; each individual coordinate face is full. A
barycentric subdivision would make all unions of faces full, but we do not
claim to have transported our explicit cocycle tables through that
subdivision or implemented Kimura's whole good-triangulation limit.

## 3. Supplied integral normal Thom cocycles and literal caps

Define t_0 in C^2(K;Z) to take value+1 on [014] and0 on all other ordered
triangles. Define t_infinity to take value-1 on [015] and0 elsewhere.
They are cocycles because K has dimension2. Each vanishes on the simplicial
complement of its pole and evaluates to1 on eta. The complement is the
opposite closed hemisphere, a disk; thus the relative class is the
positively oriented local generator of H^2_{pole}(P1;Z). These are explicit
Thom cocycles, including the minus sign at the south pole, not chosen only
up to an unspecified rational normalization.

On the ambient ordered product pull them back along the z or w projection.
Concretely, on a2-simplex evaluate t on its three projected vertices if
they are distinct, and0 if the projection is degenerate. Projection is a
simplicial map, so these degree2 cochains are cocycles. Their relative
supports and normal orientations are inherited from the indicated complex
coordinate; a transverse coordinate sphere pairs to1. Restriction along
j is the same formula on the two-factor graph complex.

With vertices in their simplex order, use the exact front-face cap formula

    T cap [v0,...,vk] = T([v0,v1,v2]) [v2,...,vk].

The product partial order is good for each pole face: once a coordinate
equals4 or5, it cannot move further within a simplex. Hence every nonzero
cap lies in that face. Cap preserves the deleted-support subcomplex. Since
dT=0 and degree(T)=2, delta(T cap c)=T cap delta(c), over Z. This identity
is checked on all2500 simplices for each of the four cocycles:10,000 exact
checks. All3840 cocycle equations on graph3-simplices are also checked.
The proof via pullback of a cocycle covers the ambient complex, whose
ten-million top simplices are not claimed exhaustively checked.

Only the shuffle XXYY survives the first-coordinate cap on eta x eta;
only YYXX survives the second-coordinate cap. Both shuffle signs are+1
because the factor dimensions are even. The selected factor triangle has
coefficient+1 times t_0=+1, or coefficient-1 times t_infinity=-1. Therefore

    T_z^epsilon cap [Qbar] = [{z=epsilon} graph sphere],
    T_w^epsilon cap [Qbar] = [{w=epsilon} graph sphere],
    T_w^eta cap T_z^epsilon cap [Qbar]
       =T_z^epsilon cap T_w^eta cap [Qbar]=[(epsilon,eta)].

All are equalities of actual integral simplicial chains, with multiplicity1
at every corner. Each face has eight oriented2-simplices. Under j and
deletion of its fixed cube coordinate, these are exactly V_a W_g,
V_b W_g,W_f H_c,W_f H_d, and the points (a,c),(a,d),(b,c),(b,d).
In particular the cap at w=0 supplies the claimed intersection W_f H_c.

The fundamental chain and its four face chains are admissible: their
intersection with any residual codimension-r face has real dimension
4-2r, respectively2-2r, or is empty. Their topological boundaries vanish.
After restricting to a face, admissibility is measured against remaining
faces, not against the face already taken. Corners have no remaining
coordinates. Removing D cannot worsen these dimension inequalities.

## 4. Two differentials, the totalization sign, and a hostile control

Keep each remaining-face carrier as a separate summand. Let n be the number
of remaining cube coordinates and k the real chain degree. The cubical
face differential has bidegree(-1,-2), and delta has bidegree(0,-1).
Put p=2-n and q=2n-k. In this intrinsic indexing, face raises p and
delta raises q; the commuting degree-even caps give face*delta=delta*face.
The signed cubical operator is sum_i (-1)^(i-1)(T_i^0-T_i^infinity).
For this product fundamental submodule, distinct-coordinate caps commute,
so its square is zero. Totalize by

    D = face + (-1)^p delta.

The two cross terms cancel and D^2=0. If the ambient complex dimension4 is
used in Kimura's indexing, every q is shifted by+4; the same sign works.
Thus delta[Qbar]=0 but

    face[Qbar]=(V_a-V_b)W_g-W_f(H_c-H_d),

which is not zero as a direct sum of named face chains. No cubical boundary
has been identified with ordinary topological boundary.

The scope of strict integral interchange is essential. For the4-simplex

    [(0,0),(1,0),(4,0),(4,1),(4,4)],

first taking the first-coordinate0 cap and then the second gives [(4,4)],
whereas the reverse order gives0. Its3-dimensional boundary meets the
codimension-two corner outside D in dimension0>3-4; it is not
delta-admissible. This is an exact hostile example against claiming
commuting Alexander-Whitney caps on all simplicial chains. We prove
interchange here on the named product fundamental-chain receiver and its
integer linear combinations only. Kimura's general Q commuting-face
proposition is neither silently strengthened nor needed for that proof.

## 5. Independent tame-symbol shadow and authority boundary

In Bolbachan's rational exterior-function receiver the same Qbar maps to
(Qbar,f wedge g,projection). The four divisorial residues are
g,-g,-f,+f at x=a,x=b,y=c,y=d, respectively. All other divisors have
zero valuations, including x=infinity and y=infinity where the relevant
function is a unit of value1. Applying the degree-one valuation again
cancels at each corner, with first path coefficients(+1,-1,-1,+1) and
opposite second path coefficients. This independently reconstructs the
cubical signs, but it supplies no integral return map from that receiver.

The companion source packet pins the actual Kimura and Bolbachan TeX and
the read passages. Their general theorems remain source-scoped. Our finite
integral cap theorem has the direct proof above and an independently
enumerated chain calculation. The adapter reconstructs the exact Theory312
service output from its endpoints, checks its entire dictionary, rejects
extra claimed metadata, boolean endpoints and altered graph/corner fields,
then constructs the finite receiver. Its native output sort is
`NativeThomCapGraphSquare`; descriptive output_kind is
`NativeIntegralThomCapGraphSquare`.

No Chow return, old raw-staircase repair, all-variety integral monoidal
comparison, arbitrary cap commutation, choice-independent ambient limit,
or benchmark hard discharge is supplied. The strongest successor is an
explicit admissible non-product chain with nonzero topological boundary,
including its ambient good subdivision and transported cocycle tables.
This would test the genuinely mixed differential square beyond the present
fundamental-cycle submodule, without pretending the source's general
coefficient/choice questions were already paid.
