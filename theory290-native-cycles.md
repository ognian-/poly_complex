# Theory290 — native factor cycles and a geometric Work2 edge witness

Advisory receiver-local proofs, baseline
`f54ddfebdbcc52645b670939c9494a1799220f86`; `automatic_promotions=0`.
The design is `theory290-hodge-design.md`. Root froze the new blind packet
before releasing read-only corpus use. No global records are changed here.

There are two positive constructions: actual codimension-two cycles on the
literal split octic, with varied factor degrees and all complementary-factor
syzygies controlled; and an integral cubical rational-equivalence witness
for every zero-swap edge of the actual odd-q, m=1 stable-tree Work2 receiver.
The first construction has an exact symmetry obstruction in the inherited
e-sector. Neither construction algebraizes the excluded nearby plane W.

## 1. A regular-sequence constructor, not merely a polynomial label

Let S=C[x0,...,x5], let F be homogeneous of degree8 with X=V(F) smooth,
and suppose homogeneous f1,f2,f3 of degrees d1,d2,d3 form a regular
sequence, with 1<=di<=7 and

    F=f1*g1+f2*g2+f3*g3,  deg(gi)=8-di.             (1)

Then Z=V(f1,f2,f3) in P5 is a pure surface contained in X, and its
fundamental cycle is an actual integral codimension-two cycle on X.
Its degree is d1*d2*d3, with scheme multiplicities retained.

Proof. The homogeneous regular sequence gives a Cohen–Macaulay quotient
of Krull dimension3 and Hilbert series
`prod(1-t^di)/(1-t)^6`; the leading projective degree is the indicated
product. Equation (1) gives containment scheme-theoretically. At a point
of Z, `dF=sum gi dfi`. All gi cannot vanish there because X is smooth.
Locally one gi is a unit, so its fi is eliminated on X and the other two
generate the ideal of Z as a regular codimension-two immersion. Smoothness
or reducedness of Z itself is not required for its fundamental cycle.

The regular-sequence condition is essential. Merely presenting three
homogeneous equations, or matching a Jacobian-ring vector, does not supply
this surface or its multiplicities. This theorem constructs classes; it
does not assert they exhaust rational Hodge classes.

For fixed fi, ALL changes of complementary factors preserving (1) are

    gi' - gi = sum_j hij fj,   hij=-hji,
    deg(hij)=8-di-dj.                               (2)

Negative degree forces hij=0. To prove the assertion directly, write a
relation f1*a1+f2*a2+f3*a3=0. Modulo (f1,f2), the non-zero-divisor f3
forces a3=b1*f1+b2*f2. The remaining relation is
`f1(a1+b1*f3)+f2(a2+b2*f3)=0`. Modulo f1, regularity of f2 gives
`a2+b2*f3=c*f1`; then `a1+b1*f3=-c*f2`, since f1 is a
non-zero-divisor. Take h12=-c,h13=-b1,h23=-b2 and their negatives.
Homogeneous components give the required degrees. This proves (2),
including completeness, rather than checking a sample syzygy dimension.

Generator changes also must retain the native ideal. For example, when
deg(h)=di-dj>=0, replace `fi` by `fi+h*fj` and `gj` by `gj-h*gi`.
The other factors stay fixed. This is an invertible triangular change,
preserves (1), the ideal, and the regular sequence. It is a new
presentation of the SAME cycle, not a new algebraic class.

## 2. Varied degrees on the actual octic and their exact limitation

Use literally

    F_T=(x0^8+x1^8+T*x0^4*x1^4)
       +(x3^8+x4^8-T*x3^4*x4^4)-(x2^8+x5^8).       (3)

For T^2!=4 every binary block has eight distinct projective roots.
For each block choose any nonempty proper subset Ai of its roots, of
size di in {1,...,7}. Take fi to be the product of its corresponding
linear factors, and gi the product of the complementary factors,
including the minus sign in the third block. Then (1) holds for all
343 degree triples, over C or over the splitting-field cover of the
parameter line. The factors are monic in three disjoint variables.
Successive quotients are free over the still unused polynomial variables,
so each next monic factor is a non-zero-divisor: this is a regular
sequence, not a genericity assumption.

The scheme Z is reduced and is precisely the union of d1*d2*d3 planes
obtained by independently choosing one root from each Ai. One proof of
reducedness is to inject each binary quotient into the product of its
distinct linear-factor quotients, then tensor these injections over C.
The resulting target is a product of polynomial domains. Thus the
fundamental cycle is the sum of those actual planes with multiplicity1.
At T=0 the exact companion uses r^8=-1 and degrees (1,2,4):

    f_d=u^d-r^d*v^d,
    g_d=sum_(j=0)^(8/d-1) r^(dj) u^(8-d-dj) v^(dj).

