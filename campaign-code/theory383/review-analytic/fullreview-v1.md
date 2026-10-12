# Independent Theory383 analytic review

This packet is advisory to the root. I reviewed the sealed primary proof, all seven
candidate statements, all five implementations and their dependency interfaces, the
44 application families, all twelve literal source actions, and the completed-input
inventory. Recommendations below admit bounded mathematical clauses with explicit
qualifications. They do not admit native ports, close original parents, or authorize
automatic promotion. Source and computational library authority remain distinct from
formal proof. The inherited original metric, state, deck expectation, marking, and
completed clauses remain inputs; they are not new discoveries here.

`independent-checks-v1.json` contains twelve fresh calculations. The four CIR checks
compare a separately summed negative-binomial posterior formula against the
hypergeometric implementation. Contact and heat controls use exact algebra or
directed intervals. The logarithmic integral, rate-mixture normalization, original
Laplace transform, and independent RDIC integral calculations use high-precision
numerics as diagnostics, explicitly not rigorous quadrature certificates. Their
mathematical authority comes from the derivations below and the primary directed
range computations. `service-checks-v1.json` freezes fifteen fresh direct CLI calls,
including late malformed words after a potentially successful first row, both
fallback paths, a tail-unresolved case, negative Mellin ordinates, and a new angular
amplitude/deck weight. All passed.

## 1. Integer conditional Gamma producer — ADMIT with source-law guard

The Jacobian from independent Gamma coordinates to `(S,P)` is `S^(n-1)`. Hence
independent unit-rate integer Gamma variables give density proportional to
`exp(-S) S^(A-1) product P_i^(m_i-1)`: independence of total and proportions is an
actual factorization. Conditional on a fixed total g under unequal rates, all
rate prefactors are constants and the remaining proportion density is proportional
to `product P_i^(m_i-1) exp(-g sum b_i P_i)`. Subtracting the minimum rate multiplies
this by a constant. Rejection with the stated independent acceptance uniform
therefore gives exactly that conditional law; its acceptance is at least `exp(-D)`.
Integer Erlang sums implement the required proposals using disjoint uniforms.
Neither this argument nor the checker certifies a physical random source.

I checked the unconditional coupling, including unsuccessful attempts. For `U>=eta`
a B-bit cell has logarithmic width at most `2^(-B)/eta`. If all A such coordinates
are good and `S>=2rho`, interval normalization succeeds under `Delta<=rho`.
The small-total probability follows directly by dropping `exp(-s)` from the Gamma
integral: `P(S<2rho)<= (2rho)^A/A!`. A simplex uncertainty of l1 width d changes the
acceptance exponential by at most Dd. An independent acceptance uniform meets the
uncertain interval with probability at most its width plus one prefix cell. Union
bounding across all K preallocated trials, including trials after the ideal first
acceptance, is legitimate and avoids conditioning on successful numerical runs.
The ideal absence of an acceptance contributes `(1-exp(-D))^K`.

The program returns normalized centers of the Gamma intervals. The midpoint has
half the full coordinate-box diameter; this leaves a factor-two margin in the
advertised `d=2Delta/rho` after normalization. On the declared finite domain,
logarithms are bounded by 48 log 2, A<=48, sums by 2^11, inverse normalizers by
2^24, and D by 2^10. Even using absolute roundoff below 2^-300 for summed logs and
bounding normalization sensitivity by 2^59 leaves error below 2^-240; subsequent
acceptance operations stay far below the retained 2^-140 allowance. This is
ordinary trusted 320-bit directed arithmetic, not a machine-checked roundoff proof.
If Delta is near rho, the strict logarithmic inequality supplies a gap much larger
than roundoff; if Delta<=rho/2, the normalization gap is already explicit. Extreme
small Delta retains the midpoint margin because d is at least 2^-187.

