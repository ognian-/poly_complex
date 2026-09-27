# Theory293 — actual fourth AW–Whitney comparison and a real zero-set client

Advisory receiver-local construction at baseline
`1b1ef28e29de58fc6d965c86274361dd31107352`; automatic_promotions=0.
The fresh four-client blind packet was frozen before the successor seed or
sources were read. Coefficients are Q; local dimensions are one and two;
comparison arity and tensor-word length are bounded by four.

## 1. Keep the lower comparison, solve the actual fourth equation

The frozen Theory292 f1=id, f2 and f3 are reused without modification. Let
B^W be the actual transferred Whitney coderivation and B^A the strict AW
coderivation. We retain |sa|=|a|-1, b1=-d and
b2(sa,sb)=(-1)^|a| s product(a,b). An f_n has shifted degree zero and ordinary
output degree sum|a_i|-n+1. The fourth equation is the length-one projection
of B^A F=F B^W:

    b1 f4 - f4 B1
      = sum_(k=2..4,j) (-1)^(sum_(i<j)(|a_i|-1))
          f_(5-k)(...,b_k^W(...),...)
        - sum_(i=1..3) b2^A(f_i(...),f_(4-i)(...)).

Set the higher output at vertices to zero. On a triangle prescribe every
edge by restriction to the actual interval f4, not by fitting a trace. Only
top-face coefficients remain unknown. On a d-simplex the unknowns are basis
quadruples of total ordinary degree d+3; rows have degree d+2. The exact
linear system is

    sum_j (-1)^(sum_(i<j)(|a_i|-1)) f4(...,d a_j,...)
        = R4(args)+d f4_boundary(args).

The interval system has 1 unknown, 8 equations and rank1. The triangle has
216 unknowns, 459 equations and rank161. Lexicographic rational elimination
sets the remaining 55 coefficients to zero. This is a declared choice,
not uniqueness or canonical naturality under arbitrary vertex permutations.
There is no polynomial truncation or change of contraction.

The resulting interval table has just

    f4(u,u,u,u)=u/24.

The triangle table has 130 nonzero entries, all retained in
`theory293-coherence.json`. Every homogeneous basis quadruple is checked
against the complete equation, including rows not used in the solve. There
are 162 directed interval and 4802 directed triangle morphism equations
(forward and reverse counted separately). Multilinearity makes these finite
checks proofs of the identities on all rational cochains in the stated
receivers, not evidence by random sampling.

## 2. Actual inverse, face laws and the length-four bar

For every ordered composition of n, assemble the coalgebra Taylor maps by
applying components to consecutive blocks. The inverse recursion is

    g1=id,
    g_n=-f_n-sum_(2<=k<n, n1+...+nk=n) f_k(g_n1,...,g_nk).

No extra tensor sign occurs: every component has shifted degree zero.
The old g2 and g3 are retained; on the interval g4(u,u,u,u)=-u/4. The
triangle has 144 nonzero g4 entries. Both FG=id and GF=id have 4964 exact
directed arity-four checks. The reverse morphism equation uses the genuine
Whitney b3 and b4 terms. It is not a binary-only inverse test.

All 14406 directed restrictions from triangle basis quadruples to its three
increasing edges commute with f4 and g4. Vertex laws hold because higher
degree-zero outputs vanish; 2960 directed strict-unit equations are also
checked. Thus the maps glue on the actual two-interval and two-triangle
fixtures. Facet restrictions are jointly injective, so every global
morphism/inverse residual vanishes after restricting to each facet and
hence vanishes globally. The gluer rejects unequal shared-face values.

On the noncounital tensor coalgebra sum_(r=1..4)(sC)^tensor r, B inserts the
actual b_k with shifted prefix signs, while F and G sum ordered partitions.
On all interval and triangle basis words, 5840 directed chain-map equations,
5840 inverse equations and 5840 differential-square equations vanish.
Ordered partitions also intertwine deconcatenation: cutting an output word
is equivalent to cutting between two consecutive input blocks. Thus this
is an actual finite-length differential coalgebra isomorphism.

