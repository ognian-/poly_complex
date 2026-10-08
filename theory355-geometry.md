# Theory355 — a relative quadric, actual degeneration and retained resolution choice

The construction is the named nonconstant embedded family

    X_s: x0*x1+x2^2-s*x3^2=0 in P3 x A1_s.

Its punctured smooth family has ruling-exchange monodromy. The two actual
relative lines on the square-root cover specialize with multiplicity one to
the same central Weil line, while their descended hyperplane specializes to
a double line. An explicit antiholomorphic graph gives an embedded shrinking
sphere with integral class the difference of the rulings. The ramified total
space has a node; a chosen local kernel-line resolution has actual smooth
charts, but the original deck transformation cannot lift to that same choice.

Baseline is `52bd98d4025c07a32714eeb6282bd5df09f7ed95`, current Theory354.
The blind halo was frozen before corpus intake with SHA256
`d1d9581ab16d5c1c813e49143b15c7fa522bf07b9274f2ba858bee638ace22d0`.
The actual stdlib producer is [theory355_geometry.py](apoly/theory355_geometry.py),
with independent focused checks in
[test_theory355_geometry.py](tests/test_theory355_geometry.py) and receipts in
[theory355-geometry-evidence.json](theory355-geometry-evidence.json).
This is an advisory mathematical packet: root adjudicates all authority,
`automatic_promotions=0`, and no Lean/kernel claim is made.

## Coefficients, base and actual split graph

Algebraic constructions are over Q and are also valid after extension to C;
Betti classes and normalized smooth periods use the complex points. In
particular characteristic two is excluded. The base A1_s and its punctured
open Gm_s are smooth. For s nonzero, the projective fiber is smooth: its
four coordinate derivatives could vanish only at the forbidden zero tuple.
The original total space is smooth even over s=0, since the total derivative
with respect to s is `-x3^2`. At the central vertex `[0:0:0:1]` this derivative
is nonzero. In the homogeneous coordinate ring the equation is monic in x2;
division gives a Q[s]-free graded ring with monomials having x2 exponent at
most one. Localizing and taking the degree-zero summand preserves flatness,
so the projective family is flat over A1_s. Each fiber has the degree-two
hypersurface Hilbert polynomial.

On the finite etale degree-two cover Gm_t, with `s=t^2`, set

    S_t([a:b],[c:d])=[2tac:2tbd:t(ad-bc):ad+bc],
    M_t(x)=[[x0,x2+t*x3],[t*x3-x2,x1]].

The determinant of M_t is exactly the family equation. Direct substitution
gives `M_t(S_t)=2t [a:b] column [c:d] row`. For t nonzero the tuple never
vanishes on the product of projective lines. A nonzero entry of M_t picks a
nonzero column and row; these recover the factors up to separate scalars,
and their four guarded charts glue. This proves the actual algebraic
isomorphism `P1 x P1 x Gm_t -> X x_Gm_s Gm_t`, rather than identifying only
cohomological ranks. The producer retains all six homogeneous graph equations

    x_i*F_j-x_j*F_i=0, 0<=i<j<=3,

where F is the displayed S_t tuple. In their projective interpretation the
irrelevant ideals `(a,b)`, `(c,d)`, `(x0,x1,x2,x3)` are saturated and t is
inverted. Nonvanishing of F proves these equations have precisely one target
point for each product point, so they have no extra projective component.

This map is not extended through t=0. At `[a:b]=[c:d]=[1:0]` and t=0 the
entire F tuple vanishes; every naive graph equation then vanishes for every
target x. This is a concrete wrong-projective-graph control. The generic
family is isotrivial after the displayed cover. “Nonconstant” here refers to
the named embedded polynomial family and its ruling local system, not to a
nonisotrivial moduli family of abstract complex quadrics.

There is no rational global square-root section over Gm_s: the valuation at
s=0 of a square in Q(s) is even, whereas the valuation of s is one. On C*
the same obstruction is visible from odd winding. A supplied t is explicitly
a coordinate on the cover; it is never silently promoted to a global branch.

## Deck action and literal monodromy transport

With `J=diag(1,-1)`, the inverse matrices satisfy

    M_-t(x)=J M_t(x)^T J.

