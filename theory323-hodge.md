# Theory323 — explicit K3 degeneration, membrane residual and a non-Tate product retract

Baseline `5fb4ad11d03a58980123717a485b7cb2e1de5e44`. The blind geometry
packet was frozen at `24e1b68a498a8a5218c681d4e2829d05e172315a6a4f12b1a9ede2ef0814300f`
before conditioning. This is advisory receiver-local mathematics pending main
adjudication. `automatic_promotions = 0`. The product proposal's first origin
is a manual root suggestion after the blind packet, not blind discovery.

## 1. The actual cycle and the question being answered

Let `S_a=Km(E_a x E_a)` be the smooth projective Kummer K3 from Theory322,
where `E_a: w^2=x(x-1)(x-a)` and `a` is outside `{0,1,-1}`. Retain its
elliptic model

    y^2=t(x-1)(x-t)(x-a)(ax-t).

At `t=1`, the resolved fibre is an `I2` with strict rational component `D_a`
and exceptional rational component `E_a`. On their normalizations use

    x=(a u^2-1)/(u^2-a), z=u(a^2-1)/(u^2-a), y=(x-1)z,
    [Xi:Y:T]=[1:i(a-1)v:1-v^2].

The two attachments are `u=i <-> v=-1` and `u=-i <-> v=1`. Thus

    xi_(a,m)=m(D_a,(u-i)/(u+i))+m(E_a,(v-1)/(v+1))             (1)

is closed in `CH^2(S_a,1)_Q`; its two divisors cancel. No numeric parameter
is asserted to have nonzero regulator merely because its elliptic curve has
no CM. This work computes the actual degeneration of (1), specifies its
regulator integral and unresolved period, and transports it by actual
correspondences to a sixfold.

## 2. Exact degeneration of the supplied functions at a=-1

Put `epsilon=a+1`. The normalization of `D_a` is the projective conic

    C_a: z^2=(x-a h)(a x-h) in P^2_[x:z:h].                (2)

On `h=1`, its generic inverse is `u=z/(x-a)`. Consequently the *same*
function in (1), not a newly chosen loop generator, is

    f=N/D,  N=z-i(x-a), D=z+i(x-a),
    N D=epsilon (x-a)(x-1).                               (3)

At `epsilon=0`, (2) is the union of the two lines

    C_plus: z=i(x+h),  C_minus: z=-i(x+h).

At their generic points `x+1` and `x-1` are units. On `C_plus`, D is a
unit, so (3) gives `ord_(C_plus)(f)=1`. On `C_minus`, N is a unit, giving
`ord_(C_minus)(f)=-1`. The order is exactly one, not just a nonzero order.

There is one new singular point of the conic's total surface at
`(x,z,epsilon)=(-1,0,0)`. Set `r=x+1`. Its equation is

    z^2+r^2-epsilon^2-epsilon*r^2+epsilon^2*r=0.           (4)

The quadratic part has rank three. Blowing up this ordinary double point
resolves the conic surface; its exceptional conic is
`zbar^2+rbar^2-epsilonbar^2=0`. Both N and D have order one along this
exceptional divisor, since their initial linear forms
`zbar +/- i(rbar-epsilonbar)` are nonzero functions on that irreducible
conic. Therefore f has vertical order zero there. The two central strict
lines are separated by this new exceptional curve `E_new`. The original
exceptional component `E_old` at `x=1` is a smooth family through `a=-1`:
`i(a-1)` is a unit. Its function g has order zero along the central fibre.

These charts exhaust the vertical components. At infinity the two points
`[1: +/- i:0]` are smooth and distinct, so there is no extra component.
Resolving the moving node `(x,t)=(a,a^2)` of the elliptic model restricts to
the A1 resolution (4): on `t=1`, the blowup ideal `(y,x-a,t-a^2)` becomes
`(z,r-epsilon,1-a^2)=(z,r,epsilon)` near `a=-1`, since `x-1` and `a-1`
are units. Thus this is the actual Kummer resolution restricted to the
conic surface, not a replacement resolution chosen only from its graph.
Together with `E_old`, the central fibre is the
four-cycle with cyclic order

    E_old, C_plus, E_new, C_minus.

Thus localization for the smooth projective K3 family gives the actual
boundary of (1):

    partial xi_(a,m)=m beta,
    beta=[C_plus]-[C_minus] in CH^1(S_-1).                 (5)

Every component is a smooth rational curve on a K3 and hence has square
`-2` by adjunction. Opposite components are disjoint. Consequently

    beta^2=-4,   beta.C_plus=-2.                          (6)

For `m!=0`, (5) is non-torsion even in cohomology. The finite companion
checks (3), the nondegenerate quadratic part, the `I4` intersection matrix,
all vertical valuation coefficients, and (6). Those checks support the
written chart/gluing proof; they are not a formal verification of resolution
theory. Reversing both component functions changes the sign of (5); reversing
only one destroys the generic cycle closure. Multiplying one component by
a parameter-dependent constant can add specialization of an old divisor;
it does not change the loop class modulo the divisor-times-unit subgroup.