The Fisher variance constant also checks out without an incorrect factor of two
on the bad coupling event. Use `Var(W)=inf_{c in [-1,1]} E(W-c)^2`. On the good event
the cost changes by at most 4d; on the bad event its range has diameter at most 4.
Taking infima gives `|Var(W)-Var(W_hat)|<=4(d+beta)`. Multiplication by g^2 gives the
reported observer error. Differentiating the *unshifted* log partition gives
`g^2 Cov(P)`, whose null direction is the common rate shift. The minimum subtraction
is a rejection device, not the differentiable partition used for Fisher geometry.

Fresh equal-rate, endpoint, normalizer, duplicate-key, and late-boolean calls passed.
The entire input is validated before a possible early acceptance. Integer shape,
external fair-bit provenance, and bounded finite implementation remain mandatory.
A noninteger proposal, native law interface, and deterministic initialized history
are distinct outstanding producers.

## 2. Finite original angular RDIC witness — ADMIT

The proof uses the original full metric bound, not a flat substitute. For a
mean-zero f with `|f|<=M`, its third absolute moment is at most `M integral f^2`.
Taylor's formula for log gives a remainder bounded by
`|e f|^3/(3 r_j^3)`; for `x log x`, whose third derivative is `-1/x^2`, the bound is
`|e f|^3/(6 r_j^2)`. These recover the two displayed remainder terms with their
correct signs after subtracting `R0 D`. For the angular production, the divided
difference of log is at most `1/r_j`; integrating against the positive symmetric
jump form gives `e E(f,log(d_j+e f))<=e^2 E(f)/r_j`. The same estimate holds for the
local diffusion part. This is applicable to the original subordinate form.

The negative defect is `e^2 m C_e`. To produce an upper quotient, one must use a
lower bound for m and an upper bound for D because C_e is negative. The primary
formula does exactly that. I independently integrated the original clock at
`18 C^2` and `300`, reconstructed C_e and the final quotient, and obtained a value
inside the primary directed interval. A fresh `(q,e)=(120,1/2000)` public call also
certifies descent, while a floating rational input rejects. The root-certified
scalar interval is compared directly, so the rational a approximation cannot
silently replace the actual local minimum.

The conclusion is an explicit finite, faithful, original-carrier upper witness.
It is not an optimum or a result for all q, arbitrary ancillary densities, or
unrestricted normal states. The low-q failure remains a failure of this certificate.
Source graph lower bounds cannot become global optimality on the angular receiver.

## 3. Complete relative metric and Dirac quotient — QUALIFY

The amplification claim concerns constants for each finite coefficient size.
Positive averaging and operator-norm integration preserve the scalar diameter
estimate; no rank-dependent trace norm is introduced. The centered Lip unit ball
is norm precompact by finite-dimensional Arzela–Ascoli at each fixed size. It is
not asserted precompact uniformly over all matrix sizes.

For capped densities `0<=h<=M0 I`, boundedness in L-infinity gives uniform
integrability in L1. Fixed mass, positivity, and a fixed restriction to K are
weakly closed, so Dunford–Pettis gives weak L1 compactness. The same conclusion
follows by restricting the weak-star compact L-infinity order interval. Norm
precompactness of the centered test ball makes the relative Lipschitz metric
continuous on this compact family and gives the same topology there. All normal
states need not be weak L1 compact: concentration on small balls violates uniform
integrability and tends to a singular evaluation on the continuous subalgebra.
One cannot drop the cap or another explicit uniform-integrability hypothesis.

Here is the Dirac estimate independently. On the actual weighted de Rham bundle,
`d P_t=P_t^(1) d`; its one-form generator is the connection heat operator plus
`Ric+Hess V`. Parallel transport preserves the Clifford norm. If B is this bounded
potential, expand in an orthonormal frame: each coefficient of a Clifford-valued
one-form is bounded by its Clifford norm and the action of B is bounded by
`d ||B||`. Duhamel plus Gronwall therefore gives the asserted
`L_D(P_t a)<=exp(d sup||B|| t)L_D(a)` with leading constant one. A nonflat coefficient
connection changes B and must be included; an arbitrary different Dirac cannot be
substituted.

