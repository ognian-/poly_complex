# Theory334 — native Fourier/Sobolev admission for actual polar currents

Baseline `adfc6bc87ff4f5f90f725eb1194c39f11eb67e85`; baseline SHA256
`96653b6c5e0ad0503293f8f4a10c921647c2a2dd9501881647f9b4d8b8ed58d6`.
The Theory332/333 specialist is reused after the new bounded Theory334 blind
pass. The blind thread is also reused, not an independent fresh sample.
Blind JSON SHA256
`08a31da901e7d786aa5340d558ba49753b29fe121a311fb1e91f5f11aedb7cc3`.
Necessary inherited proof/backend: `theory333-pole.md` SHA256
`2e353140bd2c893133ce399bd4a82bce9bd04d7a3d0c9174bb8a2f898ccba1e6`,
`apoly/theory333_pole.py` SHA256
`f3e7f37ac3b073106ca8797195082befe4262a44eb18b239baf1d78c423c8971`.
This lane makes no child, commit, atlas or mirror mutation. Native analytic
proof, bounded exact companions and source authority remain separate.
`automatic_promotions=0`; main-agent mathematical adjudication is required.

## 1. Supply a metric receiver for the actual inherited distributions

Retain the actual Kummer chart, parameter sector, paired sheet and analytic
nu-germs of Theory333. Write real coordinates
`x=(Re sigma,Im sigma) in R²`, `y=(Re nu,Im nu) in R²`.
Supply the **explicit flat product coordinate metric** here. It is not the
inherited A1 Euclidean-plus-Fubini–Study metric, a Kummer CY metric, a global
surface metric, or an isometric tubular chart.

Choose a nonzero smooth compactly supported tangential cutoff rho whose
support is inside the actual chart. A normal cutoff equals1 near the
divisor. Every coefficient `rho(y)*A[-4](nu)`, `rho*A[-2]`, and their inherited
nu derivatives is a genuine smooth compactly supported complex function.
The actual localized distributions extend by zero in y to the whole flat
R4, retaining their finite transverse delta jets at x=0. This constructs the
forcing distribution, not merely its order label. Coefficient/form degree,
Sobolev exponent and source geometric order are different types.

Use `hat f(k)=integral exp(-i k.z) f(z) dz`, with inverse factor `(2pi)^-4`.
For a scalar component define

`||f||_H^t(R4)^2=(2pi)^-4 integral (1+|k|²)^t |hat f(k)|² dk`.

For forms/currents use the sum of these norms over the fixed orthogonal
coordinate wedge components. Choosing the usual constant Euclidean wedge
weights instead changes only fixed positive factors, not any threshold;
the pure scalar normalization below is exact. The real Fourier definition
is the supplied receiver. No unprovided geometric forcing-to-scalar map is
assumed when comparing with an old scalar PDE service.

The necessary inherited currents are

`R_Q=pi[-A[-4]/6 partial_sigma²delta-A[-2]delta]dbar sigma`,
`H=dR_Q=pi[-A[-4]/6 partial_sigma³delta-A[-2]partial_sigma delta]`
`                                            *d sigma wedge dbar sigma`
`       +pi[A[-4]'/6 partial_sigma²delta+A[-2]'delta]`
`                                            *dbar sigma wedge dnu`. (1)

The coefficient `A[-4]=-3 i a R0/[2(a-1)(a+1)²]` is nonzero on the
analytic normal germ. Thus the localized leading coefficients of R_Q and H
are genuinely nonzero, not inferred from sampled jets. An ordinary divisor
integration current has a nonzero order-zero delta coefficient in the real
normal volume component. H remains exact as a local current and remains
nonrepresentable by ordinary order-zero divisor integration, as in Theory333.

Multiplication and differentiation of a cutoff are not interchanged:
`d(rho R_Q)=rho H+d rho wedge R_Q`. The extra term has transverse order at
most2. Our admission packet binds `rho H`; it is not silently the global
closed current `d(rho R_Q)`. Either has the same highest-order admission
threshold, with the transition retained if that different forcing is used.

## 2. All-frequency Fourier proof for a pure transverse jet

Let `a in C_c^infinity(R²_y)` be nonzero and let
`f_j=partial_sigma^j delta_0(x) tensor a(y)`, `j>=0`.
The complex derivative is `(partial_x1-i partial_x2)/2`, hence

`hat f_j(xi,eta)=m(xi)^j hat a(eta)`,
`m(xi)=(i xi_1+xi_2)/2`, `|m(xi)|=|xi|/2`.             (2)

