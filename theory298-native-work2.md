# Theory298 — an integral power family, fillings, and independent currents

Advisory receiver-local proof at campaign baseline `27a479523`. The literal
integral cubical complex, complex embedding, boundary orientation and Li
normalization premises are those independently reviewed in Theory297.
`automatic_promotions=0`. No rational replacement or monoidal comparison
theorem is assumed.

## 1. A specified family and an actual multiplicative graph homotopy

Put `eta=[-1]`, `w=(t+1)/(t-1)`, `f=w^2`, and, for integers m>=1,

    C_m=(t,f(t)^m),             T_m=C_m eta+eta C_m.

Here C_1 is the old C. All cycles mean closures inside the open cube with
coordinate 1 removed, and degeneracies are divided out integrally. The only
face of C_m is `partial_2^0 C_m=2m eta`. Thus `dC_m=-2m eta`, `dT_m=0`,
and Cartesian products are admissible. This family changes a literal graph,
not just its coefficient.

For m>=2 take the integral codimension-one surface

    V_m=(t,x,G_m(t,x)),
    G_m=(x-f^m)(x-1)^(m-1)/(x-f)^m.                       (1)

The graph has the following complete codimension-one face table:

    partial_1^0=partial_1^infinity=0,
    partial_2^0=2m(eta x cube), partial_2^infinity=0,
    partial_3^0=C_m, partial_3^infinity=m C_1.            (2)

At t=0,infinity one has f=1 and G_m=1 away from the removed x=1.
At x=infinity G_m=1; the pole of f is t=1 and is removed. At x=0
the defining equation reduces, up to a nonzero scalar, to
`f^m(z-1)=0`. Since f has order two at t=-1, the vertical component
has multiplicity 2m. This vertical face must NOT be omitted merely because
the rational function specializes generically to 1. The z=0 and infinity
faces are respectively x=f^m and x=f with multiplicities 1 and m; x=1
is removed. Their further x=0 faces are points t=-1, with the indicated
multiplicities. All other double faces are absent, and triple faces are
absent. Therefore every component and every iterated face is admissible.
Equation (1) is an actual integral surface, not a formal symbol relation.

Consequently

    dV_m=C_m-m C_1-2m(eta x cube),
    dV_m=C_m-m C_1                 in the degenerate quotient. (3)

Set V_1=0 there. Define `U_m=V_m eta-eta V_m`. The tensor differential
sign in degree three gives, integrally,

    dU_m=T_m-m T_1.                                      (4)

The product construction in (4) is admissible Cartesian concatenation.
It proves a genuine chain-level multiplication relation for this family;
it is not the still-missing cubical/simplicial product comparison.

Theory297 proved `[T_1]` has exact order two. Hence

    [T_m]=m[T_1];  order([T_m])=2 for odd m, and [T_m]=0 for even m.

There are explicit integral fillers in the even case: if m=2k, then
`T_m=d(U_m-k C_1 C_1)`, using `d(-C_1 C_1)=2T_1`. The identity is in
the ordinary integral higher-Chow chain complex modulo degeneracies, not
merely in a rational regulator target. No new assertion about a varying
native W_m is made without a corresponding geometric retraction.

## 2. Integral normalization and direct current calculation for every m

Retain `E=(-1,y,(1-y)/(1+y))` and the actual integral connection
`q(y,z)=yz/(y+z-1)`. Put

    Z_m=T_m-2m(eta cube eta)-2m(eta eta cube)+2m E.         (5)

Every zero and infinity face of Z_m separately vanishes. The same connection
pullback as Theory297, now with face multiplicity 2m, has boundary 2m E;
thus `[Z_m]=[T_m]` integrally. Its admissibility proof is unchanged in kind:
restricting q to any face gives a coordinate or the corresponding old face,
and the C_m face calculation above pays those intersections. No division by
m or 2 occurs.

Use the ordered elementary integral Deligne triples and normalization
`(-2pi i)^(-1)` reconstructed in Theory297, NOT the inconsistent expanded
display in the source. Every component except C_m eta has first coordinate
-1 and misses the first positively perturbed cut; the differential-form
term vanishes on a curve. On C_m eta only the final R3 term survives.

Set `t=-r exp(-i a)`, with `0<a,b<pi/4` satisfying the source's hierarchical
smallness. Then w is in the lower half-plane and its argument increases
strictly from -pi to 0 as r runs from zero to infinity. The cut on w^(2m)
has precisely the m preimages

    arg(w)=-alpha_j, alpha_j=((2j+1)pi+b)/(2m), 0<=j<m,
    r^2-2r sin(a)cot(alpha_j)-1=0,
    r_j=c_j+sqrt(1+c_j^2)>0, c_j=sin(a)cot(alpha_j).      (6)

Each derivative with respect to r at its root is `2sqrt(1+c_j^2)>0`.
Distinct angles give distinct roots. None is an excluded endpoint or
t=-1, and all oriented intersections have the SAME sign: the derivative
of arg(w) has a fixed positive sign on this ray. The third perturbed cut
misses -1; algebraic face intersections miss the first cut. This verifies
the good-position requirements for every sufficiently small hierarchical
choice, not a sampled numerical cut.

Since `log^epsilon(-1)=-pi i`, the integral normalized regulator is

    R(T_m)/(2pi i)^2 = m/2 modulo Z,                     (7)

up to a common orientation sign, which gives the same class for integral m.
This independently derives the odd/even period pattern. The direct route
alone gives nonvanishing for odd m; equation (4), not the regulator's
vanishing, proves the even-case fillings and the exact upper bound two.

## 3. A persistent concrete obstruction to the attempted product adapter

Attempting a raw integral simplex staircase pullback on the actual
bounding-product packet still fails, even after identifying the entire
power family. In affine cube coordinate x=z/(z-1), C_m has equation

    y((2x-1)^(2m)-1)-(2x-1)^(2m)=0.

On the full diagonal edge of the four-cube, BOTH equations for C_m C_m
coincide in

    F_m(r)=(r-1)(2r-1)^(2m)-r=0.                        (8)

This polynomial has degree 2m+1 and values -1 at both 0 and 1. It has
complex roots, all off the edge endpoints. A codimension-two cycle must
meet that one-dimensional simplex edge in the empty set, so the raw
pullback is nonadmissible for EVERY m. The integral surface (1) repairs the
power relation but does not repair this product-adapter domain: replacing
C_m by m C_1 in the degenerate quotient retains the old offending C_1 C_1
product. A genuine moved/equidimensional monoidal comparison would need
new chains and a compatible integral homotopy. That general square remains
open; (8) is a construction-specific obstruction, never a no-go theorem
for all such comparisons.

## 4. Authority and reopening

Equations (1)--(8) are receiver-local written proofs, with finite symbolic
companions. Inherited integral regulator descent and connection theorems
remain source premises. Tests do not prove those analytic source theorems.
Reopen for altered cube/degree signs, coordinate powers not positive even
integers, loss of the complex embedding, a changed period lattice, or a
different native retraction. The direct proof and the explicit integral
fillings are retained independently of any future product adapter.
