# Theory357: native Gamma regularity, diffuse alternatives and positive heat

These are receiver-local written arguments awaiting independent review.
They preserve the actual Theory353 exponent Psi, Theory354 translation clock,
Theory348 affiliated multiplier and Theory356 normalized torus. Different
carriers remain distinct; automatic_promotions=0.

## Actual-law truncation and chart identifiability

Write c=sqrt(3)/8 and rho(lambda)=c*lambda^(-1/2)exp(-sqrt(3lambda)/2).
For0<epsilon<R restrict the actual Thorin measure to[epsilon,R]. Its scale
first moment is finite, so it satisfies the source finite-moment guard.
Its probability law has exponent
Psi_(epsilon,R)(a)=integral_[epsilon,R]rho(lambda)log(1+a/lambda)dlambda.
On a fixed0<a0<=a<=a1 the omitted exponent is bounded above by

 c*sqrt(epsilon)*(2log(1+a1/epsilon)+4)+a1/(2R).

Indeed log(1+a/lambda)<=log(1+a1/epsilon)+log(epsilon/lambda) below
epsilon, whose two elementary integrals are2sqrt(epsilon) and
4sqrt(epsilon); above R use log(1+a/lambda)<=a1/R and total mass1/2.
For the tilted derivative, the omitted mass is bounded by
2c*sqrt(epsilon)/a0+1/(2R). Both bounds vanish as epsilon decreases to0
and R increases toinfinity. Laplace transforms therefore converge to the
actual law at every positive a, continuously at zero; the probability laws
converge weakly. The characterizing exponential features converge uniformly
on their declared positive interval. This supplies effective controlled
truncation bounds without transferring the divergent unweighted mean.

Splitting a finite atom into repeated atoms with the same scale leaves its
intrinsic Thorin measure and law unchanged; a list chart is not unique.
The actual rho is continuous, so no finite atomic Thorin measure represents
it exactly. If their exponents agreed on a positive interval, their
Stieltjes derivatives would agree everywhere by analyticity, and Stieltjes
uniqueness would identify the two measures, contradicting nonatomicity.
Finite observations may still alias distinct laws. Thus atomic quadrature
may approximate the tilted receiver, while exact chart and law equality
remain separate guards.

## Actual finite clock: a complete Hilbert regularity comparison

On M81 with tau=Tr/81, let L=-G0 be the retained nonnegative selfadjoint
translation generator. Its Hilbert space is L2(M81,tau). Simultaneous
translation characters diagonalize the adjoint action: a character with j
nonzero coordinates has eigenvalue Psi(3j), j=0,...,4, and multiplicity
81*binomial(4,j)*2^j. These multiplicities sum to6561; the zero eigenspace
has dimension81 and is exactly the retained fixed algebra N. Positivity and
selfadjointness follow independently from the positive symmetric jump rates.

For every integer M>=1, real0<s<M and X in this Hilbert space, put

 B^2=integral_0^infinity t^(-2s)|| (I-exp(-tL))^M X ||_2^2 dt/t,
 A^2=integral_0^infinity t^(2(M-s))|| L^M exp(-tL)X ||_2^2 dt/t.

The spectral decomposition, nonnegative finite sums and r=t*lambda give

 B^2=C(M,s)||L^s X||_2^2,
 C(M,s)=integral_0^infinity (1-exp(-r))^(2M)r^(-2s-1)dr,
 A^2=Gamma(2(M-s))/2^(2(M-s))*||L^s X||_2^2.

The first constant is finite and strictly positive: near zero the integrand
is bounded by r^(2M-2s-1), and at infinity by r^(-2s-1). For the second,
the positive Gamma integral applies because M-s>0. Zero modes contribute
zero to all three expressions. Thus the comparison holds on X-E(X), while
the full norm requires an additional ||E(X)||_2 term. For M=1,s=1/2,
C=2log2: integrate (1-exp(-r))^2/r^2 by parts and use
integral(exp(-r)-exp(-2r))/r=log2. The derivative constant is1/2.
Consequently B^2=4log2*A^2 in this explicit nontrivial case.

The corrected polynomial factorization is
(1-x^(2Q))^M=(1-x)^M(1+x+...+x^(2Q-1))^M. The literal constructor checks
its nonnegative coefficients. The spectral integral argument, rather than
that polynomial check, establishes the Hilbert norm comparison. It does not
prove the source's all-order non-Hilbert Campanato/Besov assertions.

## A sharper faithful entropy witness, still without an optimum

Use the actual retained diagonal character A with values1 and-1/2 and
multiplicities27 and54. The faithful density rho=I+(249/500)A has eigenvalues
749/500 and751/1000, tau(rho)=1 and E(rho)=I. Its production/entropy ratio
is Psi(3)R(249/500), where

 R(e)=e(log(1+e)-log(1-e/2)) /
      ((1+e)log(1+e)+2(1-e/2)log(1-e/2)).