The factor1/2 and real normal dimension2 are essential. In particular this
complex symbol has no angular zero away from xi=0; a real one-direction
derivative would require an angular sector lower bound instead.

Writing `B=1+|eta|²`, the exact normal integral is

`I_j,s(B)=4^-j integral_R² |xi|^(2j)(B+|xi|²)^(-s) dxi`
`        =(pi/4^j) B^(j+1-s)`
`                     *Gamma(j+1)Gamma(s-j-1)/Gamma(s)`, (3)

**only for `s>j+1`**. Derive it by polar coordinates, substituting
`u=r²/B`; the remaining integral is `integral_0^infinity u^j(1+u)^(-s)du`.
Its Gamma quotient follows from the positive double Gamma integral under
the change `(v,w)->(v+w,v/(v+w))`; both positive Gamma arguments require
the same strict bound. Since a is Schwartz in Fourier space, (3) gives

`||f_j||_H^-s(R4)^2`
` =Gamma(j+1)Gamma(s-j-1)/(4^(j+1)pi Gamma(s))`
`                    *||a||_H^(j+1-s)(R²)^2`.          (4)

This supplies an all-frequency upper bound and actual norm, not a numerical
test on finitely many xi. For the converse, hat a is continuous and nonzero
somewhere, so there is a bounded eta ball on which `|hat a|>=c>0`. For r>=1
and eta in that ball, `(1+r²+|eta|²)^(-s)` is comparable to `r^(-2s)` with
positive constants for any real s. The normal tail is therefore bounded
below by a positive multiple of

`integral_1^infinity r^(2j+1-2s) dr`.

It diverges exactly when `s<=j+1`. This proves

`f_j in H^-s(R4) iff s>j+1`, for all real s.            (5)

No low-frequency problem is hidden: the inhomogeneous mass1 weight is
bounded near zero, and the Fourier polynomial is locally bounded. For
negative s the same high-frequency lower comparison still applies.

At `s=j+1`, the truncated normal integral has the exact expression

`I_j,j+1(B;R)=(pi/4^j)[log(1+R²/B)`
`                  -sum_(k=1)^j (R²/(B+R²))^k/k]`.     (6)

Thus its leading term is `(2pi/4^j)log R`; this is logarithmic divergence,
not a finite borderline admission. Differentiate (6) to obtain exactly the
radial integrand `2pi R^(2j+1)/(4^j(B+R²)^(j+1))`. The backend checks this
identity with rational values and preserves the log AST without inventing
an exact floating-point logarithm.

## 3. Actual sums, wedge guards and exact three thresholds

For a fixed wedge component write `f=sum_(k=0)^J partial_sigma^k delta*a_k`
with smooth compact coefficients and net `a_J!=0`. In normal polar
coordinates `m=(i r/2)exp(-i theta)`. Different k are **exactly angularly
orthogonal** under every radial Sobolev weight:

`integral_0^(2pi) m^k conjugate(m^l) dtheta=0`, `k!=l`.

Hence no lower holomorphic jet can cancel the leading jet in its norm.
Equation (4) applies termwise, and the threshold is exactly `s>J+1`.
This retains more information than estimating a signed scalar sum by its
largest label. Same-order coefficients must first be combined; their net
nonvanishing is a mathematical guard. Distinct wedge components contribute
nonnegative norms in the supplied metric and cannot cancel each other.

An alternate lower proof survives less special finite polynomial symbols:
on an eta ball where the leading coefficient is bounded away from zero and
lower coefficients are bounded, sufficiently large r makes the leading
term exceed twice the lower-order sum uniformly in theta. The bounded
literal inequality checker is only a companion to these supplied bounds;
it never invents bounds for an unknown tangential Fourier coefficient.

Applying this to (1) proves the actual local statements:

| Actual nonzero localized current | Leading normal order | H^-s admission |
| --- | ---: | --- |
| ordinary divisor integration current | 0 | `s>1` |
| `R_Q` | 2 | `s>3` |
| `H=dR_Q` | 3 | `s>4` |

The endpoints s=1,3,4 respectively have logarithmic divergence. Local
membership uses all compact cutoffs: multiplication by any smooth cutoff
still gives a finite transverse-jet expansion with smooth compact
coefficients. The upper statement holds for each. For failure, a cutoff
equal1 on a small patch and a nonzero tangential bump preserves the leading
coefficient, so (5) supplies a local lower obstruction. These are native
Sobolev admissions for the actual coefficient germs, not merely expected
threshold labels or extrapolation from a finite Fourier prefix.

