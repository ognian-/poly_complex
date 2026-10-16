# Octic unit monodromy through the actual binary factor

Receiver-local proof candidate for independent review. Coefficients are rational
for the fourfold comparisons; the curve graph calculation is integral. The
selected first boundary remains `(s,t)=(2,14)`. Theory423's actual maps, graph
specialization, multiplicity12 cones and relative existence are inputs.

Write

    g_s(x,y)=x^8+y^8+s x^4y^4,
    F_s=g_s(x,y)-z^8-g_14(U,V)+W^8.

The smooth projective fourfold is `X_s={F_s=0}⊂P5`. Distinguish two commuting
monodromies throughout: `T`, transport around the native parameter `s=2`, and
`h`, the finite scalar μ8 action on the homogeneous Milnor fiber `{F_s=1}`.
The latter, not the former, is used to descend to projective cohomology.

## The eight actual plumbing nodes

The normalized parameter is `ρ^8=(s²-4)/4`, with `s→+2`. The established curve
model `C_s={g_s=z^8}` has two quartic components and four genus3 tails
`H²=Z^8+1`, one at each `η^4=-1`. Its dual graph is K2,4. At infinity on each
tail put `u=1/Z` and `A=H/Z^4`. Then

    A²=1+u^8,   x^4+s/2=z^4 A,   zu=ρ.

Near each of `A=±1`, the first equation solves analytically for A, and the
second solves for x near η because `4η³≠0`. Hence the actual total-space
plumbing equation is **zu=ρ**, and every one of the eight nodes has thickness1.
This proves the thickness in this receiver; it is not imported from the
thickness2 arithmetic example in source2609.23093.

Orient every graph edge from a main quartic to a tail. Let `e_(+,i)` and
`e_(-,i)` be the two edges to tail i. The three integral cycles

    c_i=e_(+,i)-e_(-,i)-e_(+,4)+e_(-,4), i=1,2,3,

form the full graph cycle lattice. The plumbing pairing is

    Q=(c_i·c_j)=2(I3+J3),   Smith(Q)=(2,2,8), det(Q)=32,

where J3 has every entry1. This pairing is positive definite. Picard–Lefschetz
at the disjoint plumbing collars gives `N_ρ=T_ρ-I`, square zero, of rank3 on
compact H1(C_s). The graph pairing describes the map between its weight
quotients; it is not an asserted full original marking of H1(C_s).

The scalar cover action `(x,y)↦(ζx,ζy)` on `{g_s=1}` corresponds on C_s to
`z↦ζ^-1 z`. Its action interchanges the two quartic components and fixes each
tail vertex, swapping the two edges at every tail. Thus it sends each c_i
to −c_i. Inversion of ζ makes no difference to this character. The rank3
monodromy image therefore has homogeneous μ8 character4, namely −1.

## The affine punctures do not add rank

The affine binary Milnor fiber `M_s={g_s=1}` is C_s minus its eight points at
z=0. On the tail chart these are `Z=0,H=±1`. They are distinct sections of the
ρ-model, away from the nodes, so the monodromy may be chosen to be the product
of the eight node twists and the identity near the punctures.

There is an equivariant surjection H1(M_s)→H1(C_s) with rank7 peripheral
kernel. Individual affine vanishing cycles may differ by peripheral terms;
we do not erase them. However each intersection functional with a node cycle
factors through compact H1. Their joint rank is3, since the compact vanishing
cycles span the rank3 graph subspace. The Picard–Lefschetz sum therefore gives
`rank(N_ρ|H1(M_s))≤3`. Its projection is the compact rank3 map, giving the
opposite inequality. Hence the rank is exactly3, and its image projects
isomorphically onto the compact image. The finite μ8 action commutes with
transport, so this image also has character −1. This argument explicitly
rules out an extra rank contribution hidden in the seven peripheral classes.

## A natural tensor comparison with the fourfold

