# Theory294 — actual fifth comparison and a triangulated real sphere

Advisory receiver-local construction at baseline
`096b55280bbcbda2765acd6cb04b03d8f07b446e`; main adjudication is required and
`automatic_promotions=0`. Coefficients are Q; local simplex dimensions are one
and two; comparison arity and tensor-word length are bounded by five.
The frozen f1,...,f4 and their inverses are retained literally.

## 1. Solve the fifth equation on the actual interval and triangle

Use the inherited transferred Whitney coderivation B^W and strict AW
coderivation B^A, with |sa|=|a|-1, b1=-d and
b2(sa,sb)=(-1)^|a| s product(a,b). The higher comparison f_n has shifted
degree zero and ordinary output degree sum|a_i|-n+1. The length-one part of
B^A F=F B^W at arity five is

    b1 f5 - f5 B1
      = sum_(k=2..5,j) (-1)^(sum_(i<j)(|a_i|-1))
          f_(6-k)(...,b_k^W(...),...)
        - sum_(i=1..4) b2^A(f_i(...),f_(5-i)(...)).          (1)

Every term on the right is already defined on the same native cochains.
Set higher outputs at vertices to zero. On each triangle edge prescribe
the restriction to be the actual interval f5. Thus only top-dimensional
coefficients are unknown. On a d-simplex these unknowns correspond to
basis quintuples with total ordinary degree d+4; equation rows have total
degree d+3. The rational system is

    sum_j (-1)^(sum_(i<j)(|a_i|-1)) f5(...,d a_j,...)
        = R5(args)+d f5_boundary(args).                    (2)

The interval system has one variable, ten rows and rank one. The triangle
system has 1305 variables, 2673 rows and rank946. Lexicographic rational
elimination sets its359 free coefficients to zero; this is an explicit
choice, not a claim of uniqueness or naturality under arbitrary vertex
permutations. No lower component or Dupont contraction was changed.

On the interval the only nonzero basis entry is

    f5(u,u,u,u,u)=u/120.                                    (3)

The complete triangle table has691 nonzero entries. After solving, the
checker verifies the complete equation on all243 interval and16807 triangle
basis quintuples, including degrees and rows outside the solve. By
multilinearity, these exact checks establish (1) for every rational cochain
quintuple in these receivers, not merely sampled inputs.

## 2. Inverse, faces, units and finite differential coalgebra

For each ordered composition n=n1+...+nk, assemble the coalgebra Taylor
components by applying f to consecutive blocks. Its inverse recursion is

    g1=id,
    g_n=-f_n-sum_(2<=k<n,n1+...+nk=n) f_k(g_n1,...,g_nk).   (4)

All shifted Taylor components have degree zero, so (4) has no extra tensor
Koszul sign. The old g1,...,g4 are unchanged. The new interval value is
g5(u,u,u,u,u)=u/5; independently, the scalar degree-five compositions of
exp(t)-1 and log(1+t) both give zero. The triangle inverse table has788
nonzero entries. The complete forward and reverse morphism equations use
the genuine Whitney b3,b4,b5 terms; neither direction is binary-only.

There are34100 directed fifth morphism equations and34100 directed inverse
equations. All100842 directed restrictions of triangle basis quintuples to
its three increasing edges commute with f5 and g5. Vertex restrictions hold
because degree-zero higher outputs vanish. All24820 directed strict-unit
tests vanish. Consequently the maps glue on any specified finite ordered
complex whose maximal simplices are intervals or triangles: local equations
agree on intersections, and facet restrictions are jointly injective.
The implementation checks and rejects mismatched shared-face values.

On the noncounital tensor coalgebra

    direct_sum_(r=1..5) (sC)^tensor r,

B inserts the inherited b_k with the shifted prefix sign, while F and G
sum over ordered partitions. Every interval/triangle basis word of every
length1,...,5 is tested, in both directions. There are39940 checks EACH of
the chain-map equation, inverse equation, differential square and
deconcatenation equation. The latter is also transparent combinatorially:
cutting an output word is the same as cutting between its consecutive input
blocks. This is an actual length-five differential coalgebra isomorphism.
It is not a complete augmented bar or all-arity comparison.

The earlier hostile is repaired but preserved: setting f5=0 with the lower
components fixed leaves u/120 on(e0,u,u,u,u). The NEXT zero extension, with
f1,...,f5 retained and f6=0, leaves

    u/720 on(e0,u,u,u,u,u).                                 (5)

For this specific interval hostile, b6 is evaluated directly from the
inherited untruncated transfer-tree recursion. This does not expose a new
general b6 service, prove every sixth identity, or prove that no nonzero f6
exists. Its role is only to reject the zero extension at the stated bound.

## 3. A second actual real polynomial-zero-set client

Let X={(x,y,z) in R³ : x²+y²+z²=1}. Take the boundary K of the tetrahedron
with vertices

    v0=(1,0,0), v1=(0,1,0), v2=(0,0,1), v3=(-1,-1,-1)

