# Theory291 — an integral obstruction on the actual smallest Work2 two-cell

Advisory receiver-local proof at baseline
`ea4475e799e78a4e906df8e032092e1474295438`.
Frozen design: `theory291-solid-work2-design.md`. Root adjudicates;
`automatic_promotions=0`. No literature or mirror theorem is newly used.

The literal Theory290 primitive graph-edge chain on the actual q=3 hexagon
has NONZERO class in CH^2(M3,1) over a characteristic-zero field. In fact a
geometric multiplicative detector takes it to -1. There is therefore no
admissible integral two-chain filling this particular boundary. The detector
has order two, but this does NOT establish the order of the original class,
the existence of a filler for twice the chain, or rational vanishing.

## 1. The inherited cell, with all integral signs retained

Use the literal `oriented_tower(3)` of `apoly/theory158_work2_chow.py`.
Its six ordered vertices are

    0=(0,+,-), 1=(0,-,+), 2=(+,0,-),
    3=(-,0,+), 4=(+,-,0), 5=(-,+,0).

Its ordered edges are 02,05,13,14,24,35, each directed from its smaller
vertex to its larger vertex. There is exactly one two-cell, containing all
six vertices. Its boundary signs in that edge order are

    (+1,-1,+1,-1,+1,+1).                               (1)

Equivalently the oriented hexagonal path is 0→2→4→1→3→5→0. This is the
actual active-block cell, not a newly chosen square or formal polygon.
For each directed edge e let Gamma_e be exactly the Theory290 graph of
its primitive cross-ratio, with boundary target-source under
`partial=face0-faceInfinity`. Set

    Z=Gamma_02-Gamma_05+Gamma_13-Gamma_14
                              +Gamma_24+Gamma_35.       (2)

It is a closed integral member of z^2(M3,1), because its vertex boundary
is zero. We use that cancellation only to define its class, not to infer
that it is a boundary.

## 2. A genuine morphism on the native compact moduli, not a rational guess

Retain M3 for the actual K_(2,3), m=1, all-one dimension vector, canonical
theta=(3,3,-2,-2,-2), with theta(subrepresentation)<0 stability. Arrows
are A_j,B_j from the two sources to sink j. Define

    pi:M3 -> P2,
    pi(A,B)=[x:y:z]
      =[A0*B1*B2:B0*A1*B2:B0*B1*A2].                   (3)

There are NO basepoints on the stable locus. Indeed every sink has a
nonzero incoming arrow, and each source has at least two nonzero outgoing
arrows: otherwise its closure is a proper subrepresentation with theta
at least 3-2=1. Thus at most one B_j is zero. If all B_j are nonzero,
vanishing of all three coordinates would force all A_j=0, impossible.
If B_j=0, then A_j!=0 and both other B coordinates are nonzero, so the
jth projective coordinate is nonzero. This exhausts the stable locus.
All three monomials have the same gauge character
`(product sink weights)/(source1 weight * source2 weight^2)`;
their ratios are gauge invariant. Thus the map descends regularly to the
geometric quotient. It is proper since M3 is projective.

For contrast, the apparent basepoint with ratios (infinity,infinity,zero)
has B0=B1=0. It is UNSTABLE: source2 together with sink2 has theta=+1.
It cannot be used as a point of this compact stable moduli. The exact
companion enumerates all64 binary arrow supports, finding13 stable ones
and zero stable basepoints. The argument above handles arbitrary scalars;
the finite enumeration is an independent support check.

The three edges with a fixed minus sign map to the corresponding coordinate
point; the other three map isomorphically to the coordinate lines. With the
literal edge parameter t=lambda and actual endpoint charts, they are

    edge05: [1:0:t], lambda=z/x, coefficient -1;
    edge13: [1:t:0], lambda=y/x, coefficient +1;
    edge24: [0:1:t], lambda=z/y, coefficient +1.          (4)

These degree-one expressions verify multiplicities, not only images.
Collapsed edge graphs push forward to point times square, which are
degenerate chains. The remaining pushed chain is therefore

    Gamma_(x=0,z/y)+Gamma_(z=0,y/x)-Gamma_(y=0,z/x)       (5)

in the normalized cubical complex on P2.
No identification of M3 with a named toric blowup is needed for this proof.

## 3. A boundary-invariant detector, including the admissibility check

Let the base field be k of characteristic zero (in particular k=C is
allowed), extend to K=k(a,b,c) with a,b,c algebraically independent, and
intersect with the generic line

    D: a*x+b*y+c*z=0.                                   (6)

