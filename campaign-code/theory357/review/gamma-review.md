# Independent skeptical review of Theory357 Gamma constructions

Reviewer: geometry/source subagent, after its20-ID packet freeze. Advisory;
automatic_promotions=0. Root retains promotion authority. Exact byte pins
are in gamma-review.json. Reviewed the two new written proofs and the two
new native modules; selectively checked the actual Theory348/349/353 input
formulas. The constructions below were independently reconstructed, not
accepted on source proximity or test agreement. General analytic inputs
are identified explicitly.

## Original affiliated receiver: spectrum, domain and CP channel

For the literal `A=[[x^2+a/2,a/2],[a/2,2x^2+a/2]]`, set
`C=A-(Tr(A)/2)I` and `h=x^4+a^2`. Direct multiplication gives
`C^2=(h/4)I`. With x>0, h>0 even when a=0. Its two eigenprojections
exist measurably and the eigenvalue difference is sqrt(h).
On matrix Hilbert-Schmidt fibres, `delta=L_A-R_A` is selfadjoint:
cyclicity gives `<X,[A,Y]>=<[A,X],Y>`. Its eigenvalues are
0,0,+sqrt(h),-sqrt(h), so H=delta^2 has eigenvalues0,0,h,h.
This is a superoperator on L2(M,tau), distinct from A acting on
L2(mu;C2). The domains are respectively

`D_delta: integral h*||B_off||^2 dmu < infinity`,
`D_H: integral h^2*||B_off||^2 dmu < infinity`,
`D_PsiH: integral Psi(h)^2*||B_off||^2 dmu < infinity`.

The commuting sector has no added weighted condition. Measurable fibre
diagonalization and truncation in x and coefficients prove selfadjointness
and graph-core density. In particular one must not impose A's domain
column-by-column on the whole commutant merely because it is unbounded.
The root's stated maximal Gamma domain is the correct one.

The exact expectation is
`E(B)=B-[A,[A,B]]/h=(B+4*C*B*C/h)/2`.
Writing `S=2C/sqrt(h)` gives S*=S,S^2=I, so this is
`(Id+AdS)/2`, hence CP, unital, trace-preserving, idempotent and normal
on the actual diffuse algebra. Fibre identities are not bounded
commutator identities in M. The heat map `E+exp(-th)(Id-E)` is a
convex combination of Id and E. Gamma probability integration gives
`E+exp(-uPsi(h))(Id-E)`, including its proper maximal spectral domain.
The factor1/2 in tau is retained; no extra81-normalization is admissible.
The independently written exact companion checks C^2 and E on five
literal fibres and every matrix unit, including the endpoint; it does
not establish infinite-domain or analytic semigroup claims by itself.

Verdict: correct receiver-local construction and domain. It supplies a
normalized CP commutator channel sharing the original A, without
identifying its heat with multiplication by exp(-tA).

## Relative entropy and the a=0 hostile

For a>0, h>=a^2 and Psi is increasing, so kappa=Psi(a^2)>0 and
r(x)=Psi(h)-kappa>=0. The residual dephasing `R_u` is CP, unital,
trace-preserving and fixes E. It commutes with the uniform mixture
`C_u=b Id+(1-b)E`, b=exp(-u kappa). Moreover E(T rho)=E rho.
Joint convexity relative to sigma=E rho gives
`D(C_u rho||sigma)<=bD(rho||sigma)`; data processing for R_u gives
the displayed relative decay. At finite amplification the reference is
`(E tensor Id_n)(rho)`, not scalar trace times identity. The argument
is complete for bounded strictly positive densities; its extension to
finite defined relative entropy uses normal CP data processing and
lower-semicontinuity/faithful approximation, standard analytic facts
rather than an exact computational test. These assumptions are ordinary
and fit this finite tracial receiver. It is not a primitive entropy law
because the diffuse centre and commutant are fixed.

