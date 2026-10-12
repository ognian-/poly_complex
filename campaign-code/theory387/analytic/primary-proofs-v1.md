# Theory387 analytic advisory mathematics

All claims below are candidates for root adjudication. The current386 qualifications,
including the actual cyclic pinching ranks27/54, the separately scoped depolarizing
9/72 calculation, current source-domain guards, and the already corrected v2
normalization evaluator, remain controlling. New outer enclosures use320-bit Sage MPFI/Arb, with the retained certified
160-bit original-clock jet as an inner input; no numerical result is a Lean proof. All source mirrors were read only.
The exact question/search chronology is in prospective-questions-v1.json and its
actual atlas/corpus outputs. Literal-binding questions freeze the950 owned inputs
and all historical context addresses before their new prospective probes.

## 1. Small-shape Gamma by boosting, with a different finite-precision regime

Fix a=1/m, 33<=m<=128. Generate X from Exp(rate1/2), accept independently with
A(X)=exp(a log X-X/2-c), c=a(log(2a)-1). The exponent has maximum0 at X=2a.
The accepted density is x^a exp(-x)/Gamma(1+a): Gamma(1+a), not Gamma(a).
The acceptance probability is Gamma(1+a)/(2 exp(c)). Since c<0 and
Gamma(1+a)>=integral_1^2 exp(-x)dx>=exp(-2), p_accept>=exp(-2)/2.
Take a NEW independent uniform V and put Z=X V^m. For z>0 its density is

    integral_(x=z)^infinity x^a exp(-x)/Gamma(1+a)
        * a z^(a-1) x^(-a) dx
    = z^(a-1) exp(-z)/Gamma(a).

Thus the exact unlimited source realizes Gamma(a). This reconstruction uses the
independent Gamma mechanisms in the pinned Funk/GGC texts; the extra power identity
is proved here, not attributed to a theorem those texts did not state.

For B-bit uniform cells, exclude U<eta and proposal X<delta=eta. The probability
of these events is at most eta+delta/2 plus two endpoint grid cells. On the
remaining domain X=-2log U has error <=2/(2^B eta), X<=-2log eta, and the acceptance
function is Lipschitz with constant <=a/delta+1/2. Independence of the acceptance
uniform bounds its uncertainty strip by that error plus grid length. Summing
these errors for J attempts and adding (1-exp(-2)/2)^J is UNCONDITIONAL, including
all stops. The power V^m has Lipschitz constant m on[0,1], so its absolute error
is moderate even when a is tiny; no eta^(-1/a) factor occurs. An independent
Gamma(1) companion supplies the original normalized simplex example. Reject a
sum below rho; its probability is at most2rho using this companion alone.
Normalization has l1 error <=2 sum(component errors)/rho. The inherited unshifted
Fisher bound is4g²(good l1 error+bad probability), used here at g=1.

Shape1/64,128 attempts and128 bits executes with sample bad bound<0.000311 and
explicit cost(3J+1)B. Shape1/96 is a changed test. The supplied bit words test the
finite evaluator; the external product-measure premise supplies the law. No
physical randomness or native Source port is inferred, and a normalizer is not a
sampler. The corrected386 normalizer is used only as its already completed input.

## 2. A narrower actual angular crossing and a new coupled triangle

The actual metric, original Psi, spectral-variance estimate, fixed reference and
exact flat sine averages are retained from386. The new computation increases the
outward three-dimensional cell partition to36 per axis. Only the small full-metric
corrections are integrated; neither a flat Laplacian eigenvalue nor an independently
chosen depolarizer replaces the receiver. The spectral expectation lies between
Psi(mu_f)-Var(L)/(4g0²) and Psi(mu_f), with the inherited complete metric residual.
Its actual Rayleigh interval is[8.99593067456256,8.99981948942553].

For this deck-invariant angular mode the numerator E_f Psi(L_geo) is independent
of q, while Psi(3q) is strictly increasing. Hence its quotient crosses the fixed
positive Hessian threshold at at most one point. Exact interval evaluation gives
positive sign at1981/400 and negative sign at1983/400. Continuity gives one crossing
in(4.9525,4.9575), narrowing the prior(4.945,4.96). At q=4.955 the refined interval
still straddles zero; we retain that failure and make no pointwise sign claim.

In the Fourier basis of the SAME pinching reference use the triangle0--4--8--0,
with amplitudes e,2e,-e. Each edge is off the first-factor diagonal, so E3 tensor Id
kills the whole perturbation. The reference block is diag(1/18,1/9,1/6). The nonzero
triangle product -2e³ distinguishes it from a phase-adjusted path: a path has no
triangle product. Gershgorin bounds at e<=1/576 give strict positivity. Finite
Mercator matrix-log series, with tail r^(N+1)/((N+1)(1-r)), enclose both relative
entropies. BKM is exactly2 sum_edges |e_ij|²(log sigma_j-log sigma_i)/(sigma_j-sigma_i).
Signed triangle candidates are compared at the same reference and amplitude;
the selected values remain state-specific upper witnesses, never a complete infimum.