Their product is u^8+v^8. The third complement is negated. This finite
fixture checks factorization, a nonzero degree-five Koszul syzygy, and
a degree-one triangular generator change; the general degree theorem
above does not depend on restricting d to divisors of8.

Rational signed assembly means `sum a_n[Z_n]`, a_n in Q, retaining the
actual supports and multiplicities. Its class is in CH^2(X)_Q. A negative
coefficient is not effective, and degree zero is not homological zero.
The cycles here are geometric C-cycles with rational coefficients; no
descent of a chosen root subset to Q(T) is asserted. Galois orbit sums
give descent when needed. In a varying family the chosen roots require
a finite étale splitting cover away from T=±2.

For a concrete nonzero degree-zero example, choose two planes P,P' from
this family with different roots in the first TWO blocks and the same
root in the third. They intersect at one point. The tangent of the
third binary block is fixed by the nonzero derivative there; the other
two blocks give four tangent directions to X, and the two distinct root
lines in each block span them. Thus P and P' meet transversely and
`[P].[P']=1`. The normal sequence of a plane in a smooth degree-eight
fourfold gives

    c(N_(P/X))=(1+H)^3/(1+8H),  integral_P c2=43.

Indeed the normal bundle sequence is
`0 -> N_(P/X) -> O_P(1)^3 -> O_P(8) -> 0`; its last map is surjective
by smoothness. Therefore `([P]-[P'])^2=43+43-2=84`, proving a nonzero
primitive algebraic cohomology class. Its hyperplane degree is zero.

But EVERY separated-factor cycle in this construction has ZERO projection
to the inherited e-sector. In its original order (B,D,Q,H), let

    G={2(Q+H)-B-D=0 mod8},  tau=(0,0,2,0),
    e=(1-tau)*avg_G/2,  eta=(0,0,1,1).

The automorphism eta scales (x2,x5) simultaneously by zeta8. Every chosen
third-block homogeneous factor, and hence every Z, is invariant under eta.
Moreover eta-tau=(0,0,7,1) belongs to G. On G-invariants eta therefore
acts as tau, and so `e[Z]=(1-eta)avg_G[Z]/2=0`. This holds in the
rational Chow group as well as cohomology, for signed assemblies and
ideal-preserving syzygy/generator changes. It does NOT say all algebraic
cycles on X are e-trivial. To reopen this constructor frontier one needs
an actual F=sum fi gi decomposition with regular factors mixing the
third block, or another native cycle not fixed by this eta; checking
rank or changing presentation without changing the ideal cannot suffice.

## 3. Native Work2 zero-swap curves on quiver moduli

Take q=2n+1>=3 and the actual m=1 quiver K_(2,q), with two sources and
q sinks, dimension vector all ones, arrows A_j from source1 and B_j
from source2. Use canonical King stability
`theta=(q,q,-2,...,-2)` and the convention theta(subrepresentation)<0.
The dimension vector is coprime: a proper subset has theta=0 only if it
has both sources and all sinks, or neither and no sinks. The projective
smooth quotient M_q has dimension N=q-1. Source context is pinned below.

The inherited Theory158 stable word has one 0, n pluses and n minuses:
`+` means A_j=0,B_j=1; `-` means A_j=1,B_j=0; `0` means both1.
This is the literal stable-tree representative, not a point chosen only
because CH^N has dimension1. A native Work2 edge swaps its zero at j
with a sign at k, leaving all other entries fixed.

Suppose first that the swapped sign is plus. Hold all outside arrows
at their tree values and put

    B_j=B_k=1,  A_j=U, A_k=V,  [U:V] in P1.        (4)

For a minus sign instead put

    A_j=A_k=1,  B_j=U, B_k=V.                      (5)

Every member is stable. Each sink has a nonzero incoming arrow. With
one source in a subrepresentation, closure forces inclusion of all its
nonzero neighbors, at least n+1 sinks, so theta<=q-2(n+1)=-1. With no
sources any nonempty subset has negative theta. With both sources all
sinks are forced, giving only the full representation. This verifies
stability directly for the entire curve, including its endpoints.