The earlier hostile is repaired, not erased: setting f4=0 while retaining
the lower components leaves u/24 on (e0,u,u,u). At the NEXT bound, keeping
the now constructed f1,...,f4 but putting f5=0 leaves u/120 on
(e0,u,u,u,u). The complete lower-component calculation is in
`zero_fifth_extension_residual` and `theory293-coherence-boundaries.json`.
No f5 or all-arity extension is constructed here.

## 3. An actual polynomial-zero-set client, at the correct authority

Take the real algebraic set X={(x,y) in R²:x²+y²=1}. Let K be the boundary
of the triangle with labelled vertices v0=(1,0), v1=(0,1), v2=(-1,-1),
and increasing facets [0,1],[0,2],[1,2]. Map its boundary by

    rho(p)=p/sqrt(p.p).

The origin is strictly inside the triangle since (v0+v1+v2)/3=0. Convexity
then makes every ray from the origin meet the boundary exactly once;
rho is a continuous bijection from compact |K| to Hausdorff X, hence a
homeomorphism. It is not a rational algebraic isomorphism. In edge parameter
t the squared norms are respectively

    2(t-1/2)^2+1/2, 5(t-2/5)^2+1/5, 5(t-2/5)^2+1/5.

They are positive, so every displayed chart is defined, maps to the literal
zero set, and agrees at shared vertices. This is a specified triangulation,
not a claim that cochain dimensions identify an arbitrary geometric space.

The native cochain ranks are (3,3). Edgewise f and g glue by the proved
vertex laws. Because the local maps are the same actual interval maps, their
global equations follow by jointly injective edge restrictions. On four
one-cochains with values (1,1,1), f4 gives (1/24,1/24,1/24) and g4 gives
(-1/4,-1/4,-1/4). The callable `circle_service` binds this literal receiver.

What the client accepts is an arity-four comparison on Q-valued simplicial
cochains transported by this topological triangulation. It does not accept
a scheme morphism, a cycle-class map, a smooth de Rham comparison, a complete
bar construction or any standing benchmark's native target. Orientation is
the declared increasing-vertex orientation; the fundamental edge cycle is
[0,1]-[0,2]+[1,2].

## 4. ETP, sources, validation and residuals

The complete pinned ETP manifest is unchanged, SHA256
`c3203a1ac5115b04b3e5fa8a55912a23992a3fe8dd62f812e2eaf4cf7ab4f48a`.
The necessary strict-operation separation is checked again for this new
comparison: AW satisfies E4512 by exact coordinate-polynomial normalization
on the actual two-triangle cochains, while the Whitney associator on
(e0,e0,u) is u/4. No higher comparison transports that strict magma law.
The Q-vector carrier is an infinite set despite finite dimension; finite
magma casts are rejected. Operation arity, bar length and simplex dimension
are distinct. No ETP table edge is added or relabelled.

[Cheng–Getzler Definition3](https://arxiv.org/html/math/0610912v2) supplies
the ordered-partition morphism convention; the specific coefficients,
linear solves, inverse and real-circle receiver are local constructions.
The corpus packet preserves the additional full-colax/augmentation guards
from the link-bar source and Krishnan's separate local-order theory.

`apoly/theory293_coherence.py` implements the construction and bounded
services. `tests/test_theory293_coherence.py` contains the full-basis audit,
independent scalar inverse, unchanged lower components, dense inputs,
shared-face rejection, ETP interpretation guards, next-bound hostile and
literal-circle checks. The results are exact finite certificates plus the
displayed arguments, not Lean proofs. Remaining debt is f5 and subsequent
components, arbitrary-dimensional/fully natural comparison, augmentation
and full colax realization, and each benchmark's native geometric adapter.