In particular the old H^-1 forcing gate rejects H, R_Q, and even a nonzero
codimension-two ordinary divisor at its s=1 borderline. The old A1 H0^1
Dirichlet variational receiver and its explicit metric/outer boundary are
unchanged. Componentwise complexification cannot fix missing local H^-1
regularity; a form-to-real-scalar adapter is additional unprovided debt, not
a wildcard. No theorem or bound from the old solver is rewritten.

## 4. Positive heat/Mellin norm and the genuine boundary pole

For s>0 the scalar Gamma identity is

`Gamma(s)^-1 integral_0^infinity t^(s-1)exp(-t)exp(-t|k|²)dt`
`                                         =(1+|k|²)^(-s)`. (7)

It follows directly from the positive Gamma integral by rescaling t. Using
Tonelli and the Fourier norm gives the positive identity, with infinity
allowed on both sides,

`||f||_H^-s²=Gamma(s)^-1 integral_0^infinity`
`       t^(s-1)e^-t ||e^(t Delta/2)f||_L2² dt`.          (8)

For the actual pure jet, Plancherel and the Gaussian normal integral give

`||e^(t Delta/2) f_j||_L2(R4)^2`
`   =j!/[4^(j+1)pi] *t^(-j-1)`
`                      *||e^(t Delta_y/2)a||_L2(R²)^2`. (9)

The tangential heat norm tends to `||a||_L2²>0` as t decreases to0 by
dominated convergence in Fourier space. Thus the small-time positive
Mellin integrand in (8) is comparable to `t^(s-j-2)`. This independently
recovers the strict threshold and logarithmic boundary at s=j+1, now as a
heat/Mellin boundary rather than a sampled symbol. The large-time mass
factor e^-t removes the other endpoint. For finite actual jet sums, angular
orthogonality again retains the nonzero highest-order heat term.

More sharply, from (4), Gamma recurrence and continuity,

`lim_(s downarrow j+1) (s-j-1)||f_j||_H^-s²`
`                                  =||a||_L2²/[4^(j+1)pi]`. (10)

The inherited constants pi and the actual coefficient functions multiply
this residue as appropriate for the current component; they are not
discarded or evaluated without a supplied cutoff. Formula (10) is a real
positive Mellin boundary pole. Analytically continuing the Gamma quotient
past the convergence domain is **not** a Sobolev norm or admission. For
example at `s=j+1/2`, its Gamma factor `Gamma(-1/2)` is negative whereas
the positive integral diverges. The checker refuses (3) outside its strict
domain, and no finite continued Gamma value is promoted to regularity.

## 5. Construct a genuinely new massive Bessel/Riesz receiver

Fix the compactly localized actual forcing f above, with its current/form
degree retained. For `s>J+1` supply the whole-flat-R4 Hilbert space H^s and
the positive sesquilinear form

`B_s(u,v)=(2pi)^-4 integral (1+|k|²)^s hat u(k)conjugate(hat v(k))dk`.

Its Riesz map is the genuine operator `L_s=(1-Delta_R4)^s:H^s->H^-s`.
The Fourier formula constructs the actual solution distribution

`u=FourierInverse[(1+|k|²)^(-s)hat f(k)]`.              (11)

It satisfies `L_s u=f`, belongs to H^s **exactly when** f belongs to H^-s,
and has `||u||_Hs=||f||_Hminus-s`. The inverse has norm1. Uniqueness follows
because the positive massive symbol has no zero. If s<=J+1, any H^s solution
would imply f=L_s u in H^-s, contradicting the exact threshold. A tempered
distribution multiplier solution can still exist, but it is not admitted
as the requested Hilbert-space solution.

This is a **new branch**: new flat metric, generally order2s operator,
whole-space H^s boundary/gauge condition, compact coordinate extension and
massive zero kernel. It is not the old second-order Dirichlet Poisson
equation, its global Kummer inverse, or a regulator normalization. Integer
examples include H with s=5, using an order10 operator; s=9/2 instead uses
order9. No evaluated PDE solution function or native numerical solver is
claimed by the exact symbolic runtime.

For these actual conormal forcings, (11) also has the native H^s-valued
heat construction

`u=Gamma(s)^-1 integral_0^infinity t^(s-1)e^-t e^(t Delta)f dt`. (12)

