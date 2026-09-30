# Theory332 — actual analytic Kummer polar split and nonexact counterterm

Fresh conditioned native-mathematics/exact-source role, after the blind packet
`theory332-blind-sentinel.json` was frozen (SHA256
`bf0b1eb246fb2ff75c4f13e5428bd33684962bf49fc41b8ed4ba1965e6d3cb58`).
Baseline `4a3a41c7d6ed9fcf1dfef2fe1c0e2e4df70e65f7`; baseline-manifest
SHA256 `a1aebff15c8d4d9c864e939717986a14c9f5e41a10a3ec174ee83af81848aab3`.
This is an advisory receiver-local construction, with main-agent adjudication
required. `automatic_promotions=0`. No inherited evidence, corpus mirror,
atlas or grammar is changed by this role.

## 1. Scope, actual receiver and analytic factorization

Retain Theory331's actual regular-locus chart of the resolved Kummer surface,
the actual paired elliptic square roots, negative-axis branch, increasing-s
cut orientation and Eold attachments. Fix `0<|a+1|<1/8`, `Im(a)>0`, and

`F_a(x)=x(x-1)(x-a)`, `r=a(1-a)`, `q=sigma²`,
`X(q)=(a q+1)/(q+a)`, `Y(q)=1/X(q)`,
`x1=X(q)+nu`, `x2=Y(q)`, `w2=w2(sigma)`.

The inherited chart is `Psi(sigma,nu)=(x1=X(sigma²)+nu,w2=w2(sigma))`,
with Jacobian `-w2'(sigma)` nonzero after local shrink. Its radius is not
effective or uniform near `a=-1`; this is not a global tube or endpoint chart.
At `nu=0`, `w1(X)w2=y/X`, where

`y=i sigma(a-1)²(a+1)(1-q)/(q+a)²`.

Because `F_a(1/a)!=0`, there is a **unique analytic germ**

`R(q,nu)=w1(X(q))/w1(X(q)+nu)`
`        =sqrt(F_a(X(q))/F_a(X(q)+nu))`, `R(q,0)=1`.

This quotient uses the same inherited nonzero w1 branch. It is not a freely
chosen square root. Shrink a product bidisc until its denominators are
nonzero. An explicit admissible normal disc at `q=0` is

`|nu|<min(|1/a|,|1/a-1|,|1/a-a|)/4`.

The all-normal-germ result below is proved from these analytic expressions
on a bidisc; finite jets or cut samples alone would not prove it.

Retain the **actual** ambient meromorphic primitive

`beta=r H(f(x1)dx2-f(x2)dx1)/(w1 w2)`,
`f(x)=x(x-1)/(2(x-a))`,
`H=(2a-1)/(a(a-1))+(3/2)(1/(x1-a)+1/(x2-a))`.

Define analytic germs

`M(q,nu)=3(a q+1)/(2(1-a²))`
`        +q((2a-1)/(a(a-1))+3/(2(X(q)+nu-a)))`,

`U(q,nu)=i a R M/(a+1)`
`        *[1-2q(a+1)(q+a)f(X(q)+nu)/((1-q)(a q+1))]`,

`V(q,nu)=i a(q+a)² R M/[2(a-1)(a+1)²]`.                 (1)

Then the exact actual-form identity is

`beta=sigma^-4 U(sigma²,nu) d sigma`
`     +sigma^-5 V(sigma²,nu) d nu`.                     (2)

For a direct derivation use `Y-a=q(1-a²)/(a q+1)`,
`f(Y)=-(q+a)(1-q)/(2q(a+1)(a q+1))`,
`X_q=(a²-1)/(q+a)²`, `Y_q=(1-a²)/(a q+1)²`, and
`1/(w1(X+nu)w2)=R X/y`. Substitution gives the normal expression in (1).
For the tangential expression, the `-f(Y)X_sigma` term is
`i a H R/[q(a+1)]`, and the `f(X+nu)Y_sigma` term is
`-2 i a H R(q+a)f(X+nu)/[(1-q)(a q+1)]`; combining them gives U.
This independently proves the parity and pole-order bounds, not only along
the cut: beta_sigma is even with pole order at most4, beta_nu is odd with
pole order at most5, for every normal coordinate in the chosen analytic germ.

## 2. Explicit coefficient germs, with all normal dependence retained

Write `c=1/a`, `t=c+nu`, `R0(nu)=R(0,nu)`, and

`ell(t)=F_a'(t)/(2F_a(t))=(1/t+1/(t-1)+1/(t-a))/2`,
`ell'(t)=-(1/t²+1/(t-1)²+1/(t-a)²)/2`,
`x_1=(a²-1)/a²`, `x_2=-(a²-1)/a³`,
`r_1=x_1(ell(c)-ell(t))`,
`r_2=x_2(ell(c)-ell(t))`
`    +(x_1²/2)(ell'(c)-ell'(t)+(ell(c)-ell(t))²)`,
`m_0=3/(2(1-a²))`,
`m_1=3a/(2(1-a²))+(2a-1)/(a(a-1))+3/(2(t-a))`,
`m_2=-3x_1/(2(t-a)²)`,
`h_0=2a(a+1)f(t)`, `D=i a/(a+1)`,
`C=i a/[2(a-1)(a+1)²]`.

