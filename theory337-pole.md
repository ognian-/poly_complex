# Theory337 — actual Abel-current heat coefficient and first Mellin residue

Baseline `9e06002200d13e8e014ff57dd8d13ed7409696e6`. Necessary inputs are
the actual current germs and marked-star adapter of Theory332–335, and the
same Abel coordinate map, supplied Dirichlet realization and all-mode scale
of [Theory336](theory336-pole.md). Root questions were frozen in
`theory337-scope-plan.json`; its prospective six contacts were frozen in
`theory337-source-probes.json` before this constructor code. This native
attacker's packet is advisory until root-local adjudication;
`automatic_promotions=0`. It is not an independent repetition of its own
later source-reader role.

Necessary input pins: `theory336-pole.md` SHA256
`db862ce1f25a47f994c3297b08f5952d5e9e3250ecd192e417cce358a047ba9a`,
`apoly/theory336_pole.py` SHA256
`06b06980af6d06c853a75d41805922c8e975f078fee34b03210a04df55bb814d`,
and its test file SHA256
`3549fbe81c9439c1575221ba9027e2ab4dcbb020d0bfbf86f7d1276a25df5462`.
The prospective source-probe snapshot SHA256 is
`3ae2b72ccd2a082a4e5a509cd2ede08236b805d6d08ec2c676843ceaf46302d6`.

Scope: retain the **same actual** free pole chart of `S_a`, Abel isometry,
operator `A_q=1+Friedrichs(connection Laplacian)`, all-component Dirichlet
boundary realization, inherited circular-PV currents and marked coordinate
star. Prove an operator-specific leading heat coefficient, a remainder and
the first Mellin residue. The cutoff integrals remain symbolic. No effective
chart radius, numerical heat constant or solution, global Kummer metric,
cycle, regulator, old-A1 identification or old `Hminus1` gate is supplied.
Finite exact companions do not prove the analytic remainder.

## 1. Preserve the full forcing before extracting its top jet

Write `z=(Re sigma,Im sigma,Re nu,Im nu)` and actual parallel Abel coordinates
`Y=(Re zeta,Im zeta,Re tau,Im tau)=(x,u)`. Theory336 constructs

```text
d zeta=alpha2(sigma) d sigma, alpha2(0)=1,
d tau=alpha1(sigma,nu)(d nu+X_sigma d sigma),
alpha1^2=F_a(1/a)/F_a(X(sigma)+nu), alpha1(0,0)=1,
g_a=|d zeta|^2+|d tau|^2,
Omega=(-L,L)^4, with closed Omega inside the actual Abel image.
```

`L>0` is existence-selected and a-dependent. The original normal divisor is
`D={sigma=0}={zeta=0}`. Its tangent Abel map is
`t(nu)=tau(0,nu)`, with derivative

`r(nu)=t'(nu)=alpha1(0,nu)=R0(nu)`,
`r^2=F_a(1/a)/F_a(1/a+nu)`, `r(0)=1`.                 (1)

These are the same analytic roots, fixed by the actual Abel differential
and inherited sheet; they are not independent square-root choices. Shrink
the chart, as already allowed, so `r` and the tangent map are invertible.
The positive orientation gives `du=|r|^2 dnu`, where both measures are real
two-dimensional Lebesgue measure.

Retain a nonzero `rho in C_c^infinity` of the actual nu chart and a normal
cutoff identically1 near the divisor over its support, with total support
strictly inside Omega. For `q=1,2`, let `J_A=dY/dz` and
`K_q=exterior_q(J_A^T)`. The **entire** distribution is defined by

`F_Y(w)=F_z(A^*w)=sum_I <f_z,I, conjugate[(K_q w) o A]_I>`. (2)

Here `F_z` is exactly the inherited current acting on
`star_flat,z(conjugate v)`. Equation (2), not a newly computed PV in zeta,
retains every derivative of the form adapter and every nonlinear test-chain
term. For example the full inherited contacts are