The homogeneous Thom–Sebastiani comparison gives

    H5(M_F) ≅ H1(M_s) ⊗ H1(M_14) ⊗ H̃0(M_(-z^8)) ⊗ H̃0(M_(W^8)).

The degree is `1+1+0+0+3=5`; all groups are reduced where necessary. Each
factor is the Milnor fiber of an isolated singularity when s²≠4. For the two
binary factors, the eight linear factors are distinct. Negative signs can be
absorbed by a fixed eighth root and do not change characters.

This comparison must respect **parameter** transport as well as the finite
homogeneous action. One can see the required naturality directly in the
homogeneous join map: for functions of the same degree8 it sends
`(a,b,r)` to `(r^(1/8)a,(1-r)^(1/8)b)`, for 0≤r≤1, with the endpoint
identifications of a join. The construction is continuous in s on the
punctured parameter disk and commutes with simultaneous scalar multiplication.
The Sebastiani–Thom isomorphism identifies the induced cohomology map; it is
not a separately chosen vector-space isomorphism at every s. Iterating gives
a comparison of the local systems, so `N_ρ` acts in the first tensor factor.
Massey's natural vanishing-cycle formulation (math/9908101, main theorem and
§1.5) is a second source for the natural tensor construction. The usual
Milnor-fiber monodromy in that theorem alone would not identify parameter
transport; the displayed family map supplies this extra compatibility.

The finite cover `M_F→P5\X_s`, sending an affine vector to its projective
class, has group μ8. Rational transfer gives

    H5(M_F,Q)^μ8 ≅ H5(P5\X_s,Q).

The Gysin sequence for the smooth divisor X_s in P5 gives naturally

    H5(P5\X_s,Q) ≅ ker[H4(X_s,Q)(-1)→H6(P5,Q)]
                 = H4_prim(X_s,Q)(-1).

Both maps commute with parameter transport. Rational coefficients are
essential for this argument as stated: integral averaging divides by8.

For the fixed target tensor, the μ8 character multiplicities are those of
four degree8 Fermat variables. The exact character enumeration gives301 in
character0 and300 in each other character. This follows also by deforming
`g_14` to the Fermat binary polynomial along a path avoiding t=±2; its
multiplicities are7 in character0 and6 in the other characters, while each
one-variable reduced H0 has one copy of characters1 through7.

The first-factor monodromy image has dimension3 and character4. Exactness of
rational invariants therefore yields

    rank(T_ρ-I | H4_prim(X_s,Q)) = 3 × 300 = 900.

The ambient hyperplane-square line is fixed. The native parameter has order8
in ρ, so `T_ρ=T^8`. This is an **exact rank900** statement for the actual
fourfold family, improving the prior upper bound1200.

Combining it with the previously proved nonunit semisimplicity and generalized
unit dimension6304 gives900 size-two unit Jordan blocks and4504 size-one unit
blocks. The native unit fixed space has dimension5404; the fixed space of T^8
on full H4 has dimension13808. There are no larger blocks. In particular,
finite local monodromy does not make this family's global monodromy finite.

## Controls and remaining comparisons

The exact companion checks the graph cycle lattice, integral pairing, μ8
character and all character counts. Replacing the −1 image character by the
trivial character would give903, so the geometric graph action matters.
Doubling the node thickness changes the graph Smith invariants to4,4,16.
Omitting affine puncture control or confusing T with h would invalidate the
transfer. The smooth b4 is14708, independently matched by the14707-dimensional
primitive invariant tensor plus its ambient line.

This does not give the integral fourfold monodromy Smith form or the
original24/Pham marking. The graph Smith invariants2,2,8 are not transferred
as fourfold invariants. The actual transported cycle family is T^8-invariant,
but its coordinates in the13808-dimensional fixed space still need the
original marking comparison. Projector cancellation among the horizontal
supports and multiplicity12 cones, strict/total-transform corrections, and
Chow comparison remain open. These are successor obligations, not consequences
of the rational rank computation.