The exact rational atanh-series enclosures in exact-entropy.json prove this
upper bound strictly improves the old e=1/2 witness. Both remain above the
retained lower bound81q4. A numerical stationary point near0.497976 is only
a candidate within this one family; it proves neither its global minimum
nor the complete MLSI optimum. Native Gram/expectation allocation now covers
ancillas1..4 under literal resource bounds. The inherited written all-finite-n
inequality and native bounded allocation have separate authority.

## An actual diffuse Gamma Markov alternative on the normalized torus

On the actual side6 torus retain M=M2(Linf(T3,dx/216)), tau=Tr2/2 integrated
against dx/216. Let H=-Delta be the nonnegative scalar flat Laplacian acting
componentwise on L2(M,tau), with Fourier eigenvalues(pi/3)^2|m|^2. The closed
Gamma-subordinated operator L=Psi(H) is defined by spectral calculus; its
maximal domain is sum_m Psi(lambda_m)^2||X_m||_HS^2<infinity. Finite Fourier
sums are a graph core. The law mu_u from Theory353 defines

 T_u X=integral_0^infinity exp(-tH)X mu_u(dt).

Bochner integration of contractions gives a strongly continuous semigroup.
Each heat map is completely positive, unital, normal and trace preserving;
positive probability integration retains these properties at every finite
matrix amplification. The fixed algebra is the constant M2, since Psi is
strictly positive on every positive Fourier eigenvalue. The normalized trace,
closed domain and actual Gamma law thus coexist on this new diffuse receiver.

There is also a genuine positive refresh component. Write p_t(x,y) for the
torus heat kernel relative to normalized measure, and
 m(t)=min_(x,y)p_t(x,y)>0 for t>0. Put
 kappa=integral_0^infinity m(t)k(t)dt.
It is strictly positive. It is finite: as t decreases to0, a pair at a fixed
positive torus distance bounds m(t) by C*t^(-3/2)exp(-c/t); combine with
k(t)=O(1/t). As t increases, m(t)<=1 and k(t)=O(t^(-3/2)).
Subtracting m(t) from p_t leaves a positive symmetric kernel of mass1-m(t).
The corresponding subordinated Dirichlet form is nonnegative and its Markov
semigroup is conservative; conservativity follows also by approximating the
Levy integral away from zero and convergence of the spectral forms.
The generator splits as kappa(E-I)+G_res, with E the constant expectation;
the two parts commute and the residual semigroup fixes E and preserves tau.

For bounded strictly positive matrix densities, convexity gives
D((1-a)E(rho)+a rho || E(rho))<=a D(rho||E(rho)), a=exp(-kappa*u).
Data processing for the residual map gives relative entropy decay at least
exp(-kappa*u), at every finite amplification; approximation preserves the
inequality wherever the relative entropy is defined. This is a written
diffuse relative-entropy result on the named torus, not an optimal constant.

This does not identify the torus with the old half-line affiliated multiplier
A_a. In particular X -> exp(-u Psi(A_a))X is a multiplication contraction,
not a unital Markov map: it sends I to a nonconstant matrix. A Gamma
functional calculus alone cannot justify that entropy cast. The source376
localized divergence-free transport is a separate skew generator on this
torus. Adding viscosity has a dissipative component, but the source's force
and noncommuting transport require their own evolution/entropy analysis.

## The original affiliated matrix receiver: commutator dephasing

Return to the exact A_a of Theory348 on M2(Linf((0,infinity),exp(-x)dx)),
with its original tau=one-half integrated matrix trace. For each finite a>=0,
define delta_a(B)=[A_a,B] as a selfadjoint multiplication superoperator on
L2(M,tau), on its maximal square-integrable commutator domain. Its square
H_a=delta_a^2 is nonnegative selfadjoint. A pointwise orthogonal spectral
decomposition gives two diagonal zero modes and two off-diagonal modes with
eigenvalue d_a(x)^2=x^4+a^2. Maximal domains and a graph core follow by
truncating x and the matrix coefficients in this measurable finite-fibre
decomposition; scalar bounded functions alone are not automatically a core.

The dephasing expectation is E_a(B)=P_+BP_++P_-BP_-, where P_pm are the
measurable spectral projections of the actual A_a. It is normal, completely
positive, tau-preserving and a conditional expectation onto the actual
commutant. For x>0, the gap is nonzero even at a=0. Equivalently,

 E_a(B)=B-[A_a,[A_a,B]]/(x^4+a^2).

This formula is an exact fibre identity, not an equality of bounded
commutators in M. The heat channel is
 C_t(B)=E_a(B)+exp(-t*(x^4+a^2))*(B-E_a(B)).
It is a convex mixture of identity and the conditional expectation in every
fibre; hence it is normal CP, unital and tau-preserving. Its L2 generator is
-H_a. Integration against the actual mu_u gives the Gamma channel

 T_u^a(B)=E_a(B)+exp(-u*Psi(x^4+a^2))*(B-E_a(B)),

with closed L2 generator -Psi(H_a) and maximal domain
integral Psi(x^4+a^2)^2||(I-E_a)B(x)||_HS^2 exp(-x)dx<infinity.
The zero sector has no added condition. This supplies an actual Gamma
functional calculus and normalized commutator/dissipation receiver sharing
the old affiliated A_a, rather than casting M81 into that algebra.