```text
R_Q=pi[-A[-4]/6 partial_sigma^2 delta-A[-2]delta] dbar_sigma,
H=pi[-A[-4]/6 partial_sigma^3 delta-A[-2]partial_sigma delta]
       d_sigma wedge dbar_sigma
 +pi[A[-4]'/6 partial_sigma^2 delta+A[-2]'delta]
       dbar_sigma wedge dnu.
```

All displayed coefficient germs, including their derivatives, remain in
(2). The selected forcing is `rho H`, not silently `d(rho R_Q)`;
`d(rho R_Q)=rho H+d rho wedge R_Q` remains the transition formula.

The chain rule in (2) expresses the force as a finite sum of normal and
tangent test derivatives along `x=0`. Integrate each tangent derivative by
parts in the compact tangent support. It then has the exact coefficient
representation

`F_Y=sum_(|alpha|<=J) partial_x^alpha delta_0(x) tensor a_alpha(u)`,
`a_alpha in C_c^infinity(R^2_u;C^binom(4,q))`.          (3)

No lower coefficient in (3) is set to zero. This representation follows
from the actual finite-order distribution and smooth maps, not from a
central finite jet or an abstract order label. Since `zeta_sigma=1` and
`tau_sigma=0` all along D, the highest normal derivative is still the
inherited holomorphic `partial_zeta^J`, with `J=0,2,3` for ordinary divisor,
R_Q and H. Derivatives of K or higher derivatives of the map reduce the
normal order. Tangent integrations by parts do not raise it.

## 2. Full-divisor top normalization, including form and density factors

Along D the real Jacobian is block diagonal: normal Id and tangent
realification of r. Thus the normal one- and two-form rows of K are Id on
their respective normal wedges. This fact holds for every nu, not only at
the center. Put

`a4=A[-4](nu)/r(nu)=-3 i a/[2(a-1)(a+1)^2]`,
`c(u)=-pi*a4*r(nu)*rho(nu)/(6|r(nu)|^2)`, `u=t(nu)`.    (4)

The inherited `A[-4]` is exactly `a4 R0`; a4 is nonzero in the supplied
`0<|a+1|<1/8, Im(a)>0` sector. The top Abel-frame coefficients are

```text
ordinary: B_D(u)=rho(nu)/|r(nu)|^2 * dY_0 wedge dY_1,
R_Q:      B_R(u)=c(u)*(dY_0-i*dY_1),
H:        B_H(u)=-2i*c(u)*dY_0 wedge dY_1.
```

The factor `-2i` is the actual orientation identity
`d sigma wedge dbar_sigma=-2i dRe_sigma wedge dIm_sigma`;
the R vector has squared wedge norm2, not1. Tangent density in (4) is
indispensable even though the top form rows are normal.

Define the unevaluated positive quantities

`T=int_R2 |rho(nu)|^2 dnu`,
`W=int_R2 |rho(nu)|^2/|r(nu)|^2 dnu`.                  (5)

They are finite and strictly positive because rho is nonzero, compactly
supported and r is smooth nonvanishing. Changing tangent variables gives

```text
int |B_D(u)|^2 du = W,
int |B_R(u)|^2 du = pi^2*|a4|^2*T/18,
int |B_H(u)|^2 du = pi^2*|a4|^2*T/9.                  (6)
```

For R/H the squared Abel root cancels: `|r|^2` from tangent measure cancels
`|r|^-2` in the top vector square. This is a full-divisor identity with a
nontrivial marked adapter, not a cast of Theory334's unchanged flat norm.
For the ordinary divisor the nontrivial W weight remains. The existing
constant unit phase of the second Abel differential is already fixed by
Theory336's derivative1 normalization and is not changed here.

## 3. Euclidean heat coefficient and a one-power remainder

Use the same real Fourier convention as Theory334:
`hat f(k)=int exp(-ik.Y)f(Y)dY`, inverse factor `(2pi)^-4`.
For (3), put