For a=0, take scalar r_epsilon normalized on(0,epsilon) and the fibre
density `sigma_b=I+b*[[0,1],[1,0]]`, fixed0<b<1. Its reference is I
and normalized fibre entropy is
`d(b)=((1+b)log(1+b)+(1-b)log(1-b))/2>0`.
The dephasing changes b to exp(-uPsi(x^4))*b. At time0 production is
`Psi(x^4)*b/2*log((1+b)/(1-b))`. Thus the production/entropy ratio
after scalar integration is at most
`Psi(epsilon^4)*b*log((1+b)/(1-b))/(2d(b))`, tending to0.
The same localization defeats a uniform exponential entropy rate at
any fixed positive time. A small scalar background gives faithful
approximations; outside the localized perturbation it contributes
zero relative entropy. No positive uniform relative constant exists.

Verdict: the a>0 relative result and a=0 hostile are correct, with the
fixed-algebra, finite-amplification and analytic entropy guards retained.
No optimum or primitive convergence follows.

## Infinite-mean law: tilted measure equality and kernel

Independent substitution s=1/lambda gives
`nu_u(ds)=u*(sqrt3/8)*s^-3/2*exp(-sqrt3/(2sqrt(s)))ds`;
its mass is u/2 and its first scale moment diverges for u>0. It is
neither the law mu_u nor a probability measure. For positive a,
`J_u(a)=u integral t exp(-at)k(t)dt=uPsi'(a)` is finite: near0,
t k(t) is bounded, and at infinity the exponential dominates.
For |f(x)|<=C exp(-ax), `|x f(x)|<=C/(ea)` and the jump term is
bounded by C J_u(a). These are valid under any half-line probability.

Let eta(dx)=x mu_u(dx) and zeta be the convolution of mu_u with
u*t*k(t)dt. Both are locally finite. Their Laplace transforms at every
a>0 equal uPsi'(a)L_u(a), by differentiation and Tonelli. Fix any
c>0 and tilt both by exp(-cx); the tilted measures are finite and
their Laplace transforms agree at every nonnegative additional rate.
Uniqueness for finite measures proves equality, which untwists to
eta=zeta. Hence the full dominated Borel domain, not merely a formal
span of exponentials, has the Stein expectation identity. This does
not invoke the falsified polynomial operator or finite first moment.

For features `g_a(x)=exp(-ax)(x-uPsi'(a))` on0<a0<=a<=a1,
uniform bounds are `1/(ea0)+uPsi'(a0)`. The integral feature kernel
is bounded, continuous and positive semidefinite. If its discrepancy
vanishes with a positive continuous weight, feature expectations vanish
throughout the interval. L_Q and Psi are real analytic on a>0, giving
`L_Q'+uPsi'L_Q=0` everywhere by analytic continuation. Its positive
solution is C exp(-uPsi), and continuity at0 of a probability Laplace
transform sets C=1. Laplace uniqueness then characterizes mu_u,
including u=0. This is a separating exact-zero criterion, not a
uniform metric coercivity estimate.

For delta_n, the bound `(n+uPsi'(a0))*exp(-a0 n)` makes discrepancy
tend to0 while mass escapes. Tightness plus vanishing discrepancy
is sufficient: subsequential weak limits exist on the Polish half-line,
bounded continuous features pass to the limit, and the separating
criterion determines every subsequential limit. Root states the required
guard correctly. The general inputs are finite-measure Laplace
uniqueness, real analytic identity principle, and weak compactness.

Verdict: correct independent infinite-mean observer construction; no
finite-moment cast and no unguarded convergence claim.

## Torus refresh: positive kappa and conservative residual

The actual heat kernel is relative to dx/216 on the side6 torus, so it
has mass1 and the correct Fourier eigenvalues(pi/3)^2|m|^2. For
t>0 its continuous heat kernel is strictly positive on the compact
product; thus m(t)=min p_t>0 and m(t)<=1. At a fixed pair of positive
torus distance, the periodic Gaussian kernel gives
`m(t)<=C t^-3/2 exp(-c/t)` for sufficiently small t. Together with
the actual Levy bounds k(t)<=1/(2t) near0 and O(t^-3/2) at infinity,
this proves `0<kappa=integral m(t)k(t)dt<infinity`.

