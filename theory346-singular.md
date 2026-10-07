# Theory346 singular lane — capacity, exact orbifold spectra and no mass loss

Fresh bounded constructor packet, after the Theory346 blind halo was frozen.
Baseline `bab8ff5cca61a4e6adb5b93c0da5b8c359c43a07`; scope is
`theory346-metric-scope.md`, with the Theory345 atlas/grammar pins in
`theory346-baseline.json`. This file is an advisory mathematical construction;
root adjudication is the promotion boundary and `automatic_promotions=0`.
The corpus mirror is read-only. No author programs were executed.

## 1. Frozen source mechanism and its boundaries

The source is `2609.28986v1`, *Ricci entropy, RCD structures and Kähler
spaces*, mirrored at
`../poly-assist/sources/arxiv/2609.28986v1/source/Kahler_RCD.tex`, SHA256
`00c6519ceffd695c66571a952c9a8500b592aff3d99bbafc83619f38d4d6a601`.
Exact anchors inspected:

- 435–481: compact normal Kähler klt space of complex dimension n>=2,
  adapted volume, bounded potentials and L^p density, p>1, and Ricci lower
  bound on the regular locus. These are source-global hypotheses.
- 789–839: fixed smooth compact resolution Y; the approximation has
  `omega_j=pi*theta+epsilon_j theta_Y+ddc u_j`, epsilon_j decreasing to zero,
  uniformly bounded u_j, uniformly L^r volume density for some fixed r>1,
  and smooth local convergence outside the exceptional set.
- 895–943: ordinary zero 2-capacity cutoffs, finite-energy removal and weak
  differential inequalities. The test-function boundary error uses ordinary
  L2 gradient norms, not a stronger weighted-capacity assumption.
- 987–993 and 1038–1221: real Laplacian convention, logarithmic gradient
  estimate and guarded Sobolev/Moser upgrade. Seed logarithmic energy and
  the J-invariant Hessian bound must actually be available.
- 1492–1529, 1570–1641: negative-Ricci entropy and the closed smooth
  approximating-manifold Hessian/log-energy estimates.
- 1643–1758: two min–max inequalities; uniform bounded eigenfunctions and
  uniformly integrable densities prevent exceptional-locus mass loss.

The reusable mechanism is capacity removal plus recovery of finite trial
spaces, followed by compactness with retained norms. Ricci entropy is an
input to the source's logarithmic gradient-energy estimate. It is not a
numerical substitute for an eigenvalue, heat kernel or spectral projector.
We do not infer a smooth resolution approximation from a singular target.

## 2. An actual matched singular receiver

For L>0 put `T_L=R^4/(L Z)^4` with its standard flat metric and complex
coordinates `z1=x1+i x2`, `z2=x3+i x4`. Let iota(x)=-x and set `X_L=T_L/iota`.
Its sixteen fixed points have each coordinate 0 or L/2. Away from them,
the action is free and preserves the flat metric, complex structure,
orientation and de Rham differential. The singular local chart is
`C^2/{+1,-1}` with invariant coordinates `(a,b,c)=(z1^2,z1 z2,z2^2)` and
relation `ac=b^2`. This is an actual compact Kähler quotient orbifold, not
a trace-dimension realization of a four-dimensional space.

For completeness, the A1 chart admits a resolution with coordinates (u,w)
mapping to `(a,b,c)=(u,uw,uw^2)` and a second chart with
`(u',w')=(uw^2,1/w)`. The exceptional curve is the zero section of O(-2).
The invariant canonical form satisfies
`dz1 wedge dz2=(1/2)du wedge dw` on the first chart, extending without a
zero or pole along that exceptional curve. Its discrepancy is zero, hence
greater than -1. The isolated quotient points are klt. This local resolution
does not construct any metric family on the global resolution.

The receiver measure is ordinary Riemannian quotient volume:

`integral_X f dmu=(1/2) integral_T f composed with quotient dvol`,
`mu(X_L)=L^4/2`.

The finite singular set has measure zero. The completion of the regular
locus is the metric quotient X_L: in each four-dimensional cone one can
detour around its vertex with additional length tending to zero. Thus the
regular-locus intrinsic distance has the same completion. No general RCD
theorem is needed to identify this specific metric and measure.