Here `R=R0(1+r_1 q+r_2 q²+O(q³))` and
`M=m_0+m_1 q+m_2 q²+O(q³)`, from ordinary convergent analytic Taylor series.
Thus the following formulas are explicit **functions of nu**, not values
assigned to a finite set of normal samples:

`A[-4]=R0 D m_0`,
`A[-2]=R0 D(m_1+m_0 r_1-m_0 h_0)`,
`B[-5]=R0 C a² m_0`,
`B[-3]=R0 C(a²m_1+2a m_0+a²m_0 r_1)`,
`B[-1]=R0 C[a²m_2+2a m_1+m_0`
`              +(a²m_1+2a m_0)r_1+a²m_0 r_2]`.         (3)

Because `R0'=-ell(t)R0`, the required nu derivatives are

`A[-4]'=-ell(t) A[-4]`,
`A[-2]'=R0 D[-3/(2(t-a)²)-m_0 x_1 ell'(t)`
`                    -2a(a+1)m_0 f'(t)`
`                    -ell(t)(m_1+m_0r_1-m_0h_0)]`,     (4)

where `f'(t)=((2t-1)(t-a)-t(t-1))/(2(t-a)²)`.
The prime is the actual derivative of the coefficient germ, including R0;
omitting the root-germ derivative gives incorrect curvature and normal poles.

At nu=0, R0=1 and (3) reproduces exactly Theory330's cut coefficients
`A[-4]=i c[-4]`, `A[-2]=i c[-2]`, and Theory331's three normal coefficients
`B[-5],B[-3],B[-1]`. The entire tangential cut restriction remains the inherited
four-term Laurent polynomial, not only its principal part.

## 3. Construct the nonexact counterterm and prove removability

Integrate only the tangential principal part:

`Q(sigma,nu)=-A[-4](nu)/(3sigma³)-A[-2](nu)/sigma`.

Then `d_hol Q` has the desired tangential poles but normal coefficient
`-A[-4]'/(3sigma³)-A[-2]'/sigma`. Define

`N[-5]=B[-5]`,
`N[-3]=B[-3]+A[-4]'/3`,
`N[-1]=B[-1]+A[-2]'`,
`eta=(N[-5]/sigma⁵+N[-3]/sigma³+N[-1]/sigma)d nu`.       (5)

The counterterm `T=d_hol Q+eta` is precisely the full coordinate principal
part of beta. Equations (2)–(5) show

`beta_reg=beta-d_hol Q-eta`
`        =[(U-U(0,nu)-q U_q(0,nu))/q²]d sigma`
`         +sigma[(V-V(0,nu)-q V_q(0,nu)`
`                          -(q²/2)V_qq(0,nu))/q³]d nu`. (6)

Both quotients in brackets extend analytically at q=0. To see this without
a formal-series extrapolation, Taylor's integral remainder gives the first
quotient as `integral_0^1 (1-u) U_qq(uq,nu) du`, and the second as
`(1/2)integral_0^1 (1-u)² V_qqq(uq,nu) du`. Each is jointly analytic on a
smaller product bidisc. Consequently (6) is a genuine holomorphic one-form
across the actual divisor, hence a smooth local form and ordinary current.
Its cut pullback near zero is exactly the inherited regular core
`i(c[0]+c[2]s²)ds`; eta itself pulls back to zero on nu=0.

This counterterm is genuinely nonexact:

`d_hol eta=(-5N[-5]sigma^-6-3N[-3]sigma^-4`
`                              -N[-1]sigma^-2)d sigma wedge d nu`. (7)

The leading coefficient never vanishes in the germ since

`N[-5]=-3 i a³ R0/[4(a-1)²(a+1)³] !=0`.

Thus T and eta cannot be locally scalar exact on the punctured chart. At
nu=0, the leading coefficient in (7) is exactly Theory331's
`15 i a³/[4(a-1)²(a+1)³]`, so no inherited curvature obstruction is erased.

More strongly, (7) is **all** the negative Laurent part of the actual
curvature. Direct differentiation gives

`d_hol beta=partial_sigma(beta_nu)-partial_nu(beta_sigma)`
`           =-5B[-5]sigma^-6`
`            +(-3B[-3]-A[-4]')sigma^-4`
`            +(-B[-1]-A[-2]')sigma^-2 + holomorphic terms`,

with the common wedge `d sigma wedge d nu`. Hence

`d_hol beta_reg=d_hol beta-d_hol eta`                    (8)

is holomorphic, with every changed pole coefficient recorded exactly. This
is smoothing **with a changed curvature**, not a workaround to scalar-exact
smoothing or preservation of the original Picard–Fuchs right-hand side.

An optional smooth cutoff chi, equal1 on a smaller neighborhood and varying
only away from sigma=0 in the chosen tube, yields
`beta-d(chi Q)-chi eta`; it is smooth in that neighborhood and has curvature
`d beta-chi d eta-d chi wedge eta`. This records the transition term too.
No global patching, uniform radius, endpoint compatibility, coordinate-
independent finite part, ambient period or canonical gauge is inferred.