For a lift a of b, the smoothing error satisfies
`L_D(P_t(I_N b-a))<=d H_t D_N L_D(a)`, using `L<=L_D` and the inherited actual cell
estimate. Infimizing over lifts proves the quotient estimate. Mixing the return
with `E_geo I_N`, whose seminorm is zero, divides its constant by C_D and gives
exact contraction. The added approximation error is bounded by the mixing weight
times the centered diameter, which tends to zero because `C_D->1` on the inherited
schedule. This is a valid relative quotient CP construction.

Mandatory qualification: it is a C1-type relative estimate for a *quotient
seminorm*, not yet a pair of the finite spectral triples in source 2610.01132.
The source requires actual commutator seminorms and kernel constants, whereas our
kernel is the declared K and no finite D_N realizing the quotient is supplied.
The supported Pauli counterexample to the old factor-one norm identification
survives. An algebra-homomorphic or generator-intertwining return is also absent.

## 4. Full two-time CIR fraction law — ADMIT with stationary-kernel guard

The coordinate Laplace transform follows by summing Poisson probabilities against
a Gamma Laplace transform. Starting with independent coordinates gives independent
Poisson counts and independent conditional Gamma variables, so the fraction given
the counts is Dirichlet. At stationarity the independent total is Gamma(A,b);
Gamma mixing of the total count yields NB weights `(A)_m (1-r)^A r^m/m!`.
This constructs the two-time conditional law, including A<1. It does not establish
the Chapman–Kolmogorov identity for fractions.

For a degree-k polynomial the conditional leading coefficient is
`m_falling_k/(A+m)_rising_k`. Reversibility plus invariance of lower-degree
polynomials makes the action scalar on the orthogonal degree-k complement. Shifting
`m=n+k` in the NB sum first gives
`(1-r)^A r^k (A)_k/(A+k)_k * 2F1(A+k,A+k;A+2k;r)`.
Euler transformation removes `(1-r)^A` and leaves the primary formula with `(k,k)`.
This independently derives the parameter placement; it is not inferred from the
first-degree formula.

My fresh directed checks sum the NB posterior coefficients with a probability-tail
bound and compare with the implementation at four changed parameters, including
A=1/64 and k=12. They agree. The code's higher-degree ratio bound is valid because
`(n+k)^2-(n+1)(n+A+2k)=k^2-A-2k-(A+1)n` and the denominator is at least `(n+1)^2`.
The fresh small-time, one-term request correctly returns a partial result, not a
false tail certificate. At t=0 it returns the exact identity coefficient.

At a stopping time where the entire coordinate vector is zero, the coordinate
strong Markov property gives a fresh vector transition from zero. Fractions at
strictly positive post-stopping times are Dirichlet and independent of the past,
and their *joint* future law is governed by the common coordinate process.
Excursion intervals of the continuous total define X/S only where total>0; the
cemetery value on the zero set is necessary. This supplies a pathwise coordinate
restart, not an iid enumeration of excursions or an Itô intensity. The accumulating
zero set and divergent angular clock remain real limitations.

## 5. Critical fixed-lattice Ricci and contact comparison — ADMIT

With central eigenvalues `pi^2 n^2 h+2 pi n(2j+1)/h` and multiplicity 2n, the
integral comparison over j of the leading power law gives
`c_u pi^(1-u) h^(2-u/2) n^(2-u)/(u-2)`. Summing n produces exactly zeta(u-2).
The first omitted j-cell is bounded by a constant times
`h^(-u/2) zeta(u-1)`. Relative to the integral this is O(h^-2) uniformly near u=3,
while the original-clock remainder contributes O(h^-1) because the smallest
central eigenvalue is at least pi^2 h. Thus the residue and the full multiplicity
are retained uniformly as delta decreases to zero.

The toral Riemann sum is asymptotic to h A3 as `(h,u)->(infinity,3)`; u>=3 gives an
integrable common majorant in dimension two. The ratio is therefore proportional
to `h^-1/2 exp(-delta log h/2)/delta`. If delta sqrt h tends to a finite positive
L, delta log h tends to zero and gives the stated mixed central fraction. If delta
sqrt h tends to zero or infinity the extreme fractions follow. The K3/A3 form is
a joint delta->0 asymptotic, not a uniform replacement of K(u)/A(u) at fixed delta.
At delta=0 the central sum diverges at every h. A 1/log h scale gives zero central
fraction and is a useful different-scale hostile.

