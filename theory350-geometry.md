# Theory350 — composable geometric maps and literal integral degree correction

This construction advances the actual quadric cycle/relation compiler of
Theory349 through proper finite maps. It was derived from that receiver before
consuming new mirrored literature. The new ingredient is an explicit singular
three-chain comparing a covering parameterization with an integer multiple of
the canonical fundamental cycle. Equality of homology classes is never used
as a substitute for that chain.

The implementation is [theory350_geometry.py](apoly/theory350_geometry.py).
The [evidence](theory350-geometry-evidence.json) retains actual maps and all
64 positive power pairs with exponents at most eight. The written construction
below works for all positive integer powers; the native receiver deliberately
has a bounded input domain. Exact face checks and independently reconstructed
tests are computational evidence. These arguments are written geometry, not
Lean verification and not a global Hodge benchmark discharge.

## Actual proper maps, homogeneous charts and full integral comparison

Continue with the actual smooth quadric

    Q: x0*x1+x2^2-x3^2=0,
    S([a:b],[c:d])=[2ac:2bd:ad-bc:ad+bc].

The inverse rank-one matrix is

    M=[[x0,x2+x3],[x3-x2,x1]].

For positive integers m,n, define the actual algebraic endomorphism

    f_(m,n)=S o (p_m × p_n) o S^-1,
    p_k([a:b])=[a^k:b^k].

The product pairs never vanish. To produce homogeneous equations directly in
the quadric receiver, use every chart `M_ij != 0`. On that chart the nonzero
column `(M_0j,M_1j)` and nonzero row `(M_i0,M_i1)` give the two projective
factors; raise their respective coordinates to m and n and apply S. Changing
the chart rescales each recovered factor separately, so the outputs agree
as projective points. The six minors between a supplied target point and the
displayed chart output are the actual graph equations on that chart. The
chart outputs are homogeneous of degree m+n but can have basepoints outside
their named chart. They must not be pasted into one ungarded ambient tuple.
For unequal m,n the pullback polarization is O(m,n), whereas an ambient
homogeneous tuple of degree d would have polarization O(d,d).

The map is proper because its source is projective. In the four product
affine charts its ring map is `Z -> z^m, W -> w^n`; the source is free of rank
mn over the target, with basis `z^i*w^j`, `0<=i<m`, `0<=j<n`. Reciprocal
coordinates establish the same assertion near infinity. Thus f is finite
flat of degree mn, with no guessed properness or degree input.

In the complete integral ruling basis of Theory349, L1 varies in the first
factor and L2 varies in the second. Proper pushforward and flat divisor
pullback are respectively

    P=diag(m,n),       R=diag(n,m).

Indeed the restriction to L1 has degree m, whereas the inverse image of L1
contains n first-factor rulings counted with their actual fibre
multiplicities. The assertion for L2 is the other factor. These operations
apply to the full integral H2 and CH1 lattice, using the previously proved
actual Segre isomorphism. With J=[[0,1],[1,0]], direct multiplication gives

    P^T J = J R,             R^T J R = mn J.

These are the projection formula and pullback intersection-degree formula.
The two variance matrices cannot be interchanged when m differs from n.
Signed rational targets retain their denominators; no positive or integral
target is inferred from class membership alone.

In characteristic zero the ramification divisor has multiplicity m-1 on
each first-factor zero/infinity fibre and n-1 on each second-factor
zero/infinity fibre. Its class is `(2(n-1),2(m-1))`. Proper pushforward of that
divisor has coefficients n(m-1) and m(n-1) respectively, and class
`(2m(n-1),2n(m-1))`. Reduced branch support is a third object: it omits each
family when the relevant exponent is one and otherwise gives its two fibres
with coefficient one. Neither ramification nor discriminant multiplicities
are discarded. No positive-characteristic differential formula is asserted.

## The actual image curve, its normalization and multiplicities

The canonical conic C has product parameterization

    phi_(1,1)([a:b])=S([a:b],[b:a]).

Set `g=gcd(m,n)`, `r=m/g`, `s=n/g`. Its reduced image D is parameterized by

    phi_(r,s)([a:b])=S([a^r:b^r],[b^s:a^s]),
    [2*a^r*b^s:2*b^r*a^s:a^(r+s)-b^(r+s):a^(r+s)+b^(r+s)].

