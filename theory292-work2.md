# Theory292 — exact native hexagon torsion, and honest cubical-chain attempts

Advisory receiver-local proof, baseline `396544ed7a16d16c1f3ea611f6314e70f5ce98fa`.
Root alone adjudicates; `automatic_promotions=0`. The literal q=3 native
chain Z and its six signs are those of `theory291-work2.md`, pinned by
`theory292-baseline.json`. We work over C for the new exact-order statement.

**Result.** The ORIGINAL integral chain has exact order two in CH^2(M3,1).
Its class is the decomposable class `(-K_M3) tensor (-1)`. This uses a
pinned smooth-complex Gersten/higher-Chow comparison, not the false inference
that a detector of order two determines the order. Two explicit admissible
cubical-chain constructions below retain all faces and residuals. Neither
is advertised as an explicit filler of 2Z; the comparison proves existence
of a filler, while that effective native chain remains unconstructed.

## 1. Actual quotient charts and the native six boundary curves

Use the actual stable all-one K_(2,3) moduli, not an observer closure. Each
stable word has one zero, one plus and one minus. Its four tree arrows can
all be gauged to1, uniquely modulo the ineffective common scalar, because
the underlying support is a spanning tree. Put a in the missing A arrow
(the plus location), b in the missing B arrow (the minus location). This
gives an A^2 chart: every specialization contains the stable tree and hence
is stable, since adding arrows cannot create a new subrepresentation.
Conversely every stable support contains one of these six trees. One can
check this directly: every sink has an incoming arrow and each source has
at least two outgoing arrows; with four arrows the two degree-two source
stars meet at one sink, giving exactly such a tree; with five or six arrows
one can delete arrows to obtain such a tree. These charts cover M3.

The quotient coordinates are the actual blowdown of Theory291,
`[x:y:z]=[A0*B1*B2:B0*A1*B2:B0*B1*A2]`. For example word(0,+,-) gives

    A=(1,a,1), B=(1,1,b), [x:y:z]=[b:a*b:1],
    u=x/z=b, v=y/z=a*b.                              (1)

The six charts are exactly the two standard blowup charts at each of the
three coordinate points of P2. Their changes on the dense torus are the
same character changes (each exponent matrix has determinant +/-1);
therefore they glue to the ACTUAL identification
`M3 = Bl_{[1:0:0],[0:1:0],[0:0:1]} P2`. This is obtained from native stable
charts, not inferred merely from a hexagonal fan or a birational map.
In particular M3 is smooth. Denote strict coordinate lines by D_x,D_y,D_z
and exceptional curves by E_x,E_y,E_z. The divisorial valuations of (u,v)
are respectively

    D_x:(1,0), D_y:(0,1), D_z:(-1,-1),
    E_x:(-1,0), E_y:(0,-1), E_z:(1,1).                (2)

## 2. The entire tame vector, not only its image under one detector

Take the tame convention `T_D{u,v}=(-1)^(mn) u^n/v^m`, where
m=ord_D(u), n=ord_D(v), followed by restriction. The native signs and
primitive parameter lambda=t give this complete calculation:

| Native edge | Curve | Incidence | Signed edge function | Tame symbol |
|---|---|---:|---|---|
| 02 | E_z | +1 | t=x/y | -t |
| 05 | D_y | -1 | t^-1=x/z | t^-1 |
| 13 | D_z | +1 | t=y/x | -t |
| 14 | E_y | -1 | t^-1=z/x | t^-1 |
| 24 | D_x | +1 | t=z/y | t |
| 35 | E_x | +1 | t=y/z | t |

At exceptional curves the displayed ratios mean their regular directional
coordinates in the blowup, not undefined ratios at the blown-down point.
For instance at E_z use `(u,v)=(t*e,e)`, giving tame `-t`.
These are exactly the original cross-ratio parameters: inserting the native
edge representatives and varying its missing common arrow transversely
produces these ratios. Away from the six divisors both u,v are units, so
there are NO other tame terms. In the divisor-function group this proves

    T{u,v} = Z + (E_z,-1) + (D_z,-1).                (3)

Here Z is written in the usual divisor-function notation; negative edge
coefficients mean inverse functions, and the literal graph cycles map to
these functions. Formula(3) retains the multiplicative tame signs that
would be lost by a logarithmic or rationalized calculation.

## 3. Source boundary and the exact order theorem

After the campaign's blind packet was frozen, the following primary source
was read from the read-only mirror:

