# Theory326 — genuine off-diagonal clusters and analytic correction

Baseline `784353b46c6bdc5e56673657d648206b800d9fcd`. The paired blind
packet was frozen before these constructions or the source reading. Authority:
local written infinite-dimensional proofs and exact bounded companions, not
kernel-checked analysis. `automatic_promotions=0`.

## 1. The coupled operator and its unchanged domain

Retain the actual scalar operators on `(0,1)` from Theory325:

    A_s(a)=-d²/dt²+2/t²+a t²,
    D_s={v in H1: v(0)=0, v'+v/t in H1_0},
    A_o(a)=-d²/dt²+a t², D_o=H2 intersect H1_0.

On the real or complex Hilbert sum define

    H(a,b,e)=diag(A_s(a)+b,A_o(a)-b)+e V,
    V=[[0,M_t],[M_t,0]],  (M_t f)(t)=t f(t).

V is bounded selfadjoint of norm exactly one on the actual L2 sum. Bounded
selfadjoint perturbation gives selfadjointness on exactly `D_s direct-sum D_o`;
the resolvent identity preserves compactness of the resolvent. No new boundary
extension is selected. Crucially, V need not map this operator domain into
itself: its bounded action into L2 is what is required. Multiplying a singular
sector vector by t and moving it to the Dirichlet sector generally violates the
endpoint condition, but does not invalidate the bounded perturbation theorem.

For the original sector projection `J=diag(I,0)`,

    [J,H]=e [[0,M_t],[-M_t,0]]

is nonzero for e!=0. This is a coupled differential receiver, not a relabeled
block sum or an arbitrary finite matrix. The unitary `diag(I,-I)` conjugates e
to -e, so the whole spectral cluster sum is even in e; that symmetry does not
restore invariance of either old sector.

## 2. Exactly two low states with only an exterior gap

On the inherited positive a-window, the scalar min-max bounds are
`mu_j1>9`, `mu_j2>36`. Let M bound the two actual-domain trial means from
above uniformly on that window. If `|b|<=B`, `|e|<=E`, then min-max yields

    H > (9-B-E) I,
    lambda_2(H) <= U=M+B+E,
    lambda_3(H) > g=36-B-E.

Require `9-B-E>0` and `gamma=g-U=36-M-2B-2E>0`. These are derived guards,
not supplied spectrum lists. The enclosed cluster has exactly rank two for
every parameter in the entire box. In the default port B=4, E=1/4,
`gamma>5` and the physical positive lower bound is `19/(4 ell²)`.
The Theory325 interval for the actual uncoupled crossing remains wholly inside
the box; its rank-two subspace continues analytically after coupling. The service
does not assert that coupled individual eigenvalues still cross.

There is genuine mixing at the old crossing as well. Each scalar ground
eigenfunction can be chosen strictly positive in the open interval: taking
absolute values does not increase the quadratic form, and the scalar ODE plus
uniqueness prevents an interior zero of a nonnegative ground solution. Thus
`c=<phi_s,t phi_o>>0`. On the degenerate ground eigenspace at the uncoupled
crossing, V compresses to `[[0,c],[c,0]]`, with distinct first-order slopes
`+c,-c`. The first-order splitting follows by expanding the analytic finite-rank
spectral compression, not by replacing H with a numerical matrix. No uniform
quantitative lower bound for the coupled individual internal gap is claimed.

For any bounded selfadjoint perturbation Z, the rank-two projection P and sum
S satisfy, with an actual orthonormal eigenbasis at the parameter in question,

    S'=Tr(PZ),
    S''=-2 sum_(i<=2,k>2) |<phi_k,Z phi_i>|²/(lambda_k-lambda_i).

Every denominator is at least gamma, irrespective of internal multiplicity.
The derivation differentiates the contour projection, not arbitrarily chosen
eigenvectors. For `X=diag(t²,t²)`, `0<=X<=I`, so Theory325's improved bounds give

    0<=S_a'<=2,  -1/gamma<=S_aa''<=0, ||P_a'||_HS<=1/gamma.

For Z=V, its norm one instead gives

    |S_e'|<=2, -4/gamma<=S_ee''<=0, ||P_e'||_HS<=2/gamma.

Integrating twice bounds the signed Taylor remainder between
`-delta²/(2 gamma)` and zero for a, and between `-2 delta²/gamma` and zero
for e, whenever the full segment stays in the certified box. The physical
operator is `ell^-2 H`; sum and remainder bounds divide by ell². Coefficient
fibre multiplicity is separate and is not hidden in these rank-two formulas.

## 3. Exact coupled polynomial residual

Take the inherited actual-domain polynomial trial vectors, normalized to
`psi_s,psi_o`, and let W have columns `(psi_s,0),(0,psi_o)`. Put

    q=<psi_s,t psi_o>, x_j=<psi_j,t² psi_j>.

The compression has diagonal entries equal to the scalar trial means shifted
by b and -b, and off-diagonal entries e q. If v_s,v_o are the respective
scalar variances, orthogonality of the two sectors gives the exact identity

    ||HW-W(W*HW)||_HS²
      =v_s+v_o+e²(x_s+x_o-2 q²).

All quantities are rational after squaring the normalized overlap:
`q²=<w_s,t w_o>²/(||w_s||² ||w_o||²)`. No irrational normalization or
quadrature is substituted. The coefficient is nonnegative by orthogonal
projection. Convex endpoint maxima bound each variance on the a-window;
replacing e² by E² gives the uniform residual R². The actual compression is
bounded above by U, so the same Sylvester integral as Theory325 proves

    eta=||(1-P)W||_HS² <= R²/gamma²,
    |Tr(PZ)-Tr(W*ZW)| <= 2 sqrt(2 eta) ||Z||.

This certifies the actual cluster response. It is not the derivative of the
trial eigenvalue. The default exact q² is strictly positive and the output
potential-response interval lies strictly inside `[0,2]`. For V the trial trace
is zero; a symmetric certified interval still bounds the genuine response.

## 4. Full heat trace and a coupled infinite tail

At fixed a,b,e, Weyl min-max gives for globally ordered eigenvalues
`|lambda_k(H_e)-lambda_k(H_0)|<=|e|`. Consequently the physical full heat trace
lies between `exp(-h|e|/ell²)` and `exp(h|e|/ell²)` times its inherited
uncoupled trace enclosure. These exponentials are outward rational enclosures.

Let N be the number of retained terms in each uncoupled scalar sector. The sum
after the first 2N globally ordered uncoupled eigenvalues is at most the sum
of the two scalar tails after N: the smallest 2N terms maximize the removed
heat sum. Thus the inherited full geometric tail, multiplied by
`exp(h|e|/ell²)`, bounds the coupled ordered tail after 2N. The a-derivative
absolute tail is at most `h/ell²` times that tail, because `0<=X<=I`.
For this ordered cutoff the derivative statement is almost everywhere and as
one-sided bounds: a multiplicity crossing the cutoff can prevent two-sided
differentiability. The full heat trace is not subject to that artificial cutoff.
This is not a finite truncation identified with the full heat trace.

Tensoring with `pM_N(C)` multiplies the heat quantities by `rank(p)*N`, not
`rank(p)/N`. The resulting positive operator is not asserted to be the square
of a new first-order RDIC operator. No action, building map, boundary map,
equivariant chain comparison or perfectoid adapter follows from these bounds.
The blind deck-action commutator remains a valid obstruction to that shortcut.

## 5. Source challenge: certified approximate KE metrics

Read-only source: `../poly-assist/sources/arxiv/2609.32655`, version v1,
submitted 2026-09-26, source archive SHA256
`43ac65a73524547bb62508848123b8631dfc681cf8fffab06fca42cd62cb1e66`.
The complete INTRO, PERTURB and DATA files were read, along with PRELIM lines
330–399, APPROX lines 824–885 and ESTIMATES lines 1790–2041. The rest of the
paper's computer-assisted estimates and companion numerical repository were
not independently reconstructed.

`PERTURB.tex`, `theorem:fixed-point`, uses `F(u0+v)=E+Lv+N(v)`, invertible
L, `N(0)=0`, residual/inverse/quadratic-Lipschitz constants alpha1,alpha2,alpha3,
and the exact gates

    alpha2*alpha1+alpha2*alpha3*r² <= r,
    2*alpha2*alpha3*r < 1.

In the paper the spaces are the invariant `H5 -> H3` Sobolev spaces for the
specified approximate metric on the third Del Pezzo surface. Its linearized
operator is `-Delta/2+e^F`, whose spectral inverse bound is an absolute gap,
not a positivity assertion. The nonlinear estimate includes its own Sobolev
multiplication constant and exponential factor. The printed residual upper
bound `1.634476e-27` and correction bound `1.711300e-18` are source-scoped;
neither is a constant for our one-dimensional operator. Metric positivity,
symmetry, Sobolev norms and the actual certified source data may not be dropped.
The source's global KE existence/closeness theorem is not reproved here.

File SHA256 pins:

| Source file | SHA256 |
|---|---|
| `MASTER/INTRO.tex` | `89ce9275471cb7d647387b2846066c3b2b1f5ec80836c30b684486f3d64961c8` |
| `MASTER/PERTURB.tex` | `199e005a4832af47e5f2b6fdeef6bf9b6ed21ae4c5a6996620cc2d32cafda74d` |
| `MASTER/DATA.tex` | `091062bcf13e791b3446acc7173413928660a957b9c1d0dd60a49d3de0c825d9` |
| `MASTER/ESTIMATES.tex` | `b6b61dc53d6d3512780b49129089db577723ce04418c862ff2c12f72bf2bf649` |
| `MASTER/APPROX.tex` | `c87bedf18c91b8a6a7b96b121d1a82a0a5abbf78c2cb6e1f35979f0c2efe45f6` |
| `MASTER/PRELIM.tex` | `8dc9c308f78a9de1f909ad21e5807487930e6ec4261fb9a11ccb1a38a503d54a` |

## 6. An actual-domain Newton correction with locally proved constants

The transferred mechanism is now instantiated in a different, explicit
infinite-dimensional receiver, not merely a constants-only scalar checker.
Work over the real Hilbert pair with a>=0, `|b|<=4`, `|e|<=1`, and let

    u0=kappa*(t²-3t⁴/5, t-t²), 0<=kappa<=1/4,
    E0=(eta*t*(1-t),0), eta>0,
    f=H u0 + u0 componentwise-squared + E0.

The polynomial u0 belongs to the actual D_s plus D_o domain: its singular
factor derivative `u_s'+u_s/t` vanishes at both endpoints, and its regular
component is Dirichlet. Both components are nonnegative. Define
`L=H+2diag(u0)` on the unchanged domain and `delta=9-|b|-|e|>0`.
The inherited forms give L>=delta I and

    ||u'||_2² <= <Lu,u>+(|b|+|e|)||u||_2².

For `u=L^-1 g`, Cauchy-Schwarz and coercivity yield
`||u||_2<=||g||_2/delta` and `||u'||_2<=3||g||_2/delta`. Since both
components vanish at t=0,

    sup_t |u(t)|_(Euclidean) <= ||u'||_2,
    ||L^-1||_(L-infinity -> L-infinity) <= 3/delta = C.

No finite trial spectrum is used in this inverse estimate. In the complete
real Banach space X of essentially bounded vector functions, set

    T(v)=L^-1(E0-v componentwise-squared).

This map is defined on the entire closed X-ball; the unbounded L itself is not.
We therefore prove the contraction for T directly instead of pretending the
paper's operator F is defined on every L-infinity vector. Its image lies in
the actual operator domain because the right-hand side belongs to L2.
The pointwise inequality
`|v²-w²|_2 <= (|v|_2+|w|_2)|v-w|_2` gives

    ||T(v)||_infinity <= C*(eta/4+R²),
    ||T(v)-T(w)||_infinity <= 2 C R ||v-w||_infinity.

If `C*(eta/4+R²)<=R`, `q=2CR<1`, Banach's theorem supplies a unique fixed
point in the ball. It lies in the actual domain and `u=u0+v` solves
`Hu+u²=f`. The solution is unique among actual-domain solutions in this ball,
not globally. Iteration from zero has rigorous error

    ||v_infinity-v_k||_infinity <= q^k*C*(eta/4)/(1-q).

The default a=1,b=0,e=1/4,kappa=1/32,eta=1/8,R=1/16 gives
`delta=35/4`, `C=12/35`, `q=3/70`, invariant image radius `27/2240`, and
correction bound `3/268`. Exact polynomial output verifies the stated forcing
and residual. The service proves existence of the iteration and encloses its
error; it does not claim to have numerically applied the infinite-dimensional
inverse. No produced object is a Kähler-Einstein metric or a global geometric
comparison. This is a local semilinear PDE correction with source-inspired,
independently reconstructed analytic constants.

## 7. Executable boundaries and residuals

`apoly/theory326_spectral.py` offers `fixture()/analysis()` for the coupled
cluster, `trace_fixture()/trace_analysis()` for the cyclic approximation and
`contraction_fixture()/contraction_analysis()` for the native correction.
All return literal packet certificates. The spectral port preserves inherited
trial dimension 1..4, inverse steps 0..4, bits 8..24 and heat prefix 1..32;
adds coupling radius at most one and comparison exponent at most four; and
rejects changed domains, user-supplied gaps or arbitrary coupling matrices.
Finite companions are one origin family per mathematical receiver.

Residuals: no global off-diagonal first-order RDIC realization, no quantitative
individual avoided-crossing gap, no new lattice action or building map, no KE
metric reconstruction, no benchmark-wide condensed realization. The source
global theorem remains source-scoped; local continuum proofs are written proofs,
not inferred from test counts.