The n-marginal inherits uniform summation errors. For y>0, integral bounds on
`sum_{n>exp(y/delta)} n^(-1-delta)` give `exp(-y)/delta` up to a negligible endpoint,
while `delta zeta(1+delta)->1`. Hence delta log n tends to Exp(1). This is loss of
fixed spectral labels even with positive total central weight, not movement of the
geometric Haar probability.

I checked the actual crossing and both physical-time derivative signs with directed
intervals. The minimum switches from the increasing central branch to the decreasing
toral branch at `h_c=sqrt(4-2/pi)`, giving a corner, retained under increasing Psi.
The full real contact shear has theta pullback theta and Jacobian one but adds
`4B da^2+4B da db` to the metric. Exact symbolic verification and the toral mode
(0,1)->(2,1), with energy ratio 5 at equal horizontal scales, demonstrate the
changed-generator guard. The connection period is not a closed-form H1 period:
the original Q central loop is killed in H1. Root must retain the integral lane's
nonfaithful marked-carrier qualifications. No original81 metric identification or
Kähler source hypothesis follows.

## 6. Original Thorin Stieltjes and central Mellin inversion — ADMIT

The accepted predecessor shape-one factorization supplies `X=R M`, with R an
independent unit exponential and M positive finite. Thus L is a Stieltjes mixture
of `Q/(Q+s)`, Q=1/M. On the upper side of the negative real axis the original
logarithm contributes `+pi` exactly for y<a; exponentiation gives negative
imaginary part `-exp(-H) sin(pi exp(-a))`. The measure whose Cauchy transform is L
is r times the law of Q. This accounts for the often-missed factor 1/r in
`nu_Q(dr)=w(r)dr/r`. Mixing exponentials of rate r then gives
`f_X(x)=integral exp(-rx) w(r)dr`.

Integrating the two linear logarithms by parts reproduces H and its signs. I also
integrated the singular real logarithm independently at five a values; the closed
formula agrees to more than 45 decimal digits. Local continuity of the boundary
values gives absolute continuity on every compact positive r interval, excluding
an interior singular part. Q is positive finite by the actual factorization, so
there is no endpoint mass. This proves normalization without a speculative contour
at infinity. Independent numerical rate-mass and Laplace-mixture integrations
check the normalization and return the original transform at three positive s.

Differentiation gives `H'=exp(a)E1(a)+exp(-a)Ei(a)`. Its sine-transform formula is
positive by pairing adjacent half-periods of a strictly decreasing kernel; the
integral is absolutely integrable at infinity. Since H(0+)=0, H>=0. The sine can
be bounded either by `pi(1-exp(-a))<=pi a` or by `pi exp(-a)`, giving
`w<=min(a,exp(-a))`. For a>=2, `exp(-a)Ei(a)<1` follows from its derivative and
its value at 2; together with gamma>1/2 and the positive E1 term, H>=2 log a.
The primary small/large mixing and density tail bounds follow after dr=(8a/3)da.
The implementation actually integrates full Arb ranges on every cell and adds
one-sided positive tails. It does not mistake midpoint quadrature for a proof.
Fresh negative/zero/positive ordinates enclose conjugacy and unit central mass.

For central Mellin ordinates, multiplication by Gamma(1+it) is justified by
independence and modulus-one powers of M. For the separate contour certificate,
`E|log R|<2` follows from the integrals on (0,1) and (1,infinity); the primary
log-tail controls give E|log M|. Therefore the derivative of the characteristic
function of log X is bounded by the displayed V. Midpoint quadrature error is
`T dt V/(4 pi)`. The identity `|Gamma(1+it)|^2=pi t/sinh(pi t)` and the tangent-line
bound for sqrt(T+s) give exactly the stated exponential contour tail. Both central
integration uncertainty and contour truncation are present. The positive inversion
is the tighter independent route. No finite Fox-H parameter list follows, and this
shape-one construction is restricted to u=2.

## 7. Original-law two-leg producer and countable identification — ADMIT