## 4. Principal-value currents: specify and preserve every contact term

The holomorphic regularized form in (6) gives an ordinary current without a
regularization choice. A different, explicitly declared diagnostic is the
**circular principal-value convention** in the transverse complex sigma
plane, with Euclidean area, complex-chart orientation, and

`dbar(1/sigma)=pi delta_0 dbar sigma`.

Define `PV(sigma^-k)=(-1)^(k-1)/(k-1)!`
`                     *partial_sigma^(k-1)PV(1/sigma)`.
This defines a distribution on every smooth compactly supported test;
`PV(1/sigma)` is locally integrable, and distributional derivatives are
continuous on the test-function space. Equivalently the circular puncture
limit for sigma^-k exists: expand the test function in sigma,barsigma through
degree k-2; its potentially divergent angular modes have zero angular
integral, and the remainder contributes an integrable radial power. Boundary
integration by parts then gives the derivative definition above. A cutoff
equal1 near the origin can make the monomial tests compactly supported.

Therefore

`dbar PV(sigma^-k)=pi (-1)^(k-1)/(k-1)!`
`                          *partial_sigma^(k-1)delta_0 dbar sigma`. (9)

The action is `partial_sigma^m delta_0(phi)=(-1)^m`
`partial_sigma^m phi(0)`, not pointwise evaluation of a divergent function.
On `phi=sigma^j barsigma^l` near zero it is zero unless `j=m,l=0`, when
it is `(-1)^m m!`. Formula (9) is a locally reconstructed distribution
identity in the declared convention; it is not an imported KLM cocycle.
For a compactly supported test form on the actual four-real-dimensional
chart, expand into coordinate wedge components and apply these distributions
to their smooth coefficients in sigma, then integrate the resulting
sigma=0 derivatives in the nu plane with the declared wedge orientation.
Compact support gives uniform bounds on the needed derivatives, so this
defines every test-form pairing, not only monomial or cut tests.

With analytic nu coefficients, all divisor contributions to `d[PV beta]`
are retained:

`R_beta=pi[-A[-4]/6 partial_sigma³delta_0-A[-2]partial_sigma delta_0]`
`                      *dbar sigma wedge d sigma`
`       +pi[B[-5]/24 partial_sigma⁴delta_0`
`              +B[-3]/2 partial_sigma²delta_0+B[-1]delta_0]`
`                      *dbar sigma wedge d nu`.         (10)

Thus `d[PV beta]=PV(d_hol beta)+R_beta`. For eta, replace the three B
coefficients in the normal line of (10) by N and omit the tangential line.
For the scalar Q,

`dbar PV(Q)=pi[-A[-4]/6 partial_sigma²delta_0-A[-2]delta_0]dbar sigma`. (11)

The two superficially similar subtraction schemes consequently differ:

`PV(beta)-PV(d_hol Q)-PV(eta)=[beta_reg]`,
`PV(beta)-d(PV(Q))-PV(eta)=[beta_reg]-dbar PV(Q)`.         (12)

The second uses a *distributionally exact* first subtraction and has the
explicit supported residual (11); silently identifying it with the smooth
first scheme would lose contact terms. The ordinary smooth current has no
remaining polar contact term, but only because the meromorphic principal
part and its current residues have both been subtracted with the declared
scheme. Changes of distributional extension can add divisor-supported
counterterms; no canonical coordinate-independent finite part is asserted.

## 5. Exact companions, hostiles, corpus and successor

`apoly/theory332_pole.py` exposes strict `fixture(mode)`/`receive_packet`
services for `counterterm` and `current`. Every coefficient is returned as
an exact Gaussian rational **divided by the same R0 germ**, with its squared
value and analytic normalization retained. A rational normal slice is an
evaluation of (3)–(4), not a proof by sample extrapolation.

The14 tests independently reconstruct the actual two-variable product in a
`q^<=2 epsilon^<=1` algebra, including the square-root ratio's derivative;
check actual-sheet identities off the cut; match all inherited polar
coefficients and leading curvature; check both Q/eta principal parts and all
three curvature coefficients; and test derivative-of-delta actions, strict
branch/domain/curvature/current/authority rejection and non-aliasing.

Read-only source intake and the orthogonal historical reopening are pinned
in `theory332-pole-corpus.md/json`. KLM's all-test-form current requirement,
branch and proper real-cut/face intersections remain source-scoped guards,
not consequences of this local smoothing. The strongest successor is an
actual overlap/global patching and moving-boundary comparison that retains
both (7) and (10)–(12), then proves compatibility with the fixed raw regulator
and F2/Tate/period gauge. This packet does not provide that adapter or prove
general Hodge, a KLM regulator, or a global Picard–Fuchs forcing formula.

The corpus role ran; blind/conditioned halo integration and trajectory-policy
adjudication remain main-agent work. All four broad standing gates remain
open; the local classical-Hodge obligation is narrowed, not discharged.