`P_J(u,xi)=sum_(|alpha|=J) (i xi)^alpha a_alpha(u)`.      (7)

The vector norm is in the orthonormal parallel increasing real q-wedges.
First consider the whole-space mass-shifted heat energy
`E_0(t)=||exp[-t(1-Delta)/2]F_Y||_L2(R4)^2`. For `t>0` its Fourier formula
is absolutely convergent because normal symbols are finite polynomials and
every tangent coefficient is Schwartz in Fourier space:

```text
E_0(t)=e^-t*(2pi)^-4*int exp[-t(|xi|^2+|eta|^2)]
                  *||sum_alpha (i xi)^alpha hat a_alpha(eta)||^2 dxi deta.
```

Expand the finite square and rescale `xi=t^-1/2 v`. For a pair alpha,beta
the factor is `t^-1-(|alpha|+|beta|)/2`, a fixed Gaussian polynomial moment,
and the tangent pairing
`(2pi)^-2 int exp(-t|eta|^2) hat a_alpha conj(hat a_beta)deta`.
The latter equals `int a_alpha conj(a_beta)du+O(t)`: use
`|exp(-t|eta|^2)-1|<=t|eta|^2` and the integrability of the Schwartz product.
The estimate is valid componentwise for its finite vector sums.

Every normal Gaussian moment with odd total degree is zero by
`v -> -v`. In particular, top/lower cross terms of degree `2J-1` vanish,
even though the full lower normal jets may no longer be holomorphic.
All remaining lower pairs have degree at most `2J-2`, hence are
`O(t^-J)` for `0<t<=1`. Top tangent corrections and `e^-t-1` contribute
the same bound. When `J=0` there are no lower pairs and the top correction
is simply `O(1)`. Therefore

`E_0(t)=C*t^(-J-1)+O(t^-J)`,
`C=(2pi)^-2 int_du int_R2 exp(-|v|^2)||P_J(u,v)||^2 dv`. (8)

This proves the proposed leading symbol formula with its exact Fourier
normalization, rather than using it as an assumption. C is strictly
positive whenever the nonzero top coefficient polynomial is nonzero on
a positive-measure tangent set; the actual B vectors satisfy this guard.

For the actual holomorphic derivative, its symbol is
`m(v)=(i v_1+v_2)/2`, `|m(v)|=|v|/2`. Polar coordinates give

`int_R2 exp(-|v|^2)|m(v)|^(2J)dv=pi*J!/4^J`.           (9)

Thus `C=J!/(4^(J+1)pi)*int |B(u)|^2du`. Using (6),

| Actual forcing | J | Exact symbolic leading C |
| --- | ---: | --- |
| ordinary divisor | 0 | `W/(4pi)` |
| R_Q | 2 | `pi*|a4|^2*T/576` |
| H | 3 | `pi*|a4|^2*T/384` |

These are actual-current leading coefficients for the declared operator
and test adapter. They are not evaluated numerical constants, because rho,
T and W were not numerically supplied. All lower contact coefficients
remain in E_0 and affect its remainder and later coefficients.

## 4. Dirichlet boundary errors are exponentially small on this force

Theory336's A_q acts componentwise as `1-Delta` in the Abel frame on
Omega, with the supplied all-component Dirichlet realization. Its scalar
massless kernel is the product of four interval kernels. For one interval,
direct odd reflection gives

```text
k_D(t;y,y')=sum_(m in Z) [g_t(y-y'+4mL)-g_t(y+y'+(4m+2)L)],
g_t(v)=(4pi*t)^-1/2*exp(-v^2/(4t)).
```

One can verify the formula without an unspecified boundary theorem:
its series and derivatives converge for `t>0`; it is odd and zero at the
two faces, and its period4L Fourier sine expansion is exactly the complete
interval Dirichlet eigenbasis supplied in Theory336. Products give the
four-dimensional kernel and the same basis eigenvalues. Multiplication by
`e^-t` incorporates the mass1 shift.