Consequently the deck map, when expressed in the product trivialization, is

    tau([a:b],[c:d])=([c:-d],[a:-b]),
    S_-t(tau(p))=-S_t(p),

where the minus sign rescales all four projective coordinates together.
Thus the point of X is fixed. Applying tau twice is literally the identity
on both factors. Each J map is holomorphic of degree one, and tau exchanges
the factors. The actual first and second factor curves are exchanged with
positive complex orientation.

For the loop `s(theta)=s0 exp(2*pi*i*w*theta)`, use the lifted path
`t(theta)=t0 exp(pi*i*w*theta)` and transport an actual point by
`S_t(theta)(p)` with p fixed. Its endpoint, compared in the starting S_t0
coordinates, is tau(p) for odd w and p for even w. This gives the monodromy
without an imported nearby-cycle theorem. Let

    Lplus={d=0}, Lminus={b=0},
    H=Lplus+Lminus, delta=Lplus-Lminus.

The actual product CW structure has a point, two 2-cells and a 4-cell, with
zero differential. It gives the full integral H2 lattice Z^2 on these ruling
classes. The monodromy matrix is the factor swap for odd winding, so H is
fixed and delta is negated. For coefficients `(a,b)` the transported cycle
is `(b,a)` for odd winding. An individual ruling cannot be a single-valued
relative cycle on Gm_s with that fiberwise class. The named hyperplane H
does descend.

The invariant and anti-invariant sublattices are each individually primitive
and saturated in Z^2. Their sum has matrix with columns `(1,1)` and `(1,-1)`
and determinant -2, hence has index two. Explicitly

    a Lplus+b Lminus=((a+b)/2) H+((a-b)/2) delta,

and these coordinates are integral precisely when a and b have the same
parity. The rational projectors `(1+tau)/2` and `(1-tau)/2` take Lplus to
half-integral vectors. They are not integral lattice endomorphisms. This is
not a claim that the invariant lattice itself fails saturation.

## Flat line closures and exact scheme multiplicities

The ramified pullback over A1_t is

    Y: x0*x1+x2^2-t^2*x3^2=0.

It has the two actual relative closed subschemes

    Lplus_bar: (x1,x2+t*x3), [u:v] -> [u:0:-t*v:v],
    Lminus_bar: (x1,x2-t*x3), [u:v] -> [u:0:t*v:v].

Both are isomorphic to `P1 x A1_t`, with inverse `[x0:x3]`. Their pairs of
coordinates cannot vanish together on the displayed subschemes, so this is
a scheme isomorphism on both projective charts, including t=0. It proves
flatness and identifies both central schemes as the reduced line

    ell={x1=x2=0} in C={x0*x1+x2^2=0}.

Each central cycle coefficient is one. Their generic intersection is the
constant point `[1:0:0:0]`; the scheme intersection of the closures has ideal
`(x1,x2,t*x3)`, so its central support is the whole line. There is no central
transverse-intersection claim.

The descended relative hyperplane D is x1=0 in X. Its split equation is
`(x2+t*x3)(x2-t*x3)=0`, so its generic cycle is the sum of the two lines.
Its actual central scheme is cut out by `(x1,x2^2)`, rather than `(x1,x2)`.
On x0=1, the central cone relation is x1=-x2^2. At the generic point of ell,
with coefficient field `K=Q(x3/x0)`, the two quotients are

    individual line: K[e]/(e),       basis 1,   length 1,
    hyperplane:      K[e]/(e^2),     basis 1,e, length 2.

Multiplication by e in the second quotient sends 1 to e and e to zero.
These quotient bases and multiplication operators are actually emitted,
and determine the cycle multiplicities. Thus for the named integral closure
cycles the exact algebraic specialization is

    sp(a Lplus+b Lminus)=(a+b) ell,
    sp(H)=2 ell, sp(delta)=0.

Effectivity is asserted only when the relative coefficients are nonnegative.
This receiver constructs the named closures and their fibers. It does not
provide an arbitrary smooth-fiber specialization API or identify this
algebraic operation with cohomological pullback through a singular fiber.

## Central global cycle group and local Cartier parity