## 3. Explicit ordinary 2-capacity and removal

Choose a nonnegative normalized C-infinity mollifier supported in (-1/8,1/8).
Convolve it with the function that is zero up to 5/4, increases with slope 2
up to 7/4, and is one thereafter. The resulting profile eta is smooth,
between zero and one, has derivative at most 2, is zero for s<=9/8 and one
for s>=15/8. Around each fixed point use eta(r/epsilon), and set the global
cutoff chi_epsilon equal to one outside those balls. It is invariant under
iota, smooth on the regular locus and zero on a neighborhood of every
singular point. For `0<epsilon<=L/16`, its transition balls of radius
2epsilon are disjoint. The four-ball volume is `(pi^2/2)R^4`; passing to
the quotient gives

`mu(supp(1-chi_epsilon)) <= 64 pi^2 epsilon^4`,
`||1-chi_epsilon||_2^2 <= 64 pi^2 epsilon^4`,
`||grad chi_epsilon||_2^2 <= 256 pi^2 epsilon^2`.                 (1)

The companion uses the strictly larger rational bounds 1024 epsilon^4
and 4096 epsilon^2, from `pi<4`. In particular the sixteen points have
ordinary zero 2-capacity. No W^{1,2+delta} or weighted cutoff claim is used.

Here is the removal argument rather than just a capacity label. If u is
locally W^{1,2} on the regular locus with finite full norm, truncate its real
and imaginary parts at height N. For either bounded truncation v,

`||grad(chi_epsilon v)-grad v||_2`
` <= ||(1-chi_epsilon)grad v||_2 + N||grad chi_epsilon||_2 -> 0`.

The L2 difference tends to zero by dominated convergence. Local smoothing
approximates chi_epsilon v by smooth compactly supported regular-locus
functions; then N tends to infinity. Hence all such finite-energy u belong
to the closure of `C_c^infinity(X_reg)` in the full W^{1,2} norm. Conversely,
that closure consists of finite-energy functions. Pulling back and repeating
this argument on the flat torus identifies the scalar form domain with the
invariant subspace of H1(T_L). The norm on the quotient is half the lifted
norm; multiplication by 1/sqrt(2) makes pullback unitary.

For this removal statement, write `Delta_geo=div grad`, the source's
nonpositive Laplacian. The same truncation/cutoff proof extends a weak
inequality `Delta_geo u>=-F`
for smooth regular-locus u with finite energy and F in L2. For bounded
nonnegative zeta in W^{1,2}, test with chi_epsilon zeta after local
nonnegative smoothing. The extra pairing has magnitude at most
`||zeta||_infinity ||grad u||_2 ||grad chi_epsilon||_2`, which tends to zero.
The limiting inequality is
`integral <grad u,grad zeta> <= integral F zeta`. This is a written
receiver-local proof of the source removal mechanism with explicit cutoffs.

## 4. Exact Fourier spectrum and the native full complex

The complete torus Fourier basis is `exp(2pi i k.x/L)`, k in Z^4. Involution
sends k to -k. The scalar invariant subspace has one constant and one cosine
for each nonzero orbit `{k,-k}`. With the chosen quotient volume, the
normalized scalar constant is `sqrt(2)/L^2`; a nonzero normalized cosine is
`(2/L^2)cos(2pi k.x/L)`. Consequently the complete scalar Friedrichs spectrum
is

`lambda_0=0`, `lambda(k)=4pi^2 |k|^2/L^2`, k modulo k~-k, k!=0.  (2)

The spectral operator here is `L_real=-Delta_geo=-div grad`, the positive
real Laplacian. Write `L_complex=-Delta_omega` for the positive complex
Kähler convention; its eigenvalues are half as large, since
`Delta_geo=2Delta_omega` and hence `L_real=2L_complex`.
The first positive real eigenvalue is `4pi^2/L^2` with ordinary multiplicity
4. At squared frequencies n=1,...,8 the scalar multiplicities are
`4,12,16,12,24,48,32,12`. Each is an integer orbit count, unrelated to a
normalized coefficient trace.

