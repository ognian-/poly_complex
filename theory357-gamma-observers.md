# Exponential test domains restore the actual infinite-mean Gamma observer

Keep the actual Theory353 law mu_u on [0,infinity), u>=0, with
L_u(a)=exp(-u Psi(a)), Psi(0)=0 and the retained positive Levy density k(t).
For u>0 its mean is infinite. The finite-first-moment Stein theorem in
2609.24681, main.tex1007-1111, therefore cannot be applied to this law.
The following is an independent receiver-local construction using its actual
Laplace transform and Levy measure, rather than an unchecked source cast.

## Actual scale measure and admissible domain

The rate-coordinate Thorin density is
rho(lambda)=sqrt(3)/(8 sqrt(lambda))*exp(-sqrt(3lambda)/2).
Push it forward through s=1/lambda, multiplying by u. The actual scale measure
is nu_u(ds)=u sqrt(3)/8*s^(-3/2)*exp(-sqrt(3)/(2sqrt(s))) ds.
Its mass is u/2 and its first scale moment diverges for u>0. Nevertheless
the log integral defining Psi is finite. Scale, probability and spectral
measures are different objects; no atomic parameter chart is supplied.

The retained identity t*k(t)=integral exp(-lambda*t)rho(lambda)d lambda
implies, for a>0,

J_u(a)=u integral_0^infinity t exp(-a*t)k(t)dt = u Psi'(a) < infinity.

Positivity justifies Tonelli; the derivative is finite away from zero since
t exp(-a*t) is bounded at infinity and t*k(t) is locally integrable at zero.
This is a tilted moment, not a first moment at a=0.

For a Borel f on [0,infinity) with |f(x)|<=C exp(-a*x), define

T_u f(x)=x f(x)-u integral_0^infinity t f(x+t)k(t)dt.

Both terms have finite expectation under every probability law on this
half-line: x exp(-a*x)<=1/(e*a), and the jump term is bounded by C J_u(a).
Compactly supported bounded functions also belong to this domain after
changing C. Functions with no decay are not silently admitted.

Differentiating L_u at a>0 gives
E_mu[X exp(-aX)]=u Psi'(a)L_u(a).
The jump term has the same expectation by Tonelli. Therefore E_mu[T_u f]=0
for every positive exponential and finite linear combination thereof.

To extend to the full weighted Borel domain, let eta(dx)=x mu_u(dx) and
zeta(dx)=u integral t*k(t)mu_u(dx-t)dt, both locally finite positive measures.
Their Laplace transforms agree for every a>0. After an exponential tilt they
are finite measures; Laplace uniqueness gives eta=zeta. Integrating every
absolutely admissible f against this measure identity proves the claimed
Stein identity without assuming a finite unweighted mean. The scalar/source
coordinate substitution also identifies the exponential-shift jump semantics.
It does not repair the source's separately falsified polynomial operator.

## An actual bounded-feature two-leg kernel

Fix 0<a0<a1<infinity and a positive continuous bounded weight w. Put

g_a(x)=exp(-a*x)*(x-u Psi'(a)),
K_u(x,y)=integral_[a0,a1] g_a(x)g_a(y)w(a) da.

Each feature is uniformly bounded on the half-line, since Psi' is decreasing
and finite at a0. Thus K is continuous, bounded and positive definite, by its
explicit real L2 feature map. It is the two-leg Stein transform of
K_base(x,y)=integral exp(-a*(x+y))w(a)da, with independently applied jump legs.
The exponential tilt makes both legs integrable despite the infinite mean.

For ANY half-line probability Q the discrepancy is

D_u(Q)=integral (E_Q[g_a(X)])^2 w(a)da >=0.

If D_u(Q)=0, continuity makes every feature expectation zero on (a0,a1).
The Laplace transform of Q and its derivatives are analytic for a>0;
the same holds for Psi by its positive integral representation. Hence the
identity L_Q'(a)+u Psi'(a)L_Q(a)=0 extends to all a>0. Integrating gives
L_Q(a)=C exp(-u Psi(a)); the limit a down to0 sets C=1. Laplace uniqueness
then proves Q=mu_u. Conversely mu_u has zero discrepancy by the above identity.
This is an exact characterizing kernel on a specified domain, not a claim
that small discrepancy alone controls distance between probability laws.

## Escape and the necessary compactness guard

For Q_n=delta_n, each g_a(n) tends uniformly to zero on [a0,a1], so
D_u(Q_n) tends to zero, while these laws are not tight. Thus the bounded
feature observer has a concrete mass-escape failure. It cannot inherit the
source's moment-compactness assertion on all half-line laws.

If a sequence is tight and its discrepancies tend to zero, every weakly
convergent subsequence has zero discrepancy by bounded continuous features
and dominated convergence in a. Characterization forces its limit to mu_u;
therefore the whole tight sequence converges weakly to mu_u. This supplies
the missing guard and preserves the failed unguarded alternative.

## Cross-lineage meaning and remaining facets

The actual infinite-mean Gamma law now has a density-free jump observer and
a bounded characterizing two-leg kernel. Its positive-exponential features
are scalar EML-compatible functions on their declared real domain. They do
not turn Gamma evaluation into an EML primitive, identify a Fox-H heat kernel,
construct a diffuse RDIC generator, or identify intrinsic scale measures with
finite atomic charts. Those receiver maps stay separate commitments.
Source-inspired construction, retained Laplace identity, tilted measure
uniqueness and the escape hostile are distinct proof routes and guards.
Authority is receiver-local written mathematics pending independent review;
finite evaluation receipts below supplement rather than prove the analytic
measure and uniqueness arguments. No automatic promotion occurs.