and increasing triangular facets012,013,023,123. The vertices are affinely
independent, with determinant det(v1-v0,v2-v0,v3-v0)=-4, and their sum is0.
Thus the origin is strictly interior. On the whole boundary define

    rho(p)=p/sqrt(p.p).                                     (6)

Each ray from the origin meets the convex tetrahedron boundary exactly
once. Equation(6) is therefore a continuous bijection from compact |K| to
the Hausdorff sphere X, hence a homeomorphism. For an explicit nonvanishing
guard, the four facet equations have normal vectors(1,1,1),(1,1,-3),
(1,-3,1),(-3,1,1) and constant1. Cauchy--Schwarz gives norm²>=1/11
on every facet. The exact chart service accepts nonnegative rational
barycentric weights summing to1 and returns p and p.p, keeping the positive
square-root normalization explicit. On a shared edge the numerator is the
same convex combination of its two vertices, so the charts agree exactly.

The sphere's simplicial Q-cochain ranks are(4,6,4). Only the already covered
two-dimensional triangle maps are used; an ambient R³ embedding is NOT a
three-simplex transfer. The proved edge and vertex laws glue f and g through
arity five. Facetwise equations and joint injectivity give the full global
equations. For five one-cochains with every edge value1, f5 has every edge
value1/120 and g5 has every edge value1/5. Dense unequal rational cochains
are also checked against every facet restriction.

The declared combinatorial fundamental cycle is

    [1,2,3]-[0,2,3]+[0,1,3]-[0,1,2].

Its orientation is transported by(6). Because the displayed affine
determinant is negative, it is opposite the standard outward orientation
for the standard R³ orientation; no orientation switch is silent.

This is a native topological triangulation of an actual real polynomial
zero set and a comparison on its simplicial Q-cochains. It is not a
rational algebraic isomorphism, scheme morphism, cycle-class map, smooth
de Rham comparison or complete geometric bar realization. The sphere
itself is smooth, but the piecewise radial triangulation does not supply
the missing partial-geometric-cochain or transversality adapter.

## 4. Callable interfaces and hostility

`apoly/theory294_coherence.py:service` accepts exactly
`dimension`, `inputs`, `direction`. Dimension is literal1 or2; there are
2..5 homogeneous cochains; each has its exact ordinary degree and correctly
sized rational value list. Direction is `whitney-to-aw` or `aw-to-whitney`.
Coefficients accept exact integer/Fraction/rational-string inputs, reject
booleans and floats, and bound absolute numerator and denominator by10^6.
The resulting `Theory294HigherComparisonCertificate-v1` reports the actual
higher output and independently evaluated full morphism residual. Calling
it on five interval units in degree1 gives1/120 forward and1/5 backward.

`sphere_service` instead accepts exactly `receiver`, `inputs`, `direction`,
with receiver `real-unit-sphere-radial-tetrahedron-v1`. Its degree0,1,2
inputs have ranks4,6,4 and the same coefficient/arity bounds. It returns
`Theory294SphereComparison-v1` with checked facetwise equations and explicit
false fields for strict-magma, algebraic-cycle and full-bar transport.

These are literal native capabilities. An arbitrary polynomial zero set,
generic cochain record, atlas source ID, guessed native tag, or type name
does not bind to either receiver automatically. The parser rejects wrong
dimensions, lengths, coefficients, degree/rank, direction and sphere name.
Tensor-word length6 is rejected even though the separate single hostile
calculation(5) exists.

## 5. Sources, validation and remaining debt

The fresh read-only corpus packet `theory294-corpus.md/.json` retains exact
weak-enrichment, full-bar, transfer-kernel and orthogonal nilspace guards.
None supplied these coefficients or promoted a finite map automatically.
The full pinned ETP manifest remains unchanged:
`c3203a1ac5115b04b3e5fa8a55912a23992a3fe8dd62f812e2eaf4cf7ab4f48a`.
The inherited Whitney associator on(e0,e0,u) remains u/4. A higher comparison
to associative AW does not transfer a strict magma law; the underlying
Q-set is infinite despite finite vector-space dimension. No ETP edge is
added or relabelled.

The complete rational tables and audit counts are in
`theory294-coherence.json`. Seven tests in
`tests/test_theory294_coherence.py` passed in129.433 seconds with the system
Python and absolute repository `PYTHONPATH`. Checks include unchanged lower
maps, complete local equations, inverse, faces, units, bar, deconcatenation,
independent scalar inversion, both zero-extension hostiles, dense triangle
inputs, sphere charts/shared edges and literal-service rejections.

Authority is exact finite certificates plus the displayed mathematical
arguments, not Lean verification. Remaining debt: construct f6 and higher
components, arbitrary simplex dimension and stronger naturality, full
augmentation/colax realization, native geometric cochain comparison, and
every standing benchmark's own receiver. No broad hard gate is discharged.