- Ken Sato, *Higher Chow cycles on a family of Kummer surfaces*,
  arXiv:2211.16109v4, preliminaries subsection “Higher Chow cycles of type
  (2,1)”, proposition `gerstenprop` and equation `intersectionproduct`,
  source lines251--281. Its stated domain is a smooth variety over C,
  not just the later Kummer examples.
- Exact local file: `../poly-assist/sources/arxiv/2211.16109v4/source/240410_Higher_Chow_cycles_on_a_family_of_Kummer_surfaces.tex`.
  SHA256 `e963af4c761611b53c1c1f0cc1c78d544eef83bb9b0ef17b022f1b6424a8ab0b`.
  Metadata SHA256 `5c36034f283b31a4c013d19c8ddd202de739cd7b797dc783df9152fa0f3301fe`;
  archive SHA256 `c52f6bc99f88ed7e8e0bcca880fd5791936a6ba9c360119790e98905bff642a3`.

The source states that CH^2(X,1) is the middle homology of
`K2^M(C(X))-> direct_sum_D C(D)^* -> direct_sum_p Z`, with tame symbol and
divisor maps. It also states that `[D] tensor a` maps to `(D,a)` under the
decomposable intersection product. These comparison facts are source-scoped
authority, not newly proved by symbolic tests. Their hypotheses are checked
here by the native smooth charts in section1. No source claim about this
specific quiver moduli or its hexagon is imported.

Applying the comparison to the receiver-local equation(3) gives

    [Z]=[(D_z,-1)+(E_z,-1)]
       =([D_z]+[E_z]) tensor (-1).                   (4)

The minus sign from moving the tame boundary is immaterial because
`(-1)^-1=-1`. Thus 2[Z]=0. If H is the pulled-back line class, the divisor
in(4) is H-E_x-E_y+E_z. Its difference from
`-K_M3=3H-E_x-E_y-E_z` is `2(H-E_z)`, whose tensor with -1 is zero.
This proves the stated anticanonical formula. It needs no injectivity or
surjectivity assertion for the full decomposable-product map.

Finally the actual generic-line detector of Theory291 takes Z to -1 in
C(a,b,c)^*, so [Z] is not zero. Combining this LOWER bound with the NEW
upper bound from(3)--(4) proves exact order2. In particular its rational
class vanishes. This is stronger than the inherited detector result, but
restricted to the coefficient scope justified by the read comparison.
Existence of some admissible integral two-chain filling 2Z follows from
the definition of zero homology class; no formula for that chain follows
from writing the inadmissible graph `(u,v)`.

## 4. A sharp failure of the obvious native filling ansatz

The closure of the graph `(u,v):M3-->square^2` has an entire E_z at the
corner(0,0), and an entire D_z at(infinity,infinity). Both curves remain
inside the cube. A codimension2 cycle in M3 x square^2 has dimension2;
its double faces must have dimension at most0, so this graph is NOT an
admissible two-chain. It is not rescued by doubling its coefficient.

More generally take ANY two nonconstant torus monomials
`f=c*u^a*v^b`, `g=d*u^r*v^s` with nonzero constants and integral exponents.
For every ray v in(2), a cube corner contains the whole corresponding
divisor whenever both pairings `<(a,b),v>` and `<(r,s),v>` are nonzero.
The fan has three distinct unoriented ray directions. A nonzero character
can vanish on only one such direction. Two characters cannot cover all
three directions by their zero lines. Hence EVERY such monomial pair has
an excess corner and fails admissibility. This covers all primitive or
nonprimitive exponents, all unimodular character changes, and squared
characters. Finite enumeration in the companion is only a check of the
unbounded written argument. It does not exclude moved rational-function
graphs, sums with genuinely different supports, or the abstractly known
filler of 2Z.

## 5. An actual admissible native surface chain with explicit residuals

Choose distinct nonzero c,d in C, for example c=1,d=-1, and let Y_cd be the
closure of the graph, restricted to square^2,

    f=u=x/z,
    g=(u+v+c)/(u+v+d)=(x+y+c*z)/(x+y+d*z).            (5)

Take the unique irreducible closure dominating M3, not every component of
unsaturated graph equations. Put L_c={x+y+c*z=0}, L_d={x+y+d*z=0} (their
strict transforms), and P=[1:-1:0], which is not a blown-up coordinate
point. Both lines avoid all three coordinate points. The COMPLETE faces
with their divisor multiplicities are

    face_1^0 Y = Gamma_Dx((v+c)/(v+d)) + E_z x [c/d],
    face_1^infty Y = P x square,
    face_2^0 Y = Gamma_Lc(u),
    face_2^infty Y = Gamma_Ld(u).                     (6)