The product equation is `b^s*d^r-a^s*c^r=0`. On the torus this is a prime
binomial because gcd(r,s)=1: a Bezout combination of the exponents recovers
the parameter from its two images. The four corner checks leave only the
two parameter endpoints on the boundary, so taking the closure introduces
no boundary component. The map from P1 is proper, nonconstant and birational
to this curve, hence finite and its normalization.

An actual homogeneous quadric ideal is obtained by adjoining to Q all four
polynomials

    (M_1j)^s*(M_i1)^r - (M_0j)^s*(M_i0)^r,    i,j=0,1,

and using the usual projective saturation by the irrelevant ideal. To verify
the scheme rather than only its points, work on `M_ij!=0`. Under the Segre
inverse the indicated polynomial is the product equation multiplied by
`(2*c_j)^s*(2*a_i)^r`, a unit on that chart. The other three equations are
multiples of the same local equation. Since the four charts cover Q, these
equations define exactly D locally everywhere. Keeping only one equation
would retain spurious boundary divisors.

Projection degrees are r and s, so `[D]=(r,s)`. On each endpoint the
normalization has local parameter `(t^r,t^s)`. The torus is smooth; if both
r and s exceed one, the two endpoints are cuspidal and the normalization is
not an embedding. These singularities are retained rather than replaced by
a smooth curve with the same class.

The literal algebraic composition identity is

    f_(m,n) o phi_(1,1) = phi_(r,s) o p_g.

It follows that proper algebraic cycle pushforward is `f_*[C]=g[D]`. The
parameterized singular cycle on the left is not literally the sum of g
copies of a chosen fundamental singular cycle of D. The next construction
supplies precisely that missing comparison.

## Explicit covering-degree correction on the sphere

Let R be the oriented square `[0,1]_u × [0,1]_theta`. Its two-triangle chain is

    E = -[(0,0),(0,1),(1,1)] + [(0,0),(1,0),(1,1)].

Map it to P1 by `z(u,theta)=[1-u:u*exp(2*pi*i*theta)]`. The angle-zero and
angle-one edges agree as actual maps, while the u=0 and u=1 edges are
constant. In unnormalized singular chains the closed fundamental cycle is

    K = z#E + c_0^2 - c_1^2,

where c_i^2 is the constant triangle at the corresponding sphere pole.
The orientation is du wedge dtheta. In the second ruling the map uses
negative angle and the whole chain is multiplied by -1. For the conic, use
`[u:(1-u)*exp(2*pi*i*theta)]` and multiply by -1; this is exactly the
Theory349 conic edge with its orientation, not a newly fitted cycle.

For positive integer k consider the radial homotopy

    H_t(u,theta)=[(1-u)^(1+(k-1)t):
                  u^(1+(k-1)t)*exp(2*pi*i*k*theta)].

It is continuous on the entire closed square times interval: its exponent
is positive, both homogeneous coordinates never vanish together, and the
two poles remain constant. At t=1 it is `p_k o z`; at t=0 it is the angular
winding map z_k with unchanged radius. Apply the standard prism operator to
each of the four triangles of K, including the constant caps. Its three
tetrahedra per triangle have signs +,-,+, with vertices

    (v0,0),...,(vi,0),(vi,1),...,(v2,1),    i=0,1,2.

Interpolation of (u,theta,t) followed by H is the actual simplex map.
The prism identity, all pole constancy and angular endpoint equalities give
the literal boundary `p_k#K - K_wind(k)`.

It remains to compare the angular winding cycle with kK without silently
subdividing singular simplices. Subdivide R into k angular strips with
endpoints j/k. The two triangles in each strip, under z_k, are *equal maps*
to the original two z triangles: their phase is j plus the original
interpolated phase. Let E_j be the oriented strip chains. At each endpoint
u=i define the closed domain one-chain

    D_i=[(i,0),(i,1)] - sum_j [(i,j/k),(i,(j+1)/k)].

Its cone T_i from (i,0) satisfies `dT_i=D_i`. Then the literal domain
two-cycle

    A=E-sum_j E_j+T_0-T_1

has zero boundary. Cone A from (0,0) inside the convex square. The cone
identity gives boundary A. Under z_k, T_i is `(1-k)c_i^2` as an actual
constant-map chain. Consequently the mapped cone has literal boundary
`K_wind(k)-kK`. No analytic extension of a sphere map is presumed: this
cone is formed in the convex parameter square before applying the map.