These formulas define a morphism P1 -> M_q, despite being expressed
using homogeneous U,V: multiplying both by a scalar is compensated by
the source gauge and the gauges of outside sinks supported only at that
source. More explicitly, on U!=0 normalize the original spanning-tree
arrows to1; the sole remaining variable is V/U. On V!=0 normalize the
swapped tree instead, obtaining U/V. A spanning-tree gauge has no
stabilizer beyond the global scalar, and all off-tree arrows are free
coordinates. Each displayed chart is an affine line cut out by setting
the other off-tree arrows to0 in that actual quotient chart. The two
lines glue by inversion. The morphism is therefore a closed embedded
P1, the closure of the one-dimensional torus orbit. Properness plus
these explicit affine charts also rules out a degree-multiple cover.

The invariant primitive character is

    lambda=A_j*B_k/(B_j*A_k)=U/V  in case (4),
    lambda=B_j*A_k/(A_j*B_k)=U/V  in case (5).      (6)

Its four exponents are ±1; source and sink gauge weights cancel.
Let p_old=[1:0] and p_new=[0:1]. Then

    div_C(lambda)=[p_new]-[p_old]                  (7)

with multiplicities exactly1. Hence (C,lambda) is a genuine integral
rational equivalence between the two native fixed points.

There is also an explicit cubical cycle witness. Put square=P1\{1},
take the graph of lambda in C x P1, and restrict it to M_q x square.
This is a closed integral dimension-one subvariety of M_q x square,
thus a member `Gamma_e in z^N(M_q,1)`. It meets the two faces0,infinity
properly, simply, and only at the specified points. For the convention
`partial=face0-faceInfinity`, equation (7) is exactly

    partial Gamma_e=[p_new]-[p_old].              (8)

Use the inverse character if the inherited edge orientation is reversed.
In particular Theory158's ordering `min(vertex):-1,max(vertex):+1`
is realized by the same construction starting at the minimum endpoint.
Thus its C1->C0 edge map now lifts to actual cubical cycle chains over Z.
The companion compares every edge with the inherited active-cell list
for q=3,5,7 and independently checks King stability by enumerating all
subrepresentations: (vertices,edges)=(6,6),(30,60),(140,420).

This is not a nonzero class in CH^N(M_q,1): a single graph has nonzero
boundary. Nor is a higher-dimensional Work2 chain map constructed. For
a two-cell, its signed sum of these actual graph edges is closed, because
its vertex boundary cancels. Its class in CH^N(M_q,1) is now a precisely
typed obstruction to finding an admissible two-cube filler. No vanishing
of that class, coherence of fillers, or solution of the native157-seam
frontier is claimed. This is a native geometric advance beyond equality
of top Chow labels, without retracting the earlier bare-Chow no-go.

## 4. Sources, first origin, verification, and residuals

The root-subset cycle theorem, complete syzygy proof, eta obstruction,
explicit curve charts and cubical graphs were derived internally from
the inherited receivers after the design freeze. They are applications
of regular-sequence and divisor mathematics, not claims of new general
theories. The quiver source supplies the actual moduli/stability/point
receiver, not our edge graph or its higher-cell extension.

Read-only source `../poly-assist/sources/arxiv/2609.13599v1/source.tar`
SHA256 `291714c394e1201c1f6e363221bf17fca4378e1cc6a41a369ebe1290c07270d4`;
archive member `main.tex` SHA256
`47fe3f47dd5f0625dc96ccd462e24dceec69698803e0d01458d03edef3d54195`.
Exact passages: lines74–83 define stability and the smooth projective
coprime quotient; 145–150 define canonical theta; 188–238 give the toric
action, normalized stable-tree representative and its point class;
314–365 specify K_(2,q)^m and classify its stable trees. All were read
from archive stdout; the mirror was not extracted into, rewritten, or
managed. The source works with rational Chow groups; our integral edge
boundary follows directly from the primitive coordinate divisor, not
from promoting that rational source normalization.

The exact companion is `apoly/theory290_hodge.py`; tests are
`tests/test_theory290_hodge.py`. Hostiles reject even-q, nonedges, the
invalid [0:0] projective parameter, an unstable support, and replacement
of lambda by lambda^2 (which doubles the boundary). The finite cyclotomic
fixture correctly rejects unsupported d=3 even though the geometric
root-subset theorem handles that degree. A zero signed degree is never
used as a vanishing test. No unchecked genericity, source proximity,
or benchmark agreement is a promotion rule.

Strongest successor: construct mixing-factor cycles escaping eta;
evaluate actual two-cell graph classes in higher Chow and produce native
fillers if they vanish. Separately retain the full connection and the
septic E11 audit in `theory290-hodge.md`. The recurring blind/corpus/policy
lanes are integrated by root; this bounded packet provides their exact
local evidence and no global atlas mutations.
