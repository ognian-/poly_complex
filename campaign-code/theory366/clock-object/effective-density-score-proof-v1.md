# A terminating compact density, derivative and selected-score evaluator

Advisory proof with separate operational and native authorities. It uses the
unchanged Gamma–GEM producer and the actual relative-tail identity, not a
finite Gamma replacement or a finite observer identifiability claim. The
source-before-constructor proposal and physical numerical/Gamma spans are
frozen in this directory. Root alone adjudicates.

## Uniform conditional Gamma derivative bounds

Retain alpha=u/2>0, M=sum P_j Y_j, M_n=sum_(j<=n)P_jY_j,
Y_j=3/(4X_j^2), V_j~Beta(1,alpha), X_j~Exp(1), and independent
G~Gamma(alpha,1). The exact density and finite density are

    f(z)=E g_M(z), f_n(z)=E g_(M_n)(z),
    g_m(z)=z^(alpha-1)m^(-alpha)exp(-z/m)/Gamma(alpha).

Set t=z/m and H(t)=t^alpha exp(-t). For integer j>=0 write

    B_j=(alpha+j)^(alpha+j)exp(-alpha-j).

These are the exact suprema of t^(alpha+j)exp(-t), t>0. On a compact
positive z interval [d,R], d>0,

    |g_m(z)| <= K_0/d, K_0=B_0/Gamma(alpha),
    |partial_z g_m(z)| <= K_1/d^2,
    K_1=(|alpha-1| B_0+B_1)/Gamma(alpha).

Log-scale differentiation gives

    partial_(log m) g_m(z)=(t-alpha)g_m(z),
    partial_(log m) partial_z g_m(z)
       =-z^(-2) H(t)[t^2-2alpha t+alpha(alpha-1)]/Gamma(alpha).

Thus their absolute suprema are bounded by D_0/d and D_1/d^2, with

    D_0=(alpha B_0+B_1)/Gamma(alpha),
    D_1=(B_2+2alpha B_1+|alpha(alpha-1)|B_0)/Gamma(alpha).

These positive explicit constants are not claimed optimal. The global
scale bounds justify differentiation under every probability mixture and
apply to all alpha>0; no unjustified bounded inverse moment of M_n is
needed for this compact evaluation step.

For 0<p<1/2, integrating in log scale and log(1+r)<=r^p/p gives

    |g_M(z)-g_(M_n)(z)| <= (D_0/(p d))[(M-M_n)/M_n]^p,
    |g'_M(z)-g'_(M_n)(z)| <= (D_1/(p d^2))[(M-M_n)/M_n]^p.

Theory365's actual first-stick argument, with M_n>=V_1Y_1 and
M-M_n=R_n M', supplies

    E[((M-M_n)/M_n)^p] <= Q_n,
    Q_n=alpha Gamma(p)Gamma(1-p)Gamma(1-2p)Gamma(1+2p)
                     [alpha/(alpha+p)]^(n-1).

Consequently the deterministic compact uniform error certificates are

    sup_[d,R] |f-f_n| <= D_0 Q_n/(p d),
    sup_[d,R] |f'-f_n'| <= D_1 Q_n/(p d^2).

This strengthens integrated L1/TV convergence to effective compact C1
evaluation for this actual conditional smoothing mechanism. TV convergence
alone would not imply either pointwise statement. All constants are
computable for positive computable alpha and a fixed rational p in (0,1/2).

## Finite deterministic cubature and termination

Represent the finite stick and mark variables by independent uniform
coordinates U_j,W_j in (0,1):

    V_j=1-U_j^(1/alpha), X_j=-log W_j.

This is the literal Beta(1,alpha) and Exp(1) inverse transformation. It is
not a deterministic random sampler; here it is a change of integration
variables. Integrating g_(M_n)(z) or its z derivative over the 2n-dimensional
unit cube gives f_n or f_n' exactly. Restrict to
[delta,1-delta]^(2n), with 0<delta<1/2. The omitted probability is at
most 4n delta by the union bound, so the omitted integral errors are at
most 4n delta K_0/d and 4n delta K_1/d^2 respectively.

On this compact box every X_j is positive, every V_j lies strictly in
(0,1), M_n is bounded above and bounded away from zero, and the integrands
and derivatives are uniformly continuous computable functions. An
exhaustive interval-box quadrature using outward log, exp, power and Gamma
evaluation therefore converges. Its lower and upper sums are computed on
EVERY retained box, with the excluded part added separately, exactly as in
the frozen numerical coverage mechanism. No assumed Monte Carlo confidence
or omitted endpoint is used.