This line misses the three coordinate points. Thus its inverse image
meets none of the contracted edge curves and meets each curve in (4)
once, away from both graph boundary points. The three cube-coordinate
values, with their inherited signs, are

    z/y=-b/c,  y/x=-a/b,  z/x=-a/c; signs +,+,-.         (7)

All these values are nonzero, finite and different from1 over K. Their
product with multiplicities is

    (-b/c)*(-a/b)/(-a/c)=-1.                            (8)

Here is why this calculation obstructs ANY admissible integral two-chain,
not just a chosen graph ansatz. For a zero-cycle in z^1(K,1), define

    epsilon(sum n_P[P])=product Norm_(K(P)/K)(t(P))^n_P.

Its support excludes0 and infinity by admissibility and excludes1 by the
definition square=P1 minus{1}. This homomorphism to K^* kills every
cubical boundary. To verify this directly, normalize the projective closure
of an integral admissible curve in square squared, with coordinate functions
f,g. The alternating boundary product is

    product_(ord f !=0) Norm(g)^ord f
       / product_(ord g !=0) Norm(f)^ord g =1.           (9)

This is multiplicative Weil reciprocity on the normalized complete curve.
In this use the tame-symbol signs are all1: simultaneous zeros/poles of f
and g are forbidden, since an admissible dimension-one curve cannot meet
a codimension-two face of square squared. At points removed by f=1 or g=1
the potentially remaining tame factor is1. Constant-coordinate and
degenerate curves give the same trivial product. Formula (9), including
residue-field norms, is equivalently the elementary divisor reciprocity
identity; it is the ordinary curve-theoretic authority in this detector,
not a numerical experiment or a new source theorem.

Suppose an admissible two-chain Y in z^2(M3,2) had partial Y=Z. Base-change
to K and intersect it with the inverse image of (6). This operation is
legitimate for that FINITE chain and all its faces: a generic hyperplane
meets properly every positive-dimensional projected component and misses
all zero-dimensional projected components. In particular, since the double
faces of an admissible Y have dimension at most zero, the generic line
avoids them. The resulting proper intersection has dimension one and, after
proper pushforward to square squared, is a member of z^1(K,2). Its boundary
is the pushed intersection of Z with the same divisor. Cartier intersection
and face restriction commute here because all intersections are proper;
locally both are the same intersection multiplicities of the two Cartier
equations. Proper pushforward also commutes with the face divisor. These
facts can equally be used on the graph of (3); no rational-map exceptional
term is omitted because (3) is already regular.

Consequently (9) would force the value (8) to be1, contradicting -1!=1.
This proves

    [Z]!=0 in CH^2(M3,1),
    Z is not the boundary of any admissible integral two-chain.       (10)

The argument also obstructs every odd multiple of Z. It preserves exact
integral coefficients before any rationalization.

## 4. Hostiles, scope and strongest successor

Reversing the two-cell orientation inverts (8), still giving -1. Squaring
every edge character doubles its endpoint multiplicities and changes the
detector to1; this is a DIFFERENT chain and a neutral detector does not
supply a filler. Replacing the actual stability condition by a projective
coordinate closure falsely admits the unstable basepoint above. A graph
of two torus characters hitting a cube corner along a whole boundary curve
is not admissible and cannot invalidate (10). Characteristic2 removes this
detector (-1=1); no assertion for that changed coefficient field is made.

The result is a computed nontrivial image of the actual higher-Chow class,
not a full decomposition of CH^2(M3,1). In particular, although its detector
has order two, its EXACT order is still uncomputed. No rational vanishing,
filler of twice Z, higher-q cell theorem, coherent higher-cell map, or
resolution of native Work2's157 seams is claimed.

The natural successor is to compute the complete class and, if justified,
change the edge lifts by explicitly measured closed cycles or construct an
even-multiple/rational filler with proper cube faces. A constant change of
an edge function is not automatically harmless at chain level: it changes
the graph lift while preserving endpoints and may change this obstruction.
The strict integral extension of the SPECIFIED Theory290 edge lifts is now
a proved dead end at the first actual two-cell, not a global ban on all
geometric Work2 realizations.

Exact finite evidence is `apoly/theory291_work2.py`, its matching test file,
and `theory291-work2.json`. The geometric arguments and reciprocity supply
the boundary-invariance authority. The root-owned fresh halo, corpus and
trajectory lanes and independent skeptical review remain the admission
boundary; this advisory packet changes no global atlas or grammar files.