The actual modular source map uses projectors P_i and GKLS operators sqrt(lambda)P_i,
lambda=Psi(3q). They commute with sigma; frequencies are0 and the Kossakowski matrix
is lambda I>=0. A connected primitive offdiagonal edge graph cannot intertwine this
map: it moves E00 populations whereas pinching fixes E00. Thus the paper's primitive
base constant still cannot be transported. For normalized trace tau9=Tr9/9, use
densities9rho,9sigma; log9 cancels and D_tau9(9rho||9sigma)=D_Tr9(rho||sigma).

## 3. A complete Clifford estimate for a different retained source seminorm

The old all-pairs directional seminorm has the Pauli factor3 obstruction. Retain
instead the full Clifford matrix norm on the finite Toeplitz operator system
E_N=rho_N(C(T3)), with rho_N(a)=P_N a P_N and the source CP return
sigma_N(T)=|Lambda_N|^-1 sum_(k,l) T_kl exp(2pi i(k-l).theta).
The inherited torus text proves complete positivity; directly, this is a vector
state in the Fourier phase vector. Translation equivariance gives
partial_j sigma_N(T)=sigma_N([D_j,T]) with the usual i factors. Therefore the
CP amplification Id_Clifford tensor sigma_N bounds the complete FLAT Clifford
seminorm by its finite source norm. This argument works at every ancillary size.
It is not a scalar directional estimate.

Write H^-1/2=I+B. Its operator norm satisfies ||B||<=delta=1-1/sqrt(C),
C=3724/3721. Extracting each coefficient of sum gamma_j tensor A_j by a normalized
Clifford trace is a complete contraction. Then

    ||sum gamma_j tensor(H^-1/2 A)_j||
    <=(1+3delta)||sum gamma_j tensor A_j||.

Indeed the B part is the sum over k of gamma(B e_k) tensor A_k, each at most
delta times the original Clifford norm. Conversely the comparison to the actual
metric costs1+3(sqrt(C)-1). This gives a declared COMPLETE return bound close to1,
not exactly1 and not a factor that vanishes with the cutoff. The Pauli symbol has
finite source norm3, so the old obstruction is neither forgotten nor contradicted.

On the Toeplitz source, rho_N sigma_N is the Fejer multiplier on differences k-l;
on functions sigma_N rho_N is the same product Fejer convolution. For torus
distance, the one-dimensional estimate K_N(x)<=min(N+1,1/(4(N+1)x²)) gives
E|x|<=(1+log(N+1))/(N+1). Summing coordinates gives the displayed conservative
three-dimensional first moment. Integrating the derivation along translations
proves BOTH roundtrip norm estimates. This second statement is restricted to
E_N; arbitrary matrices are not Toeplitz and do not inherit it.

All translations, hence all angular deck shifts, act by phase conjugation; branch
cyclic actions are retained separately. For a nonconstant Toeplitz real Fourier
mode the CP Kadison variance is nonzero, so this remains a nonmultiplicative
return. The construction uses the source Haar representation. It does not claim
preservation of the actual nonconstant volume state, or the source's exact C1
isometry hypothesis for the full variable metric. Those are explicit residuals.

## 4. CIR zero parameters and a genuine conditioned interior law

For L=x d²+(A-bx)d on fixed[e,R], e>0, 0<A<1, set killing V=lambda+kappa/x.
At lambda=kappa=0 the lower-exit probability is
H(x)=(S(R)-S(x))/(S(R)-S(e)), S'=x^-A exp(bx).
Directed integration encloses its numerator and denominator without a Kummer
parameter singularity. For all lambda,kappa>=0 use fundamental functions
f1(e)=1,f1'(e)=0 and f2(e)=0,f2'(e)=1. The ODE is
f''+(A/x-b)f'-(lambda/x+kappa/x²)f=0. Positivity and variation of constants give
f2'>=exp(-integral_e^x(A/u-b)du)>0. Thus uniformly in the parameters

    f2(R)>=(R-e) exp[-(A/e+b)(R-e)]>0.

This is a uniform BOUNDARY determinant, not an assertion that unnormalized
Kummer M/U determinants remain numerically well conditioned in every parameter.

Let k=(A+bR+1)/e and v=C(1-exp(-k(x-e))), C=exp(k(R-e))/k. A direct calculation
gives Lv<=-1 on the interval and v>=0 at both endpoints. Stopped Dynkin yields
sup_x E tau<=C. Hence
|F_(lambda,kappa)-F_(lambda',kappa')|<=C(|delta lambda|+|delta kappa|/e)
by |exp(-u)-exp(-v)|<=|u-v|. This proves uniform zero-parameter convergence on the
fixed stopped interval, without exchanging e->0 and parameter limits.