Changing variables from r to a gives the positive density g. For a<=1 its bound
2 is below 6 exp(-a); for a>=1, `g<=2 exp(-a)/a`. Hence rejection from Exp(1) with
envelope 6 is exact and acceptance is 1/6. The subsequent independent exponential
E gives `X=3E/(4a^2)`. The product bit space across left/right and every coordinate
proves independence of the two exact and finite outputs. Equal numerical input
words are allowed as realizations of distinct coordinates; claiming one shared
random coordinate family would be a different probability model and is rejected.

On the good event U,W>=2eta and a>=2delta, all retained interval guards pass.
Its complement costs at most 4eta+2delta per trial. Differentiating the acceptance
formula directly bounds its derivative by `1+|H'|+4/(3delta)`; the Ei/E1 bounds on
[delta,log(1/eta)] give the primary J. A midpoint value plus J times radius
contains the threshold throughout the log interval. The independent uniform then
has undecided-decision probability bounded by one prefix cell plus twice this
radius. This gives the unconditional K-trial beta, including actual failed returns.
For X, differentiating in E and a gives the two terms in dX. Midpoint selection
again leaves slack for 320-bit rounding. At the most extreme guards, a^-1<=2^28,
exp(a)<=2^28, the explicit Ei combinations have moderate exponential magnitude,
and the conservative amplification of 320-bit elementary errors remains far below
2^-120. The returned interval and physical-source premise are separate authorities.

For bounded positive damping, differentiation of the original Laplace transform
is justified even though the unweighted first moment is infinite. The feature has
bound M_c and Lipschitz constant L_c. Coupling therefore gives `L_c dX+2M_c beta`
per leg. Independence and the zero ideal means yield the stated conservative
cross-statistic error. The implementation encloses the actual k(c) in every
feature and statistic; it does not replace it by an untracked point approximation.
A fresh two-fallback test returns zero samples and retains both stop contributions.

For law identification, both the arbitrary probability Laplace transform and its
first derivative are holomorphic on Re z>0. The original k(z) is holomorphic there
by domination of its positive-rate integral. Zeros of `F'+kF` at 1+1/n force the
whole function to vanish by the identity theorem. Solving on the positive axis and
using F(0+)=1 determines the original transform. Positive summable weights turn
zero countable squared discrepancy into all these equations. Finite lists remain
nonidentifying: an (m+2)-dimensional bounded local density perturbation has a
nonzero vector annihilating its mass and m feature integrals, and a small scaling
keeps it positive. This is a probability-law counterexample, not just a signed
measure construction. Quantitative identification from finitely many equations,
all-u producers, physical randomness, and native stochastic composition remain.

## Application-family, source, and successor disposition

The 953 binding rows are applications of 44 shared mathematical passes and six
new result families, not 953 experiments. The machine-readable qualification file
keys each pass by its primary probe ID and each binding pair; it retains all
historical guards and residuals. Seventeen completed whole bindings and six latest
scoped clauses are inputs, with no rerun or reopening inferred from enumeration.

All twelve source actions received a receiver-local pass. The compact source review
retains precise missing operands: global jet transition/quotient, modular graph
coefficients, all invariant ancilla corners, complex-sector L-infinity control,
separated gap or nonsmooth replacement, actual pulled forces/seams, an unrestricted
jump envelope, ordered/fused parameter history, higher heat coefficients, original
nonlocal production integrability, Kähler/no-mass-loss hypotheses, and a finite
Dirac realization. Literal source agreement does not discharge these obligations.

Cross-line source candidates are explicitly conditional on their separate root
adjudication. In particular the prismatic source cannot be promoted through an
analytic analogy, and this review does not establish the integral lane's new
initialized register or projective EML constructions. If root admits them, affected
history facets require their later producer-specific pass rather than repeating
an old blanket missing-register residual. The complete parent commitments stay
pending. The strongest analytic successors are a certified noninteger conditional
producer, actual finite spectral realization or obstruction for the quotient,
quantitative countable-feature identification, all-u positive inversion, and the
local-time excursion law with the actual coupled coordinates.