Let K be the compact support of (3), strictly inside Omega, and choose
`d>0` with every coordinate of K in `[-L+d,L-d]`. This is another
existence-selected distance, not an effective numerical radius. For any
Y,Y' in K, every image term except the direct whole-space Gaussian has
at least one image coordinate displacement of magnitude at least2d. For
a reflected coordinate this follows from
`|y+y'+(4m+2)L|>=2d` at the nearest m0,-1; for a nonzero direct shift it
follows from `|y-y'+4mL|>=2L+2d` at the nearest m1,-1.

Differentiating the Gaussian k times gives a fixed Hermite polynomial in
`displacement/sqrt(t)` times `t^-2-k/2`. Its polynomial factor is bounded
by a constant times `exp(|displacement|^2/(8t))`, so it is absorbed by
decreasing the positive Gaussian exponent. A raw unscaled derivative
expansion may instead initially display `t^-2-k`; its extra polynomial
powers of `1/t` are likewise absorbed by decreasing the final positive c.
Sum the remaining image lattice tails, which are uniformly bounded
for `0<t<=1` after retaining another fixed exponential factor. Consequently
for every fixed derivative pair of total order at most2J,

`|partial_Y^alpha partial_Y'^beta(K_D(t)-G_4(t))|
 <=C_K*t^(-2-J)*exp(-c_K/t)` on K times K,              (10)

with positive noneffective constants; weakening the polynomial power to
`-2-J` covers all smaller derivatives when `t<=1`. Coefficient L1 norms
in (3) are finite. Applying the two finite-order distributions to the
kernel and using (10) yields

`E(t)-E_0(t)=O(t^(-2-J)*exp(-c_K/t))`,
`E(t)=||exp(-t A_q/2)F_Y||_L2(Omega)^2`.               (11)

The identity between this distribution-kernel pairing and the L2 square
also follows termwise from the sine expansion: distribution coefficients
grow polynomially, while `exp(-t lambda_n)` makes all differentiated sums
absolutely convergent. It does not rely on finite-mode numerical agreement.
The image error is smaller than every fixed power as `t` goes to0.
Combining (8) and (11) proves on the **supplied operator**

`E(t)=C*t^(-J-1)+O(t^-J)`.                             (12)

The boundary gauge has not been replaced by a whole-space receiver. It
has been compared on strictly interior forcing with the explicit error.

## 5. First Mellin pole, residue and excluded endpoint

For `Re(s)>J+1` define the operator-specific Mellin function

`Z(s)=Gamma(s)^-1 int_0^infinity t^(s-1)E(t)dt`.

It equals the actual spectral series
`sum_(n,I) lambda_n^-s |F_Y(e_nI)|^2`; for real s this is Theory336's
positive Tonelli identity, and absolute convergence proves the complex
identity in this half-plane. At infinity, the mass shift gives an
exponential bound as in Theory336; all infinity Mellin integrals therefore
are entire functions of s. Equation (12) allows the exact subtraction

```text
Z(s)=Gamma(s)^-1 [ C/(s-J-1)
       +int_0^1 t^(s-1)(E(t)-C*t^(-J-1))dt
       +int_1^infinity t^(s-1)E(t)dt ].                (13)
```

The first remainder integral is holomorphic for `Re(s)>J`: bound its
integrand by `const*t^(Re(s)-J-1)` on compact sub-half-planes; the same
estimate with arbitrary powers of `|log t|` justifies differentiation.
Reciprocal Gamma is holomorphic there (and at the positive pole).
Equation (13) is a meromorphic continuation into `Re(s)>J` and has a
simple first pole at `s=J+1`, with

`Res_(s=J+1) Z(s)=C/Gamma(J+1)=C/J!>0`.                (14)