This receiver also has an actual invariant de Rham complex, in integer
degrees 0,...,4. In the orthonormal constant q-form frame, invariance requires
the coefficient to satisfy `f(-x)=(-1)^q f(x)`. Thus coefficients are cosine
type in even degree and sine type in odd degree. At nonzero k, the Fourier
differential is `d=(2pi i/L)k wedge`, with adjoint contraction and

`d^2=0`, `d d*+d* d=(4pi^2|k|^2/L^2)I`.                       (3)

This explicitly changes coefficient parity when q increases; erasing that
parity would erase the native differential. Fourier multiplication defines
the closed differential, its actual adjoint and the selfadjoint total Dirac
operator. Finite Fourier sums form a graph core. Multiplying each such bounded
sum by the cutoffs (1) gives the same core after punctures are removed, for
both d and d*. Therefore the full Dirac domain is the invariant H1 form
space, and its Hodge-square Friedrichs form is the invariant H1 form norm.
This is a proof for this flat receiver, not a claim about general singular
Hodge domains or extensions.

If r4(n) counts the integer vectors of squared norm n>0, the q-form
eigenvalue (2) has multiplicity `binomial(4,q)r4(n)/2`. Harmonic dimensions
are `(1,0,6,0,1)`. The total Dirac has eight zero states, and nonzero
frequencies `+/-2pi sqrt(n)/L`, each sign with multiplicity `4r4(n)`.
To see the equal signs, at a nonzero frequency (3) gives a positive square,
and the even/odd grading anticommutes with Dirac, identifying the two signed
eigenspaces. These are complex Hilbert multiplicities; using a real
cosine/sine basis gives the same integer counts.

An additional ordinary C^m coefficient fibre multiplies every dimension and
trace by m. We do not equip it with a von Neumann algebra or identify m with
`rank(p)/N`. Point-set dimension is four, complex dimension two, chain degree
is q, and Fourier shell multiplicity is a fourth distinct quantity.

## 5. Complete heat traces and an explicit infinite remainder

Write `Theta(q)=sum_(a in Z) exp(-q a^2)`. Absolute convergence follows
from a one-dimensional Gaussian series. The involution trace on torus
q-forms is `(-1)^q binomial(4,q)`: all nonzero frequencies are exchanged,
and only k=0 contributes to that trace. Projecting with `(I+iota*)/2`
therefore gives, for h>0,

`H_q(h)=binomial(4,q)(Theta(4pi^2 h/L^2)^4+(-1)^q)/2`,
`H_total(h)=8 Theta(4pi^2 h/L^2)^4`.                           (4)

These formulas retain all zero modes. Multiplication by m applies afterwards.
Homothety from L0 to L1 multiplies eigenvalues by `(L0/L1)^2`, volumes by
`(L1/L0)^4`, and changes the heat clock to `h(L0/L1)^2`; it does not change
ordinary multiplicities or harmonic dimensions.

For a prefix of shells n<=N set `K=floor(sqrt(N/4))` and q=4pi^2 h/L^2.
If |k|^2>N, at least one coordinate has absolute value >=K+1. Since
`(K+1+j)^2 >= (K+1)^2+(2K+3)j`, put

`T_K <= 2 exp(-q(K+1)^2)/(1-exp(-q(2K+3)))`,
`Theta(q) <= 1+2exp(-q)/(1-exp(-3q))`.

The omitted full torus sum is at most `4 T_K Theta(q)^3` by a coordinate
union bound. Its nonzero scalar orbit sum is at most half that bound.
Multiply by `binomial(4,q_degree)m` for a degree trace. The receiver evaluates
these safe bounds using `36h/L^2<q<64h/L^2`, outward rational exponential
intervals, and literal positive-denominator checks. Its finite prefix is
never equated to the full trace. Fixed rounding precision can keep a reported
tail bound above zero after the true omitted tail becomes tiny.

## 6. A supplied scalar approximation: shrinking Dirichlet holes