For a>0 put kappa_a=Psi(a^2)>0. The residual fibre rate
Psi(x^4+a^2)-kappa_a is nonnegative. Thus the channel is a commuting
composition of a uniform refresh exp(-u*kappa_a)id+(1-exp(-u*kappa_a))E_a
and a CP tau-preserving residual dephasing fixing E_a. Joint convexity and
data processing give, at every finite amplification and whenever defined,

 D_tau(T_u^a(rho)||E_a(rho))<=exp(-u*kappa_a)D_tau(rho||E_a(rho)).

It is a relative inequality: the diffuse centre and diagonal commutant are
fixed. It gives no primitive scalar convergence or optimal complete constant.
At a=0 no positive uniform rate follows. More strongly a uniform relative
constant is impossible: choose trace-one scalar densities concentrated on
0<x<epsilon and tensor a fixed nonzero off-diagonal perturbation of I2.
In this region E_0 is ordinary diagonal expectation and all dephasing rates
are bounded by Psi(epsilon^4), which decreases to0. The exact faithful
two-eigenvalue entropy/production ratio of the fixed perturbation, multiplied
by this vanishing rate, disproves any positive uniform inequality. Nonfaithful
localization may be approximated by a small faithful scalar background.
This endpoint hostile is separate from the infinite derivative of the old
logarithmic determinant. No equality between commutator heat trace and
tau(exp(-t*A_a)) is asserted; they are different functions of the same A_a.

## Ricci collapse: a normalized spectral determinant with explicit choices

Use the full actual product modes of Theory349 in each degree, retaining the
vertical harmonic sectors. Remove only the genuine joint zero modes. On the
remaining countable mode set I fix weights
p_nu=Z^-1 exp(-lambda_nu(1)), including exact geometric multiplicities.
Gaussian convergence makes0<Z<infinity. This choice gives a faithful normal
probability trace on ell-infinity(I), tau(f)=sum p_nu*f_nu. For rho=1/tau
the affiliated multiplier is lambda_nu(rho)=a_nu*rho+b_nu with
a=ell(ell+1), b=4pi^2(m^2+n^2), rho>=1.
Its domain is the weighted square-sum with lambda^2; finite modes are a core.
The normalized logarithmic determinant and responses are

 F(rho)=sum p_nu log(a_nu*rho+b_nu),
 F'=sum p_nu a_nu/(a_nu*rho+b_nu),
 F''=-sum p_nu a_nu^2/(a_nu*rho+b_nu)^2<=0.

The log sum converges by the exponential weights. On compact rho intervals,
the derivative terms are bounded by1/rho and1/rho^2, so dominated
differentiation is justified. This is an actual normalized spectral receiver
and an infinite determinant concavity statement with a frozen probability
trace. It is distinct from the geometric heat trace and its zeta determinant.
Changing the weights with rho introduces additional derivative terms and
loses this proof. Pure torus modes retain zero response; positive sphere
modes make F(rho) grow like their total positive weight times log rho.
Hence the full determinant does not converge to a finite base determinant
at collapse. Integral-period exactness at a strict smaller scale remains
cyclewise and does not remove vertical harmonic modes or renormalize this
determinant. No original RDIC chain/domain adapter is silently inferred.

## Positive-a heat Mellin inversion and the remaining Fox-H producer

For the actual Theory348 multiplier and a>0, its bands are
 lambda_pm(x)=(3x^2+a +/- sqrt(x^4+a^2))/2.
The normalized heat trace is exactly

 H_a(t)=integral_0^infinity exp(-x-t*(3x^2+a)/2)
                         cosh(t*sqrt(x^4+a^2)/2)dx.

Near zero lambda_minus~3x^2/2 and lambda_plus~a; at infinity both are
positive quadratic bands. Tonelli, followed by the positive Gamma integral,
gives the holomorphic Mellin transform on0<Re(s)<1/2:

 M_a(s)=Gamma(s)/2*integral exp(-x)
                (lambda_minus^(-s)+lambda_plus^(-s))dx.

All powers use the real positive logarithm. On a vertical line Re(s)=c in
that strip, the spectral integral is bounded in absolute value by its real
c integral and Gamma has exponential vertical decay. Its inverse integral
therefore converges absolutely. Interchanging the positive-band integral
with Gamma's Mellin inversion is legitimate by this majorant and returns
H_a(t)=(1/(2pi*i))integral_(c-iinfinity)^(c+iinfinity) M_a(s)t^(-s)ds.
This is an actual positive-parameter heat Mellin-Barnes producer with the
correct trace, branch and strip. The inner integral has not been reduced to
a finite quotient of Gamma factors; calling it a univariate Fox-H formula
would skip the still missing producer. Its positive-a derivative and a=0
endpoint also retain the inherited incompatible-strip warning.

The source mechanisms guided these constructions but do not prove them.
Independent review, exact source pins, finite companions, native literal
allocation and written infinite analysis remain separate evidence classes.