Adding the radial prism and angular cone gives an explicitly emitted chain

    d B_k = p_k#K - kK.

The implementation emits at most `4k+16` tetrahedra before cancellation,
and emits the empty correction when k=1. It checks faces as complete maps,
using only constant projective factors or a common integer phase shift.
Nonconstant angular maps never cancel merely because their vertices coincide.
All maps are represented by affine u/exponent/phase values followed by the
displayed nonlinear sphere and Segre formulas.

## Literal image relations and composition

Postcompose the three tetrahedra of Theory349 W with f_(m,n). Chain
postcomposition is a literal chain map, hence

    d(f#W)=f#C-p_m#L1-p_n#L2.

Use the preceding B_m and B_n on the actual ruling parameterizations. Use
B_g on the reversed conic parameter sphere, postcomposed with its actual
normalization phi_(r,s). The resulting emitted three-chain is

    W_(m,n) = f#W + B_m(L1) + B_n(L2) - phi_(r,s)#B_g,
    d W_(m,n) = gD - mL1 - nL2.

This is an equality in unnormalized integral singular chains. Independently,
apply the same construction to the coprime powers r,s; it emits

    d W_(r,s) = D - rL1 - sL2.

This second relation is not obtained by dividing an integral chain by g.
Both constructions, their multiplicities and their exact caps are retained.

There is also an actual **Chow** relation, supplied by root integration and
checked here independently of the singular-chain construction. The two
nonidentical sections `P=b^s*d^r-a^s*c^r` and `b^s*d^r` have the same
bidegree. Their ratio is a nonzero rational function on the actual surface:

    R=P/(b^s*d^r),             div R = D-rL1-sL2.

The numerator's divisor is precisely the reduced irreducible D, with generic
multiplicity one. At a generic point of d=0 its numerator is nonzero and its
denominator has order r; at b=0 the pole order is s. Those are the actual
canonical L1 and L2 respectively. There are no other divisor components.
In inverse matrix-entry chart ij the function is the homogeneous degree-zero
ratio

    ((M_1j)^s*(M_i1)^r-(M_0j)^s*(M_i0)^r)/((M_1j)^s*(M_i1)^r).

The common nonzero chart multiplier cancels exactly, so all chart ratios
agree as rational functions. The denominator-nonzero guard describes their
regular opens, not an assertion that a rational function is regular at its
poles. Consequently `R^g` has divisor `gD-mL1-nL2`, matching the other emitted
boundary with its cover multiplicity. The rational function is a literal
rational-equivalence producer; W is an actual singular-chain producer. They
do not become identical objects merely because their cycle expressions agree.

The maps compose strictly:

    f_(p,q) o f_(m,n) = f_(mp,nq).

Accordingly, pushing any actual singular simplex twice equals pushing it
once by the composed map; no canonical-cycle replacement intervenes. The
class matrices compose with the stated variance. The chosen B chains have
an explicit, usually nonzero coherence residual

    R_(k,l)=B_(kl) - p_k#B_l - l B_k,       dR_(k,l)=0.

The receiver emits this actual closed three-chain and checks its zero
boundary. H3(Q,Z)=0, by the inherited complete cellular decomposition, proves
that some integral four-chain bounds it. This module does **not** emit that
four-chain or assert unique or strict coherence of the chosen corrections.
Constructing such fillers and coherent composition for less separable maps
is the strongest geometric successor frontier.

## Guards and authority

Native packets admit only exact positive m,n and after-powers at most eight,
the named fixed smooth complex quadric, exact rational target coefficients,
the inherited orientations and unnormalized actual-map convention. Derived
composition powers and arithmetic remain exact. Zero powers, Boolean or
floating powers, characteristic changes, unknown receiver casts, altered
caps and automatic promotion are rejected. Algebraic image schemes, singular
normalization maps, proper algebraic pushforward and literal singular-chain
pushforward are recorded as distinct objects.

The discovery supplies actual producers and literal relations. It neither
constructs the standing filtered Chow-period comparison square nor supplies
an octic receiver map. No categorical/Floer, boundary/building, solid/infinite
tower or normalized von Neumann adapter is inferred. Those unchanged client
guards belong to root benchmark adjudication.