Let M_epsilon be X_L minus the closed epsilon-balls around the singular
points. This is an actual smooth compact quotient with boundary. Use the
**scalar** Dirichlet form on H1_0(M_epsilon); it is a boundary approximation,
not the source's smooth closed resolution approximation. Zero extension to
X_L is isometric in L2 and Dirichlet energy, and belongs to the target form
domain. For every ordered scalar index k, min–max gives

`lambda_k(M_epsilon,Dirichlet) >= lambda_k(X_L)`.              (5)

For the reverse bound choose a finite target eigenfunction span. The cutoffs
give `chi_epsilon u -> u` in H1 for every vector in that span, uniformly on
its unit sphere because it is finite dimensional. The L2 Gram matrix tends
to the identity and the energy matrix to the target compression. Hence the
cutoff span remains independent, is contained in H1_0(M_epsilon), and its
largest Rayleigh quotient tends to the chosen target eigenvalue. Thus

`limsup_epsilon->0 lambda_k(M_epsilon,Dirichlet) <= lambda_k(X_L)`.

Together with (5), this proves convergence at every index, including the
ground index and every multiplicity. For a monotone decreasing radius
sequence the eigenvalues decrease to their target values. The perforated
Dirichlet ground is positive, although its limit is the target zero mode.
No equality of finite-epsilon kernels is claimed.

There is an explicit finite trial certificate. Let the complete scalar
shell prefix have dimension `D=1+sum_(n<=N)r4(n)/2` and `Lambda_N=4pi^2 N/L^2`
(replace N by the largest included shell if necessary). For any unit vector
u in this span, Cauchy–Schwarz on its normalized basis gives
`||u||_infinity^2 <= 4D/L^4` and `q(u)<=Lambda_N`. If V_e and E_e bound the
cutoff support volume and energy, then

`||chi_e u||_2^2 >= 1-4D V_e/L^4`,
`q(chi_e u) <= (1+a)Lambda_N+(1+1/a)4D E_e/L^4`, a>0.

Provided the denominator is positive, min–max yields

`lambda_(D-1)(M_e) <=`
`[(1+a)Lambda_N+(1+1/a)4D E_e/L^4]/[1-4D V_e/L^4]`.           (6)

Take a=epsilon/L and the rational V_e,E_e from (1). The denominator tends
to one and the additive error tends to zero, retaining the exact pi^2
coefficient of Lambda_N. Failure of a finite Gram gate declines (6), not the
general capacity theorem. The constant trial independently gives

`0 <= lambda_0(M_e) <= E_e/(L^4/2-V_e)`.                      (7)

For the default N=4, D=45 and epsilon=L/128, these are literal exact rational
bounds. In the fixed L=1 example the ground upper bound is below 1; halving
epsilon decreases it. The code accepts no external spectrum list or claimed
gap certificate.

There is also a direct no-mass-loss proof. Zero-extended normalized low
Dirichlet eigenfunctions have uniformly bounded H1(T_L) norms by (6) and
the unitary lift. Fourier projection to |k|^2<=R has a finite-dimensional
image, while its complement has squared L2 norm at most
`L^2 q(u)/(4pi^2 R)`. Diagonal extraction therefore gives strong L2
convergence on the fixed torus and quotient. Limit functions preserve every
orthonormal pairing. Local elliptic convergence away from the holes passes
the eigenvalue equation to compact regular-locus tests; capacity density
extends it to all target tests. This recovers the complete target scalar
eigenbasis after a diagonal subsequence, with no prescribed basis inside a
multiple eigenspace. The only compactness used is the supplied flat Fourier
realization. No Ricci-entropy, resolution or external heat-kernel producer is
silently inserted here.

## 7. Portable min–max/no-loss kernel for a future resolution family

For a different approximating family, assume compact resolvent, a common
regular open locus, local smooth metric convergence there, and density of
compact regular-locus tests in the target form domain. These give the first
min–max inequality by recovering finite target trial spans. For the second,
one must retain normalized eigenfunctions across the omitted locus.

A sufficient guard is a common reference measure nu on a fixed compact
ambient receiver, densities v_j with `||v_j||_L^r(nu)<=C`, r>1, and uniform
low-eigenfunction bounds `||f_ij||_infinity<=B_k`. For shrinking exceptional
neighborhoods U of vanishing nu-measure, Hölder gives

