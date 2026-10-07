# Theory351 — literal four-dimensional power-composition fillers

Theory350 emitted the actual closed three-chain

    R_(k,l) = B_(kl) - p_k#B_l - l B_k.

The new producer emits an integral singular four-chain A_(k,l) with exactly
that boundary, on each actual ruling of the fixed Segre quadric and after
its actual conic-normalization maps. No appeal to H3=0 supplies the chain.
The construction retains positive radial exponents, angular seams, nonlinear
simplex maps, constant caps and all integral coefficients. It works
mathematically for every positive pair; the native packet bounds each
supplied integer by eight and does not reapply that bound to derived products.

The implementation is [theory351_geometry.py](apoly/theory351_geometry.py),
the independent checks are [test_theory351_geometry.py](tests/test_theory351_geometry.py),
and [theory351-geometry-evidence.json](theory351-geometry-evidence.json)
retains native fixtures and the exact finite checks. The complete nonlinear
map of a simplex is obtained by interpolating u, positive exponent e and
phase separately, forming

    [(1-u)^e : u^e exp(2*pi*i*phase)]

in each factor and applying the actual Segre map. Equality of target vertices
does not imply equality of these maps. The exact checker uses the entire
affine descriptor, constant-pole identities and common integer phase shifts.

## Radial and angular comparison objects

Use Theory350's square chain E, constant caps and fundamental sphere cycle K.
Write K(w,e) for its actual image with angular winding w and radial exponent
e. The staircase prism P(w;a,b) of the capped two-cycle satisfies literally

    d P(w;a,b) = K(w,b) - K(w,a).

Every triangle contributes the three tetrahedra with signs +,-,+. The caps
are included; both pole maps stay constant, and the angle-zero/one maps
remain equal throughout the prism because w is integral.

In the convex parameter square let S_k E be its k-strip subdivision. Let
T_(i,k) be the cone within the pole edge u=i on the closed edge difference

    [(i,0),(i,1)] - sum_j [(i,j/k),(i,(j+1)/k)].

Thus dT is that edge difference and its coefficient sum is 1-k. The literal
square-domain cycle and its three-dimensional cone are

    A_k^domain = E - S_k E + T_(0,k) - T_(1,k),
    D_k = cone_((0,0))(A_k^domain).

Write C_l^k(e) for the image of D_l with winding kl and exponent e. Exact
strip maps and the pole caps give

    d C_l^k(e) = K(kl,e) - l K(k,e).

In particular C_k=C_k^1(1), and the frozen degree correction is

    B_k = P(k;1,k) + C_k.

The new degree_correction function is that same formula; its removal of the
old helper's derived-power cap only allows products needed by higher
composition. It does not alter any frozen Theory350 file or formula.

## A literal closed domain lift for the angular residual

Set h_j(u,theta)=(u,(j+theta)/l), for j=0,...,l-1. Under the winding-kl map,
h_j D_k is exactly the winding-k map of D_k: the phase difference is the
integer kj on every point of the simplex. Consider the domain three-chain

    S = D_(kl) - D_l - sum_j h_j#D_k.

The square terms in dS cancel literally because

    S_l E = sum_j h_j#E,
    S_(kl) E = sum_j h_j#S_k E.

The remaining domain boundary is U_0-U_1, where

    U_i = T_(i,kl) - T_(i,l) - sum_j h_j#T_(i,k).

Each U_i is a closed two-chain in the pole edge: its edge boundary is zero
by the same subdivision identities. Its coefficient sum is exactly

    (1-kl) - (1-l) - l(1-k) = 0.

Cone U_i from (i,0) within that pole edge, obtaining V_i with dV_i=U_i.
Its map to the sphere is the zero *unnormalized* three-chain because every
simplex is the same constant pole map and the total coefficient is zero.
Consequently

    S' = S - V_0 + V_1

is a literally closed square-domain three-chain, and the map of S' is the
map of S. Cone S' from (0,0) inside the convex square. Its mapped four-chain
U has literal boundary

    dU = C_(kl) - C_l^k(1) - l C_k.

The pole-edge correction is necessary: the raw domain S generally is not
closed. A naive cone on S would leave unwanted pole-edge faces. A global
contraction of the sphere would also fail at the opposite collapsed pole.
The emitted construction instead takes each cone in its indicated convex
parameter domain before evaluating the sphere map. It never pretends that
the angular seam contracts as a line segment in the target.

## The emitted four-filler and its exact signs

Take the standard six-shuffle triangulation of each two-simplex of K times
the scalar triangle [1,k,kl]. Multiply the product chain by -1 and map with
winding kl and radial exponent given by the scalar coordinate. The resulting
actual four-chain T has boundary

    dT = P(kl;1,kl) - P(kl;k,kl) - P(kl;1,k).

The scalar product preserves every angular seam and constant-pole equality
used to close K. Its twenty-four four-simplices include both constant caps.

Apply the staircase prism, with signs (-1)^i, to the three-chain D_l as its
radial exponent goes from 1 to k. With winding kl its image V satisfies

    dV = C_l^k(k) - C_l^k(1)
         - P(kl;1,k) + l P(k;1,k).

This is the standard homotopy identity dP+Pd=end-start, used on the actual
maps, with all boundary caps retained. Define

    A_(k,l) = T - V + U.