These two steps have different authorities. The global cycle computation
uses explicitly verified standard Chow premises; the nonCartier obstruction
is an actual local ideal computation.

Take U={x1!=0} in C. The equation identifies U with A2, with coordinates
`x2/x1,x3/x1`, and the reduced closed complement is ell=P1. Each irreducible
curve in A2 is a height-one prime in a polynomial UFD and is the divisor of
its irreducible polynomial. The definition of rational equivalence therefore
gives CH1(A2)=0. In the cycle localization sequence, the complement is
deliberately reduced; it is not the nonreduced hyperplane scheme used for
the length computation above. Localization gives a surjection
`Z[ell]=CH1(P1) -> CH1(C)`. This applies over Spec Q or Spec C with dimension
function zero, to schemes of finite type. The exact standard inputs are
[Stacks 02RV](https://stacks.math.columbia.edu/tag/02RV) and
[Stacks 02RX](https://stacks.math.columbia.edu/tag/02RX).

The closed immersion C->P3 is proper. Its pushforward respects rational
equivalence, and sends ell to a projective line. The projective bundle
formula for the trivial rank-four bundle over a point gives
CH1(P3)=Z generated by a line. Therefore no nonzero integer multiple of ell
vanishes in CH1(C). Combined with the surjection, this proves

    CH1(C)=Z ell.

The proper-push and projective-space inputs, including their finite-type,
dimension and properness hypotheses, are
[Stacks 02S2](https://stacks.math.columbia.edu/tag/02S2) and
[Stacks 02TX](https://stacks.math.columbia.edu/tag/02TX).

Normality is independently checked. In the vertex chart x3=1 write
`R=k[u,v,z]/(uv+z^2)` with u=x0,v=x1,z=x2, k=Q or C. The map

    u=p^2, v=-q^2, z=pq

identifies R with the invariants of k[p,q] under `(p,q)->(-p,-q)`.
Indeed monic reduction by z^2=-uv leaves the basis `u^a v^b z^c`, c=0,1;
its images are distinct monomials `(-1)^b p^(2a+c) q^(2b+c)`, and exhaust
the monomials of even total degree. This proves both injectivity and
surjectivity. This invariant ring is normal: its fraction field is the
fixed subfield, as follows by replacing any denominator g by g times its
conjugate. An element of that field integral over the invariants is integral
over the polynomial ring and therefore belongs to it; being fixed, it then
belongs to the invariant ring. Away from the vertex the cone is smooth.
Thus C is integral, normal and Noetherian. On this normal surface the
codimension-one Chow group agrees with the Weil divisor class group by
their respective principal-divisor definitions.

At the vertex the prime of ell is I=(v,z) in R_m, m=(u,v,z). The images of
v,z are independent in I/mI: the defining relation has degree two, mI has
no degree-one component, and localization at m changes no residue-field
linear relation. Hence I needs two generators. A nonzero principal ideal
in this local domain needs one, so ell is not Cartier. At the generic point
of ell, u is a unit and `v=-z^2/u`, so div(v)=2 ell with no other zero
component. Consequently the local class of ell is nonzero of order two,
and an odd multiple cannot be Cartier.

Now use the independently established global class group Z ell. Any
Cartier divisor class has even ell coefficient by that local test.
Conversely the actual hyperplane Cartier divisor restricts with Weil class
2 ell, so its positive and negative tensor powers realize every even
multiple. The normal Cartier-to-Weil injection applies with all its exact
hypotheses and identifies the image of Pic(C) in Cl(C) as

    image(Pic(C)->Cl(C))=2 Z ell.

The injection input is
[Stacks 0BE8](https://stacks.math.columbia.edu/tag/0BE8); it supplies no
surjectivity on its own. The image statement was derived from localization,
the degree detector, normality, the two-generator obstruction and the actual
hyperplane. It was not inferred from a local cone class alone. This is a
second index-two statement, separate from the nearby H,delta sublattice.

## An actual shrinking sphere and transported normalized periods

On P1(C) use its positive complex orientation and the antiholomorphic map

    r([a:b])=[bar b:bar a].

Take the embedded graph of r in P1 x P1 and apply S_t. In the a=1 chart
with z=b/a it is the literal map

    V_t(z)=[2t*bar z:2t*z:t*(1-|z|^2):1+|z|^2].

The other complete chart, xi=a/b, is

    [2t*xi:2t*bar xi:t*(|xi|^2-1):1+|xi|^2].

On the overlap xi=1/z the tuples differ by the nonzero factor |z|^-2.
The graph is embedded because its first projection is the identity. The
literal complex equation is `x0*x1+x2^2=t^2*x3^2`; the producer evaluates
both its real and imaginary residual exactly at rational chart coordinates.
Since the last homogeneous coordinate is strictly positive, V_t lies in
x3=1. For positive real t write x0=t(X+iY), x1=t(X-iY), x2=tZ. The displayed
map gives X^2+Y^2+Z^2=1. Both complex x0,x1 and real x2 have absolute value
at most |t|. Thus the whole embedded sphere shrinks uniformly to the cone
vertex as t->0, including the second-chart pole. Its specified first-factor
orientation is the negative of the outward orientation in these X,Y,Z
coordinates; no orientation is changed implicitly.

The graph projections have degrees +1 and -1. In the actual integral
product H2 basis this proves `[V_t]=Lplus-Lminus=delta`. The ruling
intersection matrix has off-diagonal entries one and diagonal entries zero,
so delta has self-intersection -2. No normal-bundle guess is needed to
identify its integer coefficient.

Use the full normalized smooth form

    eta=dx wedge dy/(pi*(1+|z|^2)^2),
    eta1(t)=(S_t^-1)^*pr1^*eta, eta2(t)=(S_t^-1)^*pr2^*eta.

The reciprocal expression glues globally. Polar integration, or the exact
radial antiderivative `-1/(1+r)` for r=|z|^2, gives integral_P1 eta=1.
The actual holomorphic map J:z->-z preserves eta; the antiholomorphic r
pulls eta back to -eta. Therefore the ruling period matrix is the identity,
the periods on V_t are `(1,-1)`, and

    tau^*eta1=eta2, tau^*eta2=eta1.

These are periods under the already constructed actual S_t transport,
not an abstract rank comparison. The sum eta1+eta2 is deck invariant and
descends as a smooth closed form over the unramified family; the difference
changes sign. Restricting tau to the graph induces `z->-1/bar z`, the
antipodal map, of degree -1. This matches both the geometric shrinking
sphere and the exact delta monodromy. No global choice of an individual
eta1 on Gm_s, integral singular-chain thimble, or chain filler is emitted.

## Actual local resolution and its deck nonlift obstruction

This construction originated in the root agent's local matrix calculation
after the ramified node was observed. It is not imported from the quadric
paper. Work only in the affine vertex chart x3=1 of Y. The total equation is
`x0*x1+x2^2-t^2=0`, whose derivatives vanish at the origin: it is an ordinary
threefold node. This distinction preserves the smooth original X total
space, the smooth base A1_t and the singular ramified total space.

The kernel-line incidence is

    Ytilde={(x0,x1,x2,t,[u:v]):
      x0*u+(x2+t)*v=0, (t-x2)*u+x1*v=0}.

It is closed in the node times P1, so the projection is proper. Off the
origin the nonzero determinant-zero 2x2 matrix has rank one and a unique
kernel; the projection there is an isomorphism, with the inverse on each
nonzero-row chart given by its actual kernel line. Only at the origin is
the matrix zero; the exceptional fiber is exactly P1.

There are two literal free-coordinate charts:

    u=1, alpha=v/u:
      free (t,x1,alpha), x2=t+x1*alpha,
      x0=-(2t+x1*alpha)*alpha;
    v=1, beta=u/v:
      free (t,x0,beta), x2=-t-x0*beta,
      x1=-(2t+x0*beta)*beta.

Substitution proves both incidence equations and the quadric equation.
Conversely the incidence equations solve for exactly the displayed
coordinates. Hence these charts are A3, proving a smooth local total space
and a smooth map to A1_t. On alpha nonzero they glue by
`beta=1/alpha`, `x0=-(2t+x1*alpha)*alpha`, whose inverse is the second
formula. At t=0 the fiber-coordinate transition is `x0=-alpha^2*x1`.
Using x1 and -x0 as fiber coordinates, this is the actual total space of
O_P1(-2). The exceptional zero section E has that normal bundle.

This choice changes the strict-transform degeneration. On the v=1 chart
Lplus has strict closure beta=0 and central cycle F. Lminus has strict
closure `2t+x0*beta=0`, with central equation x0*beta=0, hence cycle E+F.
The generic points of these two factors have length one. The pulled-back
hyperplane equation is `x1=-beta*(2t+x0*beta)`, with central equation
`x0*beta^2=0`; its central cycle is E+2F, by lengths one along E and two
along F. Projection contracts E and maps F to the affine central line, so
this asymmetry is compatible with both original line closures specializing
to ell. These are local chart assertions; no global gluing over P3 has been
constructed.

The original deck transformation does not extend to an automorphism of this
same chosen kernel resolution. For k=0 or 1 consider the actual path

    u=1, alpha=0, x1=k*t,
    (x0,x1,x2,t)=(0,k*t,t,t).

Both paths tend to the same exceptional point `[u:v]=[1:0]`. After deck
transport t->-t with the x coordinates fixed, the matrix is
`[[0,0],[-2t,k*t]]`. For nonzero t its unique kernel is `[k:2]`. The two
target limits are `[0:1]` and `[1:2]`, which are distinct. Any continuous
extension would have to assign both to the same source point, a
contradiction. This is an exact two-path obstruction, not a failed bounded
search. The matrix identity with transpose shows instead that deck exchanges
the kernel and left-kernel/cokernel incidence choices. It does not preserve
this retained choice.

## Source challenges, envelope and residuals

The fresh reader independently found the exact family/deck/ruling pattern
in [2609.16131v1](https://arxiv.org/abs/2609.16131v1), pinned TeX lines
915–1003. Over C the substitution `X0=x0,X2=x1,X1=i*x2,X3=i*x3,u=s`
matches its quadratic polynomial. Its curve/spin conclusions and integral
cycle consequences are not transported. The explicit family, closures,
sphere and matrix checks were derived before this match was consumed.
The standard premises used above and their official HTML snapshots are
pinned in [theory355-source-packet.json](theory355-source-packet.json).

The selected prelog paper requires a reduced snc central fiber and a regular
total space for its relevant integral landing. Our original central cone
is singular and not snc; our ramified total space has the node. Its theorem
cannot be applied by retaining only original-total-space smoothness. The
historical vanishing-cycle paper's rational splitting also cannot replace
the exact index-two integral calculation. Both are source-scoped hostile
controls, not benchmark promotions. No geometric kernel-resolution passage
was selected in the bounded source scan; the root-derived resolution remains
an independent construction, with the unread source regions left open.

The native input and output sorts are new and unique. Four modes expose
actual ruling monodromy, named cone specialization, the shrinking sphere and
integral lattice, and the local kernel resolution. Supplied t and chart
coordinates are exact rational strings with at most 64-bit numerator and
denominator; t is nonzero. The two ruling coefficients are exact signed
integers with at most 64 bits. Winding has absolute value at most 16 and
chart coordinates absolute value at most 16. Only the named local algebras
of dimensions one and two are allocated. Derived specialization coefficients
and formula identities are exact; these native bounds do not restrict the
universal proofs. Changed base, branch, coefficient, orientation, variance,
degeneration and realization fields are rejected.

The checks reconstruct projective inverse charts, boundary points, deck
action, quotient operators, invariant-ring normal forms, integral index,
both sphere charts and their complex residuals, the antiholomorphic density
Jacobian, resolution transitions, and the two nonlift paths. They also
reject the central Segre graph, a global square root, a smooth ramified
total-space cast, rational-to-integral projectors and a wrong sphere sign.
Exact computations support the proof; they do not alone prove Chow
localization, topology or a general specialization theorem.

The general ruling triple five-filler, general ambient seven-filler, generic
cochain/Floer compiler, global filtered Hodge adapter and original Work2
phase/radius benchmark remain unchanged. The successor geometric frontier
is a global modification or semistable model with actual cycle tracking and
an explicit comparison of the two resolution choices. A generic nearby-cycle
or integral thimble producer still requires its own construction. Neither
the shrinking sphere nor this local resolution supplies it automatically.