Condition on exiting at e before R. The transform is F/H, and the Doob generator
is x d²+(A-bx+2xH'/H)d. It is meaningful on the interior and becomes singular
at the conditioning boundary R as expected. A segment after an excursion has
attained height h uses the strong Markov property and the SAME source convention
n(T_h<zeta)=1/S(h). Both original inverse-radius zero-endpoint clocks remain
infinite. No whole finite-clock excursion or autonomous fraction law is asserted.

## 5. New joint contact scaling and an actual domain obstruction

Use the exact fixed-lattice spectrum: toral sum exp(-4pi²t|k|²/h) plus central
sum_(n>=1) n exp(-pi² h n² t)/sinh(2pi n t/h). The latter includes both signed
central modes and oscillator multiplicities; it is not a one-copy approximation.
Choose h=c t^-1/4, c in[1,4],0<t<=1/16. This changes BOTH parameters.

Gaussian integral comparison and sinh x>=x give the uniform bounds

    toral <= (1+sqrt(h/(4pi t)))²,
    central <= sqrt(h)/(4pi^(3/2)t^(3/2)).

For x>=0, 0<=1-x/sinh x<=x²/6. This follows on x<=sqrt(6) by comparing the
power series of sinh x with x/(1-x²/6), and is immediate beyond sqrt(6).
Replacing the central denominator by its leading linear term therefore has
error at most h/(2pi t)*(2pi t/h)²/6 * sum n² exp(-a n²), a=pi²th.
The latter sum is bounded by integral_0^infinity (x+1)² exp(-a x²)dx, whose
three terms are displayed in the checker. These are whole-spectrum bounds,
uniform in the declared joint range. After Poisson summation the central
-h/(4pi t) and toral+h/(4pi t) terms cancel. The leading power is t^-13/8,
while t/h³=c^-3 t^7/4 tends to0. The exact systole is2/sqrt(h) in this range,
so t/sys²=ct^3/4/4 tends to0; the local expansion is not used in a collapsing
short-geodesic regime without checking this ratio.

The source Robin map is tested on the constant function. The closed contact
operator has1 in its domain and L1=0. On a genuine Robin domain with beta>0,
partial_n1+beta*1=beta is nonzero. Thus the identity/unit-preserving proposed
map fails the domain condition before any eigenvalue derivative is transported.
The nonzero boundary half-power heat coefficient supplies a second independent
spectral falsifier. Neumann beta=0 is a different boundary case and remains a
separate question. Complete historical contact heat coefficients are inputs.

## 6. Original Thorin alpha=5/2 and a genuinely new finite Fox-H list

The exact original Laplace exponents add, so X5=X2+X2+X1 for independent laws.
The source cut represents X2 and X1 by positive decreasing component densities.
The alpha1 density satisfies f2<=8/3; f1 is singular at0 and is never assigned
a finite endpoint maximum. For z>=0 evaluate
f4(z)=z integral_0^1 f2(zu) f2(z(1-u))du by outward interval rectangles. Then
f5(x)=integral_0^x f1(y) f4(x-y)dy. On[delta,x] use a dyadic partition and the
whole interval for x-y, since f4 need not be decreasing. On[0,delta] use
f4<=8/3 and P(X1<delta)<=e L1(1/delta)<=e c1 sqrt(delta).
Every inner cut quadrature has the inherited explicit small-cut and far-tail
bound. The coarse positive result at x=1 is[.0027380,.4193582]; its width is
reported, not hidden as high-precision evaluation. Refinement is a callable
numerical improvement, not a new law identity.

The new candidate is c B G, with B~BetaPrime(alpha,1/2), G~Gamma(k,1), independent,
k=alpha+1. Its Mellin transform is
c^z Gamma(alpha+z)Gamma(1/2-z)Gamma(k+z)/(Gamma(alpha)Gamma(1/2)Gamma(k)).
This is a finite H_(1,2)^(2,1) list. Both open strip boundaries are(-alpha,1/2).
Choose c so its large-s Laplace coefficient equals the original c_u; the required
factor includes E G^-alpha=Gamma(k-alpha)/Gamma(k). The small-s square-root
coefficient is2sqrt(c)Gamma(alpha+1/2)/Gamma(alpha)*Gamma(k+1/2)/Gamma(k).
At alpha5/2 it differs from the original u pi sqrt(3)/4 by a strictly negative
interval around-.0504568359. Thus this DIFFERENT list is rejected. Because the
endpoint coefficient already falsifies identity, no claimed interior equality
is evaluated; the remaining request for a candidate passing all endpoint and
interior tests stays pending. No universal finite-Fox-H no-go is inferred.

## 7. Literal source KSD objective, identifiability and a new source-law family

The pinned GGC source, equation(stein-ggc-integral), assumes a positive Thorin
measure with finite integral||s||. For the changed finite support(1,3,5), weights
w_i>0 summing to1, that assumption holds. On f_c(x)=exp(-cx), c>0, its actual
operator is (x-k_w(c))exp(-cx), k_w(c)=sum w_i s_i/(1+cs_i). Both iterated
source integrals are absolutely bounded: xe^-cx<=1/(ec) and k_w<=1/c.
For the positive finite-feature kernel sum_c f_c(x)f_c(y), the source KSD
population objective at true w0 is

    J_S(w)=sum_c L0(c)²[k_w0(c)-k_w(c)]².

This is literally a source KSD/MSDE objective, with the empirical version the
source off-diagonal U-statistic. It is not the previous squared-Laplace objective.
In chart w3=1-w1-w2 its Hessian is2 sum_c L0² v_c v_c^T, where
v_ci=s_i/(1+cs_i)-s3/(1+cs3). At w0=(1/2,1/3,1/6) the determinant is positive
~1.92737e-5. The squared-Laplace Hessian instead has log(1+cs_i)-log(1+cs3).
The nonzero exact interval H_S11 H_L22-H_S22 H_L11 rejects even a scalar-multiple
identification on this declared chart. No unspecified statistical Fisher tensor
is substituted. Bounded feature/evaluator errors propagate through the displayed
Gram outer products; full-vector support fusion is mandatory.

Full transform identifiability follows from the poles of the rational function
k_w(c), or the source injectivity theorem with its exact hypotheses. The finite
three-feature objective does not by itself prove global identification of an
unrestricted Thorin measure. Nor do the source MSDE asymptotic normality conditions
follow from this local Hessian.

A new independent source family is X=2E1+5E2, E_i~Exp(1), on each of two disjoint
product-bit legs. This is a genuine finite GGC different from the old continuous
original-u2 Thorin source. The local typed engine translates a raw named question;
only declared source bits are raw, and the retained pair is produced by execution.
The observer uses the actual k(c)=2/(1+2c)+5/(1+5c). All source histories and the
external independence premise are retained. A shared-leg input is rejected.
At budget1 the intermediate source is useful partial progress; budget2 executes
the observer. Symbolic and fixed reviewed ranking see one dependency-closed
candidate and tie at equal checker budgets. Effective sample size is one mechanism
family; no learned or statistical holdout superiority is claimed. This is a local
pilot with zero installed global native rules.

## 8. The changed initialized event and its corrected ruled diffusion

Consume the new integral lane's literal initialized machine at p=3/7 and frontier2.
The event work0=1,work2=0 has exact mass eta=p(1-p)=12/49. It is not an arbitrary
normalizing constant. The history retains its full marks and evolves by the
actual initialized forward transition; it is not stationary. Append an INDEPENDENT
CIR coordinate dY=(1-Y)dt+sqrt(2Y)dB. Its one-time stationary Gamma(1,1) law and
finite transition kernel are inputs from386; what changes here is the literal
attainable event and the actual ruled chart composition.

For U=eta exp(-Y), Ito gives
Gamma(U,U)=Y U² and L U=(2Y-1)U. For z=x/8,W=y+z², push the full second-order
operator by the Jacobian AND its Hessian drift. In the added Y direction the
symbol is rank1; the original deterministic recorder derivation has rank0.
On the separating core W,W² the additional Gamma(W,W)=Y is nonzero. This is an
exact obstruction to identifying the deterministic source with the added-noise
process. The original Psi angular generator is nonlocal and has its own domain;
equality of a scalar metric cannot identify it with this local CIR operator.

The integral lane's fourth-route producer supplies the full four attained branches,
common clearances, prism seams and source-law pushforwards. Its overlapping charts
have transition(z,w)->(z,w+z³), third jet b2'=b2+3z²b1+18zv1a1+6v1³, with the
inverse cotangent variance. Applying the source top-b-degree projection kills the
lower terms and produces the actual weight5 quotient; the cubic term is not
silently deleted from the FULL jet. Its law is singular on the retained totally
real support, not the ambient Kahler volume law.

For source action14 the literal weighted force residual is consumed, not set to
zero by defining the force afterward. On rho=1+x and uncut velocity
(a x+c_x',-a y+c_y'), the viscous/pressure/prescribed-force residual is
(-a nu/(1+x)+c_x''-f_x+x(a²+a'), c_y''-f_y+y(a²-a')) plus grad p/rho.
The separate zero-force hostile at the origin gives(-1,0). Full cutoff first
through third derivatives and temporal seams remain in the supplied symbolic
formula. The original prescribed force/core is still an exact missing producer.

## 9. An explicit relative Doeblin pair for the actual geometry and original Psi

Keep epsilon³=1/64 and g=(2pi)²H. With d=6pi<19 and a_i=e^(i phi_i)/(64+sum e^(i phi)),
|a_i|<=1/61, |partial a_i|<=d(1/61+1/61²)<1 and
|partial²a_i|<=d²(1/61+3/61²+2/61³)<7.
Consequently each |partial H_ij|<=2/61 and each
|partial²H_ij|<=2+14/61<3. The coarser bounds1 and100 would also be valid,
but the following curvature estimate uses these displayed stronger bounds.
Since ||H^-1||<=1, each Christoffel coefficient is bounded by9/61.
The inverse derivative satisfies ||partial H^-1||<=||partial H||<=6/61.
Therefore each Christoffel first derivative is bounded by
(9/2)*(6/61)*(2/61)+13.5=54/3721+13.5<14.
The coordinate Ricci formula has at most6 derivative and18 quadratic terms per
entry, giving |Ric_ij|<85. Thus its quadratic norm relative to g is less than
3*85/(4pi²)<7. We use the safe Ricci lower bound Ric>=-100g. The diameter
squared is at most3pi²C, C=3724/3721, by shortest flat torus representatives.

Here is the actual analytic heat estimate, not a supplied numerical minorant.
For positive heat u and f=log u, Bochner plus Ric>=-K gives the standard maximum-
principle inequality, for alpha>1,
|grad f|²-alpha f_t <= n alpha²/(2t)+n alpha² K/(2(alpha-1)).
It follows by applying the maximum principle to t(|grad f|²-alpha f_t), using
(Delta f)²/n and completing the nonnegative grad f term; starting at a positive
epsilon and letting epsilon->0 handles the kernel pole. Integrating this
inequality along a minimizing space-time path, with alpha=2,n=3, gives

    u(s,z)<=u(t,y)(t/s)^3 exp[d(z,y)²/(2(t-s))+3K(t-s)].

Apply this to the actual normalized heat kernel and integrate z. At s=t/2 and
t=1 its mass is1, hence p1(x,y)>=2^-3 exp[-diam²-150]. The finite fourth deck
coordinate at q has minimum transition weight(1-exp(-3q))/3. The other deck
coordinates are convex averages and preserve this lower bound. The regular-
representation matrix-kernel proof of361 therefore gives the COMPLETE positive
minorant P1>=eta_geo(1-exp(-3q))E_infinity, with E_infinity the actual C[G]
expectation. It is not a scalar reset.

Let S_tau be the original subordinator. Since
Psi(1)>=exp(-1)log(7/4)/2 by restricting its defining integral to y in[0,1],
P(S_tau>=1)>=1-exp[1-tau Psi_lower(1)]. Choose tau=32 and changed q=7/4.
For s>=1 the heat minorant persists by the semigroup law. Subordination gives
T32>=eta E_infinity, eta approximately1.0838382823e-79. The small number is
an honest coarse bound; it is neither fitted nor declared sharp. It feeds the
inherited complete sector/derivative proof with the same predual domain. Transfer
to any of the97 watched bindings still requires that binding's actual operator,
state and core map. A free-group or different physical receiver does not inherit
these constants merely by name.

## 10. Finite entropy beyond all-Lp smoothing and an actual initial energy defect

First the power family r^-beta,1/2<beta<3/4, gives finite entropy but lies outside
L2. Its exact tails are evaluated. The old all-finite-Lp smoothing argument fails
for original-clock times t<=3beta because it simultaneously requires p>3/t and
p<1/beta. This identifies the precise early-time estimate missing from that proof;
it is not a proof that production UI is false.

A sharper changed class is f(r)=1/[r log(1/r)^p] for0<r<exp(-2),2<p<=3,
patched positively and boundedly elsewhere. Use the deck-invariant local distance
r=2dist(3theta1,Z), normalize by the actual comparable volume, and multiply by
R=sigma+e(E04+E40), 0<e<=1/144. Then E3R=sigma, R is faithful and noncommutes
with the SAME sigma. The resulting density has finite relative entropy and is
outside EVERY Lq,q>1. With v=log(1/r), the mass tail is integral_L^infinity v^-p dv
and the leading entropy tail is bounded by integral_L^infinity v^(1-p)dv.
The actual smooth density and normalization supply only bounded comparison factors.

For the original clock the Levy density is
nu(t)=(1/(2t)) integral_0^infinity exp(-y) exp(-4y²t/3)dy, so nu(t)>=c/t for0<t<1.
The smooth uniformly elliptic local heat parametrix gives a positive lower bound
ct^-3/2 on |x-y| comparable to sqrt(t), uniformly on a fixed interior coordinate
patch. Integrating times comparable to |x-y|² gives subordinate jump kernel
>=c|x-y|^-3. Restrict the two transverse variables to a cone with separations
comparable to |r-s|; integration produces the one-dimensional lower bound
c/|r-s|. Small-time same-branch deck probability is bounded below, so this remains
a lower bound for the actual joint original generator.

For r small and 2sqrt(r)<s<r^(1/4), f(s)<=f(r)/2 and
log f(r)-log f(s)>=c log(1/r). Integrating ds/s over this interval supplies another
c log(1/r). The positive jump-production integral is therefore bounded below by
c integral f(r)log²(1/r)dr = c integral^infinity v^(2-p)dv = infinity.
For the constant faithful matrix R, the matrix logarithms differ by the scalar
log f(r)-log f(s), and Tr R=1, so the same lower bound is literal on the
noncommuting amplified receiver. This proves INFINITE INITIAL original jump
production for a finite-entropy state. It is an actual energy defect, not use of
the source's local square-root chain rule. Infinite production at a single time
does NOT disprove time-integrated uniform integrability. Truncation/heat entropy
endpoints converge; the full integrated production convergence for this class
remains pending and is handed forward explicitly.

The source18201 finite-entropy lemma assumes its regular diffusion dissipation
identity, and its equality remark additionally requires entropy-energy/UI
approximation. Those conditions are not silently imported to a jump generator.

## 11. Consecutive actual Witt layers, Galois twists, and a chosen pro-completion

The source15376 omega_n charts are not standard Witt coordinates; their powered
transition is not substituted for deleting the last standard coordinate. The new
finite constructor derives Witt addition and multiplication from the ghost
polynomials sum_(i<=j)3^i x_i^(3^(j-i)), dividing exact integral coefficients
before reducing modulo3. It now computes THREE coordinates, the cyclotomic
xi=1+[eta]+[eta]², q=Phi3(eta^c)/Phi3(eta), and the CORRECT divided-target twist
phi(q)^r. It verifies genuine3->2->1 compatibility for both operations and the
twist, including nonzero carry. Finite polynomial arithmetic remains a model of
these exact source identities, not a proof about arbitrary solid compact families.

At the actual finite layers A_n=W_n(R), W_n=W_n(k), the inherited root proof gives
K_n, H0=a0 A_n plus a1 A_n, H1=B_n, and compact-section-surjective reductions
B_n->B_(n-1), with kernelQ_top. The geometric full Galois action is
G_g=diag(u_g h_g,phi(u_g h_g)) composed with g. Reduction commutes with g,phi and
multiplication, so it commutes with G_g in BOTH cosets. The cocycle and divided
target identity therefore form one compatible pro-system. There is no additional
coefficient swap and no assumption that the selected lift of the second coset
has order2. Period-basis H0 actions retain their nontrivial coefficients.

Choose explicitly the pro-derived-adic specialization functor
F_pro({K_n})=Rlim_n(W_n tensor^(L,solid)_(A_n) K_n).
This is a functor of the actual pro-system, not an unnamed analytic completion.
The finite specialized complexes have H0=W_n²,H1=B_n. Surjectivity on every
extremally disconnected compact test section makes both systems Mittag-Leffler;
the Roos difference1-shift map is surjective by recursively lifting coordinates.
Thus R1lim of each is0. The Milnor sequence gives
H0 F_pro=W(k)² and H1 F_pro=B_hat=lim B_n. The latter surjects onto B1=Q_top and
is nonzero. The finite comparison targets are zero, hence their completed target
is0 and the completed cone has H^-1=W(k)²,H0=B_hat. All maps retain the Galois action.

Identifying this with a separately specified analytic tensor of Rlim K_n requires
(Rlim K_n) tensor^L_A A_n=K_n and compatibility with the selected analytic/solid
ring completion. These are retained exact missing inputs. No interchange of
Rlim and completed tensor, no faithful-flat descent from injectivity, and no
original poly/CM compiler map is claimed. This is a concrete pro-comparison
calculation with a nonzero retained defect, not closure of the analytic parent.

## 12. Actual native lowering audit and the current corrected normalization input

The authoritative completed normalizer is386 review-analytic/normalization_dag_v2.py,
which ALREADY rounds and counts the final reciprocal. A local draft initially
copied the old primary v1; it is retained only as an uncredited necessary-input
replay. It supplies no new mathematical repair or completed-binding credit.

Native audit instantiates the unchanged427-rule/439-interface engine in the
maintained386 historical-policy view. The live AGENTS remains controlling; old
policy bytes are runtime verification data. The direct live engine's AGENTS pin
failure is preserved and no pin is weakened. Native signatures, not names, are
compared with every literal/add/multiply/divide/log/exp/final-reciprocal node of
the CURRENT v2 rounded DAG. GammaRatioInput->GammaRatioCertificate is a symbolic
Gamma cancellation rule; the EML pair/recorder rules return their declared
geometric constructions. None is a binary-grid RealInterval arithmetic primitive.
The frozen signature audit identifies the missing typed output and evaluator
ports and retains an actual rejected attempt to pass the numeric request to the
closest native rule. A written elementary EML identity cannot change that port
signature. No complete native lowering or newly installed global rule is claimed.

## 13. Literal object/Gamma/Work2 map and a new exact failed intertwining

Consume root's actual marked012 cube, all signed faces, phase(0,1,2)/12, epsilon1/4,
and the new physical map into the original affine object. This is an actual local
attachment map and compact period column, not the complete historical85/95 map.
Use three independent Gamma(1,1) variables Y_i on the added product source,
CONDITIONED ON THE SINGLE actual event of mass eta=12/49. Retain S=sum Y_i and
P_i=Y_i/S. The map(S,P1,P2)->(Y1,Y2,Y3) has signed Jacobian S² and joint density
S² exp(-S): Gamma(3) total times Dirichlet(1,1,1) simplex. This is the actual
Gamma-mass coordinate receiver of379, with its inverse-mass tensor and1/S
simplex clock distinguished from the relative-rate Fisher metric of382.
It is neither a categorical softmax Fisher tensor nor Dirichlet shape Fisher.

Set t_i=exp(-Y_i), theta_i=phase_i/12+t_i/3 and apply root's physical map.
The determinant Dtheta/D(S,P1,P2) is -S² exp(-S)/27. Therefore the source pushes
to flat density27 on the open marked cube. The actual metric probability has
density proportional to mu(theta)=sqrt(det H(theta)), which is nonconstant.
For U_i=eta exp(-Y_i), the conditional density is eta^-3 and the unconditioned
event submeasure density is eta^-2: the event mass is used ONCE, not cubed.

The full pulled metric in Y coordinates is
(2pi/3)² diag(exp(-Y_i)) H(theta) diag(exp(-Y_i)). The source CIR symbol in t
coordinates is diag(Y_i exp(-2Y_i)); its drift is(2Y_i-1)exp(-Y_i). At the
interior t=(1/2,1/2,1/2), direct phases give the SAME rational H as root's marked
point, with (H^-1)_13=1/4099. Hence

    Gamma_source(t1,t3)=0,
    Gamma_geometric(t1,t3)=9/(4pi²*4099)>0.

This is an exact separating-core obstruction to this proposed heat square on
the actual original object chart. It is stronger than comparing determinants.
Scalar Gamma/Dirichlet normalizers cannot repair the offdiagonal symbol or the
nonconstant metric density. Root's grid aliases the full tensor at vertices;
we retain its interior aliasing falsifier and do not infer a constant tensor.
The original Psi is the joint nonlocal subordination, not the displayed local
CIR. The old marked periods and full85/95global comparison remain pending.

## 14. Receiver-local application and conservation of obligations

The950 exact owned bindings have separately frozen literal receiver questions,
root-current residuals, original guards and all context addresses. Their new
prospective search results are attached to those exact pairs; association with
a parent or test does not execute them. Candidate statements are compared with
the literal receiver's state/core/coefficient/domain and marked-map requirements.
A missing typed map is recorded as no supplied producer IN THIS bounded slice,
not as a theorem of impossibility. New calculations above are applied only on
their declared receivers. Direct original-Psi and cyclic-pinching facets receive
the changed operator/corner data; physical, free-group, jet, period and prismatic
facets retain their explicit comparison obligation. The165 additive qualifications
are preserved by their exact current root references, especially97 source6 and
68 source39 applications. No broad parent is closed by this packet.

### Addendum to sections2,3,5: optimized signs, literal return mode, critical clock

For the NEW triangle with weights(1,2,1) rather than(1,2,-1), amplitude1/576,
q7/4, the exact same centered Fourier inclusion and faithful reference give
1+J/D in[1.9941428319237981,1.9941428319237983]. Both signs were evaluated with
384-term matrix-log bounds. This is a bounded two-sign optimization, not a
complete minimizer. The actual rank27/54 and graph-generator obstruction remain.

The CP Fourier return is additionally tested on the literal shift matrix
T=P_N exp(2pi i theta1)P_N, with indices0,...,N in each coordinate.
Writing a=N/(N+1), sigma_N(T)=a exp(2pi i theta1), so both the function roundtrip
and the source Toeplitz roundtrip have exact norm error1/(N+1).
Moreover sigma_N(T*T)-sigma_N(T)*sigma_N(T)=a-a²=N/(N+1)²>0.
Both paths of a deck shift by1/3 multiply this mode by exp(2pi i/3).
Thus the same actual pair has a nonzero multiplication defect; a complete
Clifford comparison bound cannot be promoted to algebra or heat intertwining.

For source40 use a SECOND genuinely joint scaling: u=3+delta,
h=delta^-1/2,0<delta<=1, for the ORIGINAL Psi contact trace. Put s=u/2.
Psi(lambda)>=1/2 log(3lambda/4)+EulerGamma by the positive Thorin integral;
EulerGamma>0 follows, for example, from its elementary integral bounds.
Consequently exp(-uPsi(lambda))<=(4/3)^s lambda^-s for lambda>0.
The zero mode contributes exactly1. With
C=sqrt(h)/(4pi^(3/2)),a=h/(4pi),b=sqrt(h/pi), the complete spectrum satisfies
K(t)-1<=C t^-3/2+a t^-1+b t^-1/2. The gap is at least g=pi²/h for h>=1.
For t>=1, K(t)-1<=exp[-g(t-1/2)](K(1/2)-1). Since3/2<s<=2,
t^(s-1)<=t on[1,infinity), and Gamma(s)>=exp(-1). Thus the trace is at most

  1+(16e/9)[C/(s-3/2)+a/(s-1)+b/(s-1/2)
      +(2^(3/2)C+2a+sqrt(2)b)e^(-g/2)(1/g+1/g²)].

All toral and central multiplicities are included. The callable evaluates this
uniform bound at delta1/64,h8,u193/64, giving trace<108.144004.
There is NO uniform finite bound as delta goes to0: at least
(2floor(sqrt(h)/(2pi sqrt(2)))+1)^2-1 toral modes satisfy lambda<=1.
Splitting the defining integral at1 gives Psi(1)<2, hence each such mode has
weight>=exp(-8). Their count diverges as h tends to infinity. Therefore every
fixed finite spectral set loses probability after trace normalization. This is
a spectral-index statement, not a geometric volume-state identification.
The cited global heat-coefficient/isospectral dichotomy assumes a fixed
isospectral family with its global hypotheses; this varying-spectrum family
does not meet that assumption. The three fixed-h coefficient formulas remain
inputs and are not new global spectral-rigidity evidence.

### Addendum to section14: measures and metric conventions

The density27 is relative to dtheta on the literal chart of side1/3. Relative
to UNNORMALIZED physical Riemannian volume it is
27/[(2pi)^3 sqrt(det H(theta))]. The physical tensor is g_theta=(2pi)^2H and
hence g_t=(2pi/3)^2H. The displayed cross-carré9/(4pi²4099) uses this physical
metric; using normalized H alone changes the factor. The failed equality is
for this explicit Gamma-to-cell proposal and does not establish absence of a
different global Gamma construction.

### Same-law numerical compositions and source provenance boundary

The small-shape Gamma comparison now executes the CURRENT386 review-v2 numerical
DAG on precisely(a,1),a=1/64 (changed1/96), matching the sampler's two shapes.
Beta(a,1)=1/a is an exact independent check, and its reciprocal enclosure containsa.
The combined receipt retains source bit cost, power multiplications, rounded-node
cost, law coupling error, unshifted Fisher error and relative density-constant
error as distinct quantities. It does not add unlike error metrics or infer a
sampling law from the density constant. The event is12/49 exactly once.

For the actual three-mass square, execute the SAME current numerical DAG at
(a,b)=(1,2), with256 terms and96-bit outward grid. The reciprocal enclosure
contains2=Gamma(3)/Gamma(1)^3, the Dirichlet(1,1,1) constant. This genuinely
composes the numerical evaluator with the chart's own law; it does not replace
sqrt(detH(theta)) by a scalar normalizer. The native port mismatch remains.


### Literal source3: original371 scalar receiver through the cubic overlap

Read the actual371 inverse-cubic jet coefficients b1,b2,b3 of h+h³=x,
x(t)=x0+a1t+a2t²+a3t³, x0=y+y³. On the actual first ruled chart choose
z=h(x),w=x. The genuine second chart has W=w+z³=2x-h(x). Consequently
its three coefficients are2ai-bi. Expanding the actual third coefficient
also gives a3+3y²b3+6y b1b2+b1³; the last two terms are the lower-jet correction.
The callable reads the retained original371 coefficient artifact, verifies both
expressions symbolically and evaluates the nonzero correction at y1/16 and
(a1,a2,a3)=(1,2,3). Thus it directly pulls that original scalar receiver through
the new overlap, not a substituted abstract jet. All curves stay in the actual
local strip for sufficiently small parameter. The dual transition isJ^-t and
the covariant metricJ^-t J^-1 satisfiesJ^t G J=I. The real/characteristic-zero
source and its factorial divisions remain explicit. The native object/law port
and global full EML DAG remain pending.