Adding the three displayed boundaries cancels the intermediate terms and
gives

    d A_(k,l)
      = P(kl;1,kl)+C_(kl)
        - P(kl;k,kl)-C_l^k(k)
        - l P(k;1,k)-l C_k
      = B_(kl) - p_k#B_l - l B_k.

For k=1 or l=1 the frozen B_1=0 makes this residual literally zero, and the
producer chooses the empty four-chain. For (k,l)=(2,3) the chosen filler
contains 208 four-simplices. All maps, signs and affine vertex descriptors
are retained as JSON; the coefficient ring remains Z. The tests compare
all 64 bounded pairs in all three realizations with the frozen Theory350
residual using an independently implemented complete-map boundary checker.

## Postcomposition, higher residual and retained ambient ambiguity

Actual finite Segre maps f_(m,n) postcompose every emitted simplex. The
module checks both d(f#A)=f#dA and literal equality of double postcomposition
with the composed map. No canonical algebraic cycle replacement intervenes.
The rational function proving a Chow relation remains a separate producer;
this singular-chain calculation does not infer equality of those realizations.

The two associative filler paths have the actual four-chain residual

    Z_(k,l,m) = A_(kl,m)+m A_(k,l)-A_(k,lm)-p_k#A_(l,m).

Its boundary is zero by the explicitly checked four B-residual terms and
strict actual parameter-power composition. It is usually a nonzero chain:
(2,2,2) has 282 nonzero complete-map classes. Every simplex of this residual
factors through the same named actual P1. Thus its integral H4 class in the
quadric is zero, since H4(P1,Z)=0. This is an existence proof of a further
five-dimensional filler; no five-chain producer is emitted or claimed.
Literal strict coherence of the chosen A chains is therefore false even
though this particular higher residual is null-homologous.

The ambient quadric itself has H4(Q,Z)=Z. The module emits the actual
96-simplex Segre image Omega of K times K, including all product caps. Its
boundary is checked to be zero. The inherited Segre isomorphism and the
integral product cellular comparison identify it with the oriented
fundamental quadric class. Equivalently, the two normalized sphere area
forms each pair to one with K, so their product pairs to one with Omega.
Concretely, for R=u/(1-u), the normalized sphere-area pullback on the square
is `2 R R'/(1+R^2)^2 du dtheta`. Its integral is
`integral_0^infinity 2R/(1+R^2)^2 dR=1`; the constant caps integrate to zero.
The ordered shuffle product therefore pairs to one by Fubini and the actual
Segre orientation. This supplies a nonzero period for the emitted cycle,
independently of merely counting cellular ranks.
Adding t Omega to A_(k,l), for any integer t, preserves its literal boundary
and changes the ambient H4 class of the difference by t. Modulo five-chain
boundaries, the choices of ambient filler form a Z-torsor. Choosing a filler
through the named P1 removes this ambient class ambiguity while retaining
the further literal higher-chain residual.

This distinction also obstructs extending a ruling cover by its restriction
alone: f_(k,1) and f_(k,k) restrict to the same p_k on the first ruling, but
their pushforwards on H4(Q,Z) multiply by k and k^2 respectively, by their
actual finite degrees. For k>1 these are different. Ruling data therefore
does not determine top-dimensional ambient transport. The cover_push helper
only represents precomposition of the *parameter sphere*; its ambient
extension must be named separately before applying it to an arbitrary
quadric four-cycle.

## Receiver boundaries and strongest successor

The authority here is a written geometric construction together with exact
finite complete-map cancellation, independently reconstructed tests, and
the inherited full integral Segre comparison. It is not a Lean proof and
does not discharge the standing filtered Chow-period square or any octic
receiver. Native inputs preserve the fixed characteristic-zero quadric,
orientations, positive exact bounded powers, coprime normalization exponents,
unnormalized chain convention and automatic_promotions=0.

The runtime's literal and raw-object budgets govern supplied packets. They
are not reapplied to derived geometric outputs. At the maximum supplied
triple (8,8,8), the literal four-chain receipt is finite JSON of about 7.56 MB
for the largest tested normalization, and actual invoke/wrap/object-bound
execution constructs it. Such a derived receipt exceeds the separate
one-megabyte raw-packet budget and cannot be claimed as an admissible new raw
input merely by serializing it again. The native input domain remains the
stated power bound eight; no mathematical theorem or admitted domain is
narrowed because of this transport distinction. The retained
[geometry-envelope-probes.py](campaign-code/theory351/geometry-envelope-probes.py)
and [envelope audit](theory351-geometry-envelope-audit.json) test all four
maximal modes in each realization through the actual shared plumbing using
a temporary pinned probe manifest. They do not approve the campaign's
pending final service activation. A compact reviewed re-ingress contract is
a separate successor obligation if later consumers need these full receipts
as supplied objects. The voluntary output-literal failure is retained in
[the initial receipt](theory351-geometry-literal-first-failure.json), with its
proposed domain narrowing superseded by the plumbing audit.

These geometric singular four-chains do not cast into the original retained
Work2 complex: that receiver has C4=0. Nor does a parameter-sphere producer
determine an ambient four-dimensional functor. The concrete successor is
the emitted nonzero triple residual: construct its actual integral
five-filler, then investigate full-carrier higher transport with its ambient
H4 choice and actual transition maps retained. This is an executable new
obligation, not a taxonomy closure or a claim of generic strict coherence.