`sup_j integral_U |f_ij f_mj| dmu_j`
` <= B_k^2 C nu(U)^(1-1/r) -> 0`.                            (8)

The same estimate holds for the local limits by Fatou. Exhaust first outside
U, then send U to the exceptional set: orthonormality survives. Uniform
energy and local convergence give finite limiting energy by Fatou; capacity
removal restores the target form domain. Passing the weak equations and
using test density makes the limits actual target eigenfunctions. Their
(k+1)-dimensional span gives the second min–max inequality. Hence
`lambda_k(target)<=liminf lambda_k(j)<=limsup lambda_k(j)<=lambda_k(target)`.
The argument retains all multiplicities, rather than matching labels in a
crossing eigenspace. It requires these analytic inputs; entropy alone does
not imply (8).

The source obtains B_k from an independently uniform diagonal heat-kernel
bound: `|f_ij(x)|<=exp(t lambda_ij) H_j(2t,x,x)^(1/2)`. Its density guard is
the uniform L^r part of the approximation definition. For the Lipschitz
upgrade, write `h=log(1+|grad f|^2)` and let B be the J-invariant real Hessian
component. On a closed smooth Kähler approximant,
`integral |B|^2=(1/2)integral(Delta f)^2`; for a normalized eigenfunction it
is lambda^2/2. In our flat finite Fourier eigenspaces this identity can be
checked directly: k and Jk are orthogonal, so the squared Frobenius norm of
`(k tensor k+Jk tensor Jk)/2` is |k|^4/2, and Fourier orthogonality integrates
the cross-frequency terms.

The elementary Young/Fenchel bound
`rho h <= rho log(1+rho)+exp(h)` controls the negative-Ricci/log-gradient
pairing. Combined with the source drift calculation and closed-manifold
integration this yields uniform logarithmic energy. The subsequent cutoff
test must send cutoff radius to zero at fixed bounded nonlinear test before
letting that test grow; swapping these steps lacks its error bound. The
Sobolev/Moser step additionally needs its uniform constants and target Ricci
lower bound. Our flat orbifold eigenfunctions already have explicit bounded
gradients, and target negative-Ricci entropy is zero. Neither fact constructs
these estimates for metrics on a smooth resolution.

## 8. Hostile controls and the actual residual

**Density concentration despite bounded functions.** On the auxiliary
probability interval (0,1), take
`v_j=(1-alpha)+alpha j 1_(0,1/j)`, 0<alpha<1, and f_j=1. Each total L2 mass
with respect to v_j dx is one, and the functions have uniform sup norm one.
On every compact subset away from zero, the limit density is 1-alpha.
The limiting regular-locus L2 mass is therefore 1-alpha: alpha mass is lost.
Exactly `||v_j||_2^2=1-alpha^2+alpha^2 j`, so the uniform density guard fails.
This is a sharp algebraic control on (8), not an invented Kähler approximation
or a claim about its Ricci tensor.

**Removal-sign control.** An initial draft reused the symbol Delta for the
source's nonpositive removal operator and the positive spectral operator.
Independent review exposed the invalid mixed-convention implication:
`L_real u>=-F` does not imply `integral grad u.grad zeta<=integral F zeta`.
On X_1 take u=cos(2pi x1), F=-4pi²u and zeta=1+u>=0. The hypothesis is
equality, while the two integrals are pi² and -pi². The corrected removal
statement above uses Delta_geo; equivalently its hypothesis is L_real u<=F.
The spectrum, capacity cutoffs and min–max arguments use the positive operator
and retain their original values. This rejected sign transfer is evidence,
rather than a new selfadjoint-domain assertion.