This is a receiver-local refinement of Asakura's nonzero-boundary mechanism,
not a new proof of the deep admissible-normal-function theorem. Its main
theorem and proof Step3 give, with their hypotheses, a nontrivial regulator
extension and a logarithmic singular term near this degeneration. The
source's general-parameter conclusion remains source-scoped.
[Asakura, 1402.0074v2](https://arxiv.org/abs/1402.0074v2)

## 3. A fully specified cut cycle and the remaining membrane integral

Use the logarithm with argument in `(-pi,pi)`, cut along the negative real
axis. Orient that axis from `-infinity` to `0`. For real `a>1` (in particular
the checked fixture `a=3`), the cut on D is parameterized without denominator
zeros by `u=i s`, `-1<=s<=1`:

    x=(a s^2+1)/(s^2+a),
    z=-i s(a^2-1)/(s^2+a), y=(x-1)z, t=1,
    f=(s-1)/(s+1).                                      (7)

It runs from `P_minus` to `P_plus`. The cut on E is `v=s`, with the same
negative real function `(s-1)/(s+1)`, but it runs from `P_plus` to `P_minus`
by the actual attachment. Their sum `gamma_a` is a closed integral 1-cycle
on the resolved K3. Since `H_1(S_a,Z)=0`, choose an integral membrane
`Gamma_a` with boundary `gamma_a`. Different choices differ by an integral
2-cycle. Existence of this membrane is proved; its period is not evaluated.

For a closed test 2-form `omega` in `F^1`, the n=1 KLM formula in its
explicit homological Tate normalization gives the functional

    AJ(xi_(a,m))(omega) = m/(2*pi*i) *
      [ integral_(P1_u minus cut) log((u-i)/(u+i))*nu_D^*omega
       +integral_(P1_v minus cut) log((v-1)/(v+1))*nu_E^*omega ]
      -m*integral_(Gamma_a) omega,                       (8)

modulo the periods in that same normalization. Here `nu_D` and `nu_E` are
the actual resolved maps above. Switching logarithm conventions requires
the matching membrane/sign adjustment. Formula (8) is the source's
branch-fixed n=1 formula applied to the actual closed cycle, rather than
a generic symbol named "regulator".
[Kerr--Lewis--Muller-Stach, math/0409116v1, Section4 example](https://arxiv.org/abs/math/0409116v1)

The holomorphic K3 form has the explicit affine expression

    Omega_a=dx wedge dt/y.

Indeed the product elliptic form `dx1 wedge dx2/w` becomes precisely this
expression under `x=x1, t=x1*x2, y=w*x1`. It extends over the Kummer
resolution. Its pullback to either rational curve is zero by type and
dimension, so (8) reduces to

    AJ(xi_(a,m))(Omega_a)=-m*integral_(Gamma_a) dx wedge dt/y.  (9)

This removes both logarithmic curve integrals for this test form, but does
not compute the membrane period or its rational period ambiguity. A
nonzero complex number before quotienting by periods would not alone be
a certificate. For the indecomposable quotient one must also project away
divisor-times-unit regulators. Holomorphic forms annihilate divisor
classes, but testing only (9) need not detect every nonzero real regulator.
The full functional (8), projected to the required transcendental receiver,
is the general remaining input.

The exact detector residual is therefore either:

* a rigorous computation of (8)/(9), with its membrane, period lattice and
  decomposable quotient, proving nonzero at a named parameter; or
* an effective neighborhood and analytic bound on the holomorphic remainder
  in the source's logarithmic normal-function expansion, together with a
  controlled nonzero projected residue coefficient.

The second route is now attached to the explicit residue `m beta`, whose
central square is `-4m^2`, rather than to an unspecified nonzero boundary.
For a scalar projected functional `b(a)=m c(a) log|epsilon|/pi+r(a)`, bounds
`|c(a)|>=c0>0` and `|r(a)|<=M` on a declared neighborhood would give the
checkable sufficient condition `|m| c0 |log|epsilon|| > pi M`. None of
`c0`, M or an effective neighborhood is certified here. No service accepts
user-asserted bounds as an analytic certificate. Non-CM at a=3 still does
not decide (8).

## 4. An actual sixfold, nondivisor primitive class and correspondences

Let Q be the exact split quadric fourfold from Theory322, with actual
disjoint planes A and B. Its integral Chow relations include

    A^2=B^2=[point], AB=0, h^2=A+B,
    h A=h B=[line], eta=A-B, h eta=0, eta^2=2[point].     (10)

For any admissible a, put `Y_a=S_a x Q`, with projections p to S and q to Q.
This is a smooth projective sixfold. It is non-Tate: pullback embeds the
nonzero holomorphic 2-form of S, and `H^(2,0)(Y)=H^(2,0)(S)` is one
dimensional. Fix any ample integral divisor ell on S and set
`L=p^*ell+q^*h`, which is ample. The named codimension-two class
`e=q^*eta` is nonzero, and

    L^3 e=0                                               (11)

already in Chow: terms containing h kill eta, while `ell^3=0` on S.
Thus its cohomology is primitive in degree4 on this dimension6 receiver.
It lies outside the full divisor-product span: restriction along
`{s} x Q -> Y` sends every divisor to a multiple of h but sends e to eta,
which is not a multiple of h^2. This argument excludes all divisor products,
not merely a selected list. No effectiveness claim is made for signed eta.

The higher construction is literally external product of cycles:

    I: CH^2(S,1)_Q -> CH^4(Y,1)_Q,  I(xi)=p^*xi . q^*eta,
    R: CH^4(Y,1)_Q -> CH^2(S,1)_Q,
       R(z)=(1/2)p_*(z . q^*eta).                       (12)

On the supplied function-cycle it consists of four actual products of
the two resolved support curves with A and B, with signs `m,-m,m,-m`.
Their codimension is three as supports in Y; attaching one function gives
higher-Chow codimension four and level one. Boundary cancellation holds on
each marked plane. Proper pushforward lowers codimension by four, so the
degrees in R are `4+2-4=2`, not an informal equality of dimensions.

Projection formula and (10) give

    R I(xi)=(1/2) xi . p_*q^*(eta^2)=xi.                 (13)

These are algebraic pullback/product/pushforward operations, not cohomology
profiles. Equivalently I is the correspondence `Delta_S x eta` of
codimension4 on `S x Y`; R is its transposed correspondence divided by2.
Their composition is `Delta_S` in Chow. The idempotent `I R` is the actual
correspondence `Delta_S x (eta x eta)/2` on `Y x Y`, after the evident
factor reordering. Its Q-middle matrix is
`(1/2)[[1,-1],[-1,1]]` and is idempotent.

The symmetric retraction/projector has denominator two. This is not an
absolute integral-splitting obstruction: with the marked plane A retained,

    R_A(z)=p_*(z . q^*A),  R_A I=id                     (14)

is an integral left inverse because `eta.A=1`. The analogous B choice
needs a minus sign. The asymmetric middle projector is
`[[1,0],[-1,0]]`. It is not the self-adjoint eta-orthogonal projector and
does not erase the index-two obstruction for the symmetric `h^2/eta`
decomposition. Swapping A and B changes eta, I and R by signs, but preserves
the symmetric projector `I R`; the marked retraction requires the retained
choice of A and is not intrinsic under that swap. Retaining both routes
prevents a false universal denominator
claim; the literal service implements (12) over Q and rejects integral
relabelling of that symmetric projector.

## 5. Indecomposable quotients, regulators and precise scope

For a smooth connected projective variety T, write

    Dec^p(T,1)_Q = image(CH^(p-1)(T)_Q tensor C^* -> CH^p(T,1)_Q).

The maps (12) preserve these exact decomposable subgroups in both
directions. For a divisor D on S and a constant unit u,
`I(D.u)=(p^*D.q^*eta).u` is a codimension-three ordinary cycle times u.
Conversely, for `Z` of codimension three on Y,

    R(Z.u)=[(1/2)p_*(Z.q^*eta)].u,

whose bracket has codimension one on S. Thus (13) descends to a split
injection on these indecomposable quotients. The argument concerns the
divisor/ordinary-cycle-times-unit quotient, not an unspecified quotient by
all possible products of higher cycles.

The regulator's source-scoped push/pull and product compatibility gives
the analogous split injection modulo decomposable regulator images,

    H_D^3(S,Q(2))/Dec_reg -> H_D^7(Y,Q(4))/Dec_reg,

with R lowering Deligne degree by four after multiplication by the
codimension-two eta class. Consequently any source-certified general-a
indecomposable regulator of xi transports to I(xi). No new numeric
nonvanishing follows. The localization boundary also transports:

    partial I(xi_(a,m))=m beta x eta in CH^3(Y_-1)_Q.

Applying the ordinary version of R gives back `m beta`, so this is nonzero
for `m!=0`. This supplies an actual higher-dimensional non-Tate detector
carrier and correspondence retraction, while the raw quadric alone retains
its old higher indecomposable-quotient obstruction.

No map to the native octic, Weil receiver, or old ordinary Deligne-zero
class is constructed. The same-receiver standing Hodge obligations remain
open. Primitive ordinary class, closed higher cycle, nonzero degeneration,
fixed-parameter regulator nonvanishing and transport to a requested old
receiver are five distinct assertions.

## 6. Companion and authority

`apoly/theory323_hodge.py` implements strict literal product, degeneration
and branch-fixed detector fixtures. It imports the inherited actual quadric
and resolved-cycle checkers because those results are necessary inputs to
the new proof. It checks the Chow-ring primitive annihilator and both
marked/symmetric finite projector identities, explicit signed product
supports and boundary, conic polynomial identity, A1 quadratic form,
central intersection pairing and rational cut samples. Unknown fields,
changed degrees, missing components, denominator/branch/orientation changes,
unbounded/malformed rationals and injected analytic claims are rejected.

The detector reports the explicit membrane residual and always returns
`regulator_nonzero_at_supplied_parameter_certified=false`. Source results
retain source-scoped authority; geometry and correspondences are written
receiver-local proofs with finite exact companions, not Lean theorems.