For a positive requested tolerance, first increase n until the applicable
Q_n term is smaller than one third of it, next decrease delta until the
explicit boundary term is smaller than one third, and finally refine the
finite cubature and elementary enclosures until its error is smaller than
one third. Each stage terminates. This proves effective compact C1 density
evaluation for the original clock. It does not promise feasible complexity:
the straightforward cube dimension 2n is a serious practical debt. Positive
Stieltjes rate mixtures and thin-clock convolutions offer a separate lower
dimensional acceleration question; they are not substituted automatically.

An alternative elementary route can use rational interval exponentials and
the frozen atanh-series logarithm remainder. The supplied executable
constructor runs finite original-law Gamma mixture boxes and derivative
bounds; finite resource outputs retain their explicit tail error, rather
than claiming exact equality with f.

## Effective selection, normalization and score

For the actual independent Gamma(a,1) selection, a>0, retain

    w_a(z)=gamma(a,z)/Gamma(a),
    A=integral_0^infinity w_a(z)f(z)dz>0,
    f_sel(z)=w_a(z)f(z)/A.

For positive computable a, w_a and w_a' are computable on compact positive
intervals. They can be certified directly from the positive defining Gamma
integrals, with endpoint/tail bounds, rather than trusting a floating special
function. On [d,R], w_a(z)>=w_a(d)>0. f is continuous and strictly positive
there; the compact minimum is positive. Refinement of the preceding uniform
enclosures therefore eventually certifies a positive f lower bound.
The exact selected score is

    f_sel'(z)/f_sel(z)=w_a'(z)/w_a(z)+f'(z)/f(z).

Certified interval division thus terminates on every compact positive
domain. Notice that the selection normalizer cancels in the score; this
is a useful smaller receiver for the previously admitted compact Stein
characterization. A finite set of score evaluations never characterizes
all measures. The full compact-test class and the no-atom0 domain remain
part of that separate written theorem.

The selected density also has an effective normalizer. Choose rational
0<p<1/2 and 0<q<alpha. The inherited producer gives explicit finite
positive bounds C_p>=E Z^p and C_-q>=E Z^(-q):

    C_p=alpha Gamma(p)(3/4)^p Gamma(1-2p),
    C_-q=[Gamma(alpha-q)/Gamma(alpha)] I_q,
    I_q=K(4/3)^q Gamma(1+2q)
        [2^q+q A_alpha^K 2^(q-K)/(K-q)],
    integer K>q, A_alpha=alpha max(1,2^(1-alpha)).

The I_q bound is the genuine maximum-of-first-K-sticks bound; it is not
the false assertion that their total mass is Beta(K,alpha). Markov gives
P(Z<d)<=C_-q d^q and P(Z>R)<=C_p R^(-p). Since 0<=w_a<=1, truncating
the normalizer integral loses at most the sum of those two errors.
Certified compact f/w cubature supplies the middle integral. Increasing
R, decreasing d and refining the compact evaluator gives arbitrarily
small explicit A intervals. Since A>0, a positive lower endpoint is
eventually obtained. For a=1 the independent exact shortcut
A=1-exp(-u Psi(1)) is supplied by the operational monotone Psi evaluator.
The two constructions retain independent proof paths.

Normalized selected-law TV and the new order-bounded normal ancillary
entropy error can now consume a certified positive A lower bound.
No ordinary first moment, Wasserstein1 approximation, global chart at0,
single finite FoxH law, global EML expression or addressed originalpoly
probability map has been inferred.

## Native/effectivity and reopening conditions

The theorem is a terminating effective real algorithm with explicit error
operands. The executable finite box evaluator is a computational certificate
under the stated outward elementary backend. An atlas callable with arbitrary
resources, a certified random primitive, a practical low-dimensional density
algorithm, a native complete test-class/measure semantics, and formal analytic
Lean verification are distinct producers. A resource-bounded cube run may
return an honest wide interval. It cannot silently discard Q_n, endpoints,
the normalizer, coefficient conventions or the infinite-tail distinction.

The finite-FoxH pole-multiplicity obstruction is retained. This evaluator
works on the actual moment strip; numerical analytic continuation and local
logarithmic remainder control outside it remain separate. Infinite mixtures
are allowed and, by the existing positive-cut construction, mathematically
useful. A fresh smaller-dimension certified rate-mixture implementation would
reopen the practical complexity debt without changing the law.