This is not justified merely by a scalar multiplier identity. For small
t, direct Gaussian integration and Schwartz tangential coefficients give
`||e^(t Delta)f_j||_Hs <=C t^(-(s+j+1)/2)`. Consequently the H^s norm of
the integrand in (12) is bounded by
`C t^((s-j-1)/2-1)`, integrable exactly under the sufficient strict domain
s>j+1. Finite jet sums use the largest J. For t>=1, e^-t gives absolute
integrability. Thus (12) is a genuine Bochner integral in H^s for the admitted
actual currents, agrees with (11) by Fourier testing, and has the exact
isometry proved above. We do not claim this elementary absolute-integral
estimate for every abstract H^-s forcing at the endpoint of an operator norm.

The Fourier multiplier acts componentwise, retaining form degree and fixed
local bidegrees; it does not produce an ordinary chain or Tate source. Even
if applied to every current leg of a local linear cone, the geometric source
would need a new checked realization map after smoothing. None is inferred.

## 6. Chart/cutoff scope and exact companions

Multiplication of a transverse jet by a smooth normal factor satisfies

`chi partial_sigma^j delta`
` =sum_(k=0)^j (-1)^k binom(j,k)(partial_sigma^k chi)|_D`
`                                      *partial_sigma^(j-k)delta`. (13)

A cutoff equal1 near D preserves every jet there; a tangential nonzero
factor preserves the leading order. If the normal factor vanishes on D,
it can change or remove the forcing: for example
`sigma partial_sigma³delta=-3partial_sigma²delta`.
That is not improved admission for the same input. Such changed cutoffs
are rejected by the supplied receiver's fixed guard.

Constant nonzero holomorphic normal scales preserve the local threshold:
the induced linear frequency change compares `1+|k|²` with the original
weight by fixed positive constants and transforms the inherited coefficient
jets as in Theory333. For a fixed current under any smooth chart
diffeomorphism on compact subcharts, integer Sobolev composition bounds
follow by chain rule/change of variables, fractional bounds by Hilbert-scale
interpolation, and negative bounds by duality with the smooth Jacobian.
Using the inverse chart gives equivalence. This is covariance of **local
membership for the same current**, not identity of independently chosen PV
extensions or equality of flat Bessel operators after a coordinate change.
A nonlinear re-regularization/global patching requires its own comparison.

`apoly/theory334_pole.py` exposes `fixture`, `analyze`, `receive_packet` and
`certificate`; input/output sorts are `PolarSobolevInput`/`NativePolarSobolev`.
Modes: `admission`, `bessel`, `heat`, `poisson-hostile`. The literal native
selectors are `ordinary-divisor`, `R_Q`, `H_dR_Q`. Admission checks bounded
canonical rational s and the actual inherited branch/germ. Bessel requires
strict admission before emitting an H^s constructor. Heat preserves the
Gamma/power expression for fractional s and checks a separately entered
integer heat-moment recurrence exactly. Frequency samples check the symbol
sign/modulus, not membership or the Fourier transform of an unknown bump.

Bounds: s in[-4,16] with canonical bounded numerator/denominator; four rational
frequency coordinates in[-16,16]; integer heat companions1..8; positive
bounded rational radial probe. Actual cutoff/normal-chart existence and
all-frequency authority stay in the written proof. The16 tests check the
three strict thresholds/endpoints, actual coefficients/wedges, old-solver
rejection, Fourier isotropy/angular characters, exact normal Gamma integer
values and domain rejection, log derivative/heat recurrence, cutoff changes,
Bessel isometry/branch, fractional ASTs, literal/authority/no-alias guards.
No Lean proof of the analytic Sobolev or Bochner theorem is claimed.

## 7. Read-only sources, typed mechanism and successor

The corpus packet pins primary heat/Gamma and approximation passages, with
source domain/connection/operator restrictions retained. The flat Fourier
proof is independently reconstructed; no magnetic torus theorem or high-
regularity metric comparison is silently imported. The Gamma/heat expression
is a real integral and spectral mechanism. It is not a finite exponential-
polynomial/EML expression, an exact finite quadrature, or a Hodge compiler.
FoxH/Gamma terminology can expose this typed integral macro, but naming it
does not transport a geometric source, finite emitter or algebraic cycle.

Successor: construct a native geometric/metric global adapter for the exact
localized current and its cutoff transitions, or a guarded approximation
with actual error/operator bounds. The new norm admission does not discharge
ordinary chain/Tate, moving-boundary, KLM proper-real-cut/face, raw-to-Asakura,
F2/period-gauge or general Hodge obligations. Existing metric clients and
their H^-1 guards remain unchanged. Corpus/native work ran; the bounded halo,
trajectory-policy and authoritative publication are main-agent lanes.