The nonnegative symmetric kernel q_t=p_t-m(t) has mass1-m(t).
For truncated Levy intervals its jump generator is conservative and
CP at every finite matrix amplification. Its Fourier rate for m!=0
is `integral(1-m(t)-exp(-t lambda_m))k(t)dt=Psi(lambda_m)-kappa`.
This is nonnegative since q_t's operator norm is at most1-m(t);
in particular exp(-t lambda_m)<=1-m(t). Constants have rate0.
The residual closed operator is `Psi(H)-kappa(I-E)`, a bounded
perturbation of Psi(H). Nonnegative symmetric truncated forms converge
to this form, and the explicit constant mode rules out killing.
The resulting residual Markov semigroup fixes E and commutes with
the uniform refresh. The same convexity/data-processing proof gives
the stated complete relative entropy rate kappa. No factor216 or
matrix factor2 is missing: they are in kernel/trace normalization.

Verdict: correct positive refresh and conservative residual on this
named diffuse torus. Standard Gaussian heat-kernel estimates, spectral
calculus/form convergence and normal CP entropy data processing remain
analytic inputs. There is no explicit numerical or optimal kappa and
no transport identification with the old half-line multiplier.

## Ricci normalized determinant and positive-a Mellin inversion

The Ricci modes carry exact geometric multiplicities, but root's new
weights p_nu proportional to exp(-lambda_nu(1)) define an explicitly
chosen probability trace on the atomic mode algebra. This is not the
operator trace on all geometric L2 modes: the distinction is preserved.
After removing only joint zero modes, every retained lambda is positive;
the original vertical harmonic forms remain. Gaussian eigenvalue growth
and polynomial multiplicity bound the weighted log sum. Since
`a/(a rho+b)<=1/rho` and its squared derivative<=1/rho^2,
fixed weights justify differentiation on compact positive rho intervals.
Thus F''<=0 is correct. For a>0, subtracting log rho leaves
`log(a+b/rho)`, dominated by weighted log(a+b); for a=0 the response
is0. Consequently `F(rho)=p(a>0)log rho+O(1)` and diverges at
collapse. Evolving weights would introduce additional derivatives and
would invalidate this particular concavity argument. The frozen weight
choice is essential; there is no equality with a zeta determinant.

For original A and fixed a>0, the lower band is asymptotic to3x^2/2
at0, upper band to a, and both grow quadratically at infinity. Hence
the heat Mellin integral has exactly0<Re s<1/2. Normalized trace gives
the root factor Gamma(s)/2, with both bands and e^-x measure. The
positive logarithm fixes complex powers; on s=c+iy, band inverse
powers have absolute value lambda^-c. Gamma's vertical estimate gives
an integrable bound independent of x after integrating
e^-x(lambda_-^-c+lambda_+^-c). This proves absolute Mellin inversion
and permits Fubini with scalar Gamma inversion. Both strip endpoints
are real divergences, not merely cautious exclusions. The result is
a Mellin-Barnes producer; an unevaluated spectral inner integral is
not a finite Gamma quotient and does not instantiate a Fox-H formula.

Verdict: both arguments are correct with their fixed traces, modes,
positive parameter and strip. No kernel/trace/domain confusion found.

## Additional constant and native-bound checks

Independently changing variables r=t lambda gives the two Hilbert
regularity constants C(M,s) and Gamma(2(M-s))/2^(2(M-s)), with
0<s<M. M=1,s=1/2 yields C=2log2 and derivative constant1/2,
so B^2=4log2 A^2. Stationary modes must be restored separately for
a full norm, as root does. This does not prove non-Hilbert Campanato.
The native ancillary code allocates actual M81 tensor Mn only for
n1..4, keeps ancillary addresses under expectation, normalizes by
Tr/(81n) and computes a positive Gram density. Its returned all-finite
complete-decay formula is explicitly inherited written authority,
not certified by that finite allocation. The commutator module's
numeric inputs are bounded exact rational fibres; the printed analytic
channel and maximal-domain formula are written-construction semantics,
not numerical evaluation of Psi or an executable infinite-operator solver.

No material mathematical rejection found in the six requested priority
claims. Remaining debt is scope-limited: standard analytic foundations
above, no numerical refresh optimum, no general Fox-H reduction, no
primitive entropy law, no RDIC transport adapter, and no unguarded
discrepancy metric convergence. The review itself carries no promotion.