Thus the residues are `W/(4pi)`, `pi|a4|^2 T/1152`, and
`pi|a4|^2 T/2304` for ordinary, R_Q and H respectively. No claim is made
about a continuation farther left, a complete expansion or a global
heat trace. In particular this is the forcing-energy Mellin function,
not the spectral zeta function `Tr A^-s`.

At the positive endpoint the **integral** remains divergent. More
precisely (12) gives

`Gamma(J+1)^-1 int_epsilon^1 t^J E(t)dt
 =(C/J!)*log(1/epsilon)+O(1)`.                         (15)

Below the endpoint it is also infinite; strict positivity of C and (12)
give a lower bound by `(C/2)t^-J-1` for all sufficiently small t.
For real `s>J+1` the original positive norm identity is finite. A
meromorphic finite part or a continued value is not a finite norm and
never reopens the old Poisson or spectral-admission endpoints.

## 6. Companions, authority and remaining debt

`apoly/theory337_pole.py` has stable `fixture`, `receive_packet`, `execute`,
`analyze`, and `certificate` interfaces. Its at-most-three modes are
`normalization`, `mellin-residue`, and `endpoint-hostile`; the supplied
literal current, parameter sector, actual branch, circular PV, marked star,
cutoff, heat convention, operator and boundary domain are guarded.

Exact companions expand the full real holomorphic normal symbol, integrate
its Gaussian polynomial moments by the factorial recurrence, check the
actual wedge factors against inherited real components, and compute the
rational parameter multiplier in C and the residue. Compact transport
receipts point to the complete inherited lower-term-retaining test-jet
function and its canonical JSON digest, row counts and reconstruction call.
No enormous repeated arrays are necessary to recover those finite checks.
The full tangential force itself remains defined by (2), not by finite rows.

The written local proofs (1)–(15), exact finite algebra, and later source
observations retain separate authority. There is no Lean-verified analytic
heat theorem, sampled norm evaluation, effective cube/cutoff radius, or
numerical PDE solution. Root-local integration alone can admit this packet.

Debt reduced: actual operator-specific leading coefficient, first residue
and positive endpoint logarithmic coefficient, with an actual one-power
remainder and interior boundary estimate. Open: effective or degeneration-
uniform geometry; subleading coefficients and a farther Mellin continuation;
global metric and selfadjoint realization, topological zero modes, cycles,
geometric order-zero source comparison and normalized period/regulator
interfaces. Old A1 and marked335 energy receivers remain distinct. All four
standing hard benchmark gates are unchanged by this local result alone.

## 7. Post-blind exact-source challenge

Only after root froze `theory337-blind-halo.json`, SHA256
`7f6e41f7bd5e7ef8d23684f9c5193c9cadc367f602bf9a4d14db5918add5af93`,
this native attacker became a subsequent exact-source reader. The actual
read-only mirrored TeX, archive/file digests and exact passage hashes are
recorded in `theory337-corpus-pole.md/json`.

The historical source `2512.16681v2` supplies a useful subtraction mechanism:
a proved small-time expansion determines the initial Mellin half-plane;
subtracting its leading terms before integration separates the pole from a
holomorphic remainder. Its observable is a global twisted heat **trace** on
a compact hyperbolic orbisurface, with a possibly nonselfadjoint operator,
not our positive current-energy observable. Neither its coefficients nor
its determinant, zero-mode normalization or farther continuation are cast
onto this receiver. Our actual one-power remainder already reconstructs
the limited continuation and residue in (13)–(14).

The source `2609.21972v1` retains positive-shift/selfadjoint semigroup
requirements and proves a diamagnetic pointwise domination for a gauge
heat kernel on a two-dimensional torus. That domination is not a derivative
estimate for a polar delta jet, nor an equality of heat-leading constants.
Our image derivative proof (10) is still necessary. Both mechanisms are
source-scoped challenges, not independent native discoveries or automatic
promotions. Their cheapest falsifiers are an unproved remainder in a Mellin
subtraction, or scalar kernel domination used to control transverse jet
derivatives without a derivative argument.