**Scalar convergence does not promote full Hodge convergence.** The quotient
orbifold has q=2 harmonic dimension six. Its underlying rational H2 also
has dimension six: choose an equivariant cellular subdivision of the torus
without cell inversions, identify quotient cellular chains with the finite
group coinvariants, and use averaging over Q to commute coinvariants with
homology. Involution acts on Hq(T;Q)=exterior^q Q^4 as (-1)^q. Thus the
degree-two invariant homology is exterior^2 Q^4, of dimension six.
Replace each of its sixteen A1 cone
neighborhoods by the local O(-2) resolution disk bundle. Their common
boundary is RP3. Its rational H1 and H2 vanish; a cone has H2=0, whereas the
disk bundle retracts onto S2 and has H2=Q. Mayer–Vietoris in degree two thus
identifies H2 of the quotient with H2 of the common complement and identifies
H2 of the smooth resolution with that same group plus Q^16. The resolution
has b2=6+16=22. Any smooth Riemannian metric on it has 22 ordinary harmonic
two-forms. A future source scalar spectral approximation can therefore never
be silently promoted to equality of full Hodge zero-mode multiplicities with
this six-dimensional target. Collapsing or defect modes would need their own
comparison. No resolution metric approximation is supplied here.

**Dimension/admissibility control.** Removing a point from a circle does not
have this zero-capacity property: the closed circle has a constant zero mode,
while the Dirichlet interval has positive first eigenvalue. Four real
dimensions and the actual quotient action are strict receiver guards. The
port rejects a dimension substitution, a changed action/fixed-point count,
normalized module-trace coefficients, unprovided approximation claims and
failed exact trial/heat denominator gates.

Residual `T346-singular-smooth-resolution-approximation` has status **missing
producer**, not disproved. Reopening requires a specified smooth compact
resolution and Kähler metric sequence, its uniform bounded potentials and
L^r density, local smooth convergence off its exceptional set, and the
uniform heat/eigenfunction estimates needed for (8). The source Lipschitz
lane further requires uniform negative-Ricci entropy. These hypotheses are
not present in the scalar shrinking-hole construction, whose successful
comparison uses a different, explicitly supplied family.

## 9. Executable boundary, verification and root handoff

`apoly/theory346_singular.py` exports `SCHEMA`, `INPUT_SORT`, `OUTPUT_SORT`,
`fixture()`, `analysis(spec)` and standard `receive_packet(spec)`. The latter
returns `accepted`, `analysis={input,result}` and `automatic_promotions=0`.
The output sort is `NativeFlatKummerCapacitySpectralComparison`; the input
sort is `Theory346SingularInput-v1`. The strict supplied-literal port accepts
only flat homotheties of this fixed quotient, an ordinary C^m fibre with
m=1..16, shell cap 1..32, precision 8..24, positive rational heat time and
radius <=L/16. All external rationals are canonical bounded strings. A
finite exact Gram gate and a rounded heat-tail denominator gate are separate
executable guards. They do not limit the general written capacity theorem.

The finite receipt contains actual integer frequency representatives,
ordinary multiplicities, the separate real/complex Laplacian coefficients,
outward heat intervals with an infinite remainder, explicit cutoff norms,
the scalar Dirichlet bounds (6)–(7), homothety ratios, the density hostile,
the degree-two resolution hostile and the missing-producer residual. It does
not evaluate a source metric family or verify arbitrary user analytic
hypotheses. The auxiliary `no_mass_loss_r2` helper computes a conditional
Hölder estimate for supplied constants; its output explicitly refuses family
validation authority.

Verification:

`PYTHONPATH=apoly python apoly/test_theory346_singular.py -v`

Eight focused tests independently reconstruct shell counts by two-square
convolution, verify wedge/contraction cancellation in the native exterior
complex, check units and ordinary multiplicity, reconstruct cutoff/trial
dimension bounds, compare the exponential checker with reciprocal positive
series, stress heat tails and density loss, and reject wrong receivers or
unprovided approximation fields. The written capacity, compactness and
Mayer–Vietoris arguments are not kernel-checked by these tests. The executed
receipt and artifact digests are in `theory346-singular-validation.json`.

Suggested root-only integration interfaces are a native finite-quotient
Fourier receiver, explicit zero-capacity cutoff family, scalar Dirichlet
perforation comparison and conditional no-mass-loss estimate. The entropy
controlled smooth-resolution family remains a producer obligation. All
generated shells and coefficient/homothety receipts are one mathematical
family for trajectory/evidence counting. No atlas, grammar, config, corpus,
benchmark registry or publication was changed by this lane; root decides
those append-only deltas. No training or automatic promotion took place.