The first-infinity component has multiplicity1 and is degenerate in the
normalized complex. The generic D_z and E_x contributions there have
g=1 and are excluded from the cube. To see the apparently missing P term,
use local w=x+y,z at P: `g=(w+c*z)/(w+d*z)`. Blowing up w=z=0 and writing
w=a*z leaves `g=(a+c)/(a+d)` and f=infinity on the exceptional P1; its
projection to M3 is the fixed P, precisely `P x square`. At E_z use the
native chart(1), giving f=b and g=(b+ab+c)/(b+ab+d), so g=c/d on b=0.
All other assertions in(6) are simple divisor restrictions, with order1.

Admissibility: f and g have no common zero/pole divisorial component.
The only graph indeterminacy beyond the already resolved native blowups
is P. Single faces have dimension1 because the graph is an irreducible
surface not contained in a face. A double face projects into finite
intersections of the distinct zero/pole divisors or into the finite
indeterminacy set; fixing both cube coordinates leaves at most one point
over each base point. Hence every double face has dimension<=0. The actual
boundary, with `partial=face_1^0-face_1^infty-face_2^0+face_2^infty`, is

    partial Y_cd = Gamma_Dx((v+c)/(v+d)) + E_z x [c/d]
                         -Gamma_Lc(u)+Gamma_Ld(u)     (7)

in the normalized complex. This is a genuine native two-chain with all
faces checked. The auxiliary-line graphs and exceptional constant cycle
are retained residuals, not silently discarded to manufacture Z or 2Z.

## 6. An explicit chain comparing squared edge lifts with twice Z

For each ACTUAL edge inclusion i_e:P1->M3 and its primitive parameter
lambda, take the irreducible closure of

    (lambda,t) |-> (i_e(lambda), t,
                       (t-lambda)^2/((t-lambda^2)*(t-1)))           (8)

in M3 x square^2. It is a dimension2 codimension2 cycle, supported over
the actual edge, not a graph of a function from the whole M3. In homogeneous
coordinates lambda=[L:M],t=[T:U], the second coordinate is the ratio

    N=(T*M-U*L)^2,
    D=(T*M^2-U*L^2)*(T-U).                         (9)

At t=0 and t=infinity these have the same generic value, so that coordinate
is1 and deleted except at the respective edge endpoint. The full face list
is

    face_1^0 M_e = 2*i_e(0) x square,
    face_1^infty M_e = 2*i_e(infinity) x square,
    face_2^0 M_e = 2*Gamma_lambda,
    face_2^infty M_e = Gamma_(lambda^2).             (10)

Indeed N has the double diagonal and D has the graph t=lambda^2 together
with t=1, which is deleted. At t=0 the graph equation has factor L^2(1-y)
and at infinity factor M^2(1-y), proving the endpoint multiplicities2.
The first two components are degenerate. Single faces have dimension1;
the double faces occur only over the two edge endpoints, hence have
dimension0. This proves admissibility of (8), not just a formal identity
of functions. Therefore

    partial M_e=Gamma_(lambda^2)-2*Gamma_lambda,
    partial sum_e incidence(e) M_e = Z_squared_characters - 2Z.    (11)

This gives the previously missing explicit comparison between modified
nonprimitive edge lifts and the even multiple. It does NOT fill either
term by itself. Rationalization, the replacement of lambda by lambda^2,
and a constant modification are distinct operations throughout.

## 7. Evidence and precise remaining debt

`apoly/theory292_work2.py` reconstructs all six quotient charts, verifies
all13 stable supports are covered, calculates the complete tame vector,
checks 576 bounded monomial-pair hostiles and the exact formulas in(5),(9).
`tests/test_theory292_work2.py` checks native/source/parameter guards and
retains the no-explicit-filler flags. Its receipt is `theory292-work2.json`.
Written dimension and divisor arguments supply admissibility authority;
the source comparison supplies the stated exact-order theorem.

Remaining debt: an explicit integral formula with boundary exactly2Z,
effective modified primitive lifts extending across this cell, higher q
cells, coherent higher-cell maps, and all157 native Work2 seams. The
original integral primitive lift still cannot extend across this cell,
because Z itself remains nonzero. Reopen the failed ansatz with nonmonomial
moving data, auxiliary-support cancellation, or an explicit chain-level
Gersten comparison, not with a vanished detector alone.
