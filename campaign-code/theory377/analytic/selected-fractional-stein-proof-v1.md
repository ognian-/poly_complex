# Selected fractional Stein operators and hard-selection influx

Theory377 advisory. Original u>0 and kernel
k(y)=1/2 integral_0^infinity exp(-t-4yt^2/3)dt<=1/2 are fixed.
The inherited original jump identity is an input. Source2609.24681 explicitly
requires a finite first moment for its unrestricted Fourier proof; the
original law has infinite mean. The following damped proof does not import
that missing hypothesis. Selection changes the law and is kept marked.

## Positive exponential selection: exact operator and characteristic kernel

For c>0 choose w_c(x)=exp(-cx), Z_c=exp[-u Psi(c)], and let P_c=w_c P/Z_c.
Direct substitution in the original identity with g(x)=exp(-cx)f(x) gives

 (A_c f)(x)=x f(x)-u integral_0^infinity exp(-cy)k(y)f(x+y)dy,
 E_(P_c) A_c f=0.                                             (1)

Its exact Laplace transform is exp[-u(Psi(c+b)-Psi(c))]. Thus its mean
u Psi'(c) is finite. Its normalized Levy/Thorin rate representation is
shifted b_rate->b_rate+c; the original atom marks are retained, with the
new tilt/reference clearly recorded. This is an actual selected original
law, not the changed continuous-low/512-atom law.

For 0<r<1 and b>=1, apply (1) to f(x)=x^-r exp(-bx) FIRST:

 phi_(c,b,r)(x)=x^(1-r)exp(-bx)
  -u integral_0^infinity exp(-cy)k(y)(x+y)^-r exp[-b(x+y)]dy.    (2)

At x=0 use the convergent integral; y^-r is integrable at zero. A uniform
bound is B_r=((1-r)/e)^(1-r)+u Gamma(1-r)/2. Tonelli proves the identity
for this nonnegative f by the original damped integrals, or by truncation
and domination. Both independently sampled legs are required for the
kernel product; sharing a leg instead computes a variance.

For r=0, phi_(c,b,0)=(x-u Psi'(c+b))exp(-bx). For any signed difference
mu of two probabilities let F(b)=integral phi_(c,b,0)dmu. The same
right fractional integral as Theory376 gives
G(b)=integral phi_(c,b,r)dmu=I_-^r F(b). Now F=O(1/b), F'=O(1/b^2),
since Psi'(c+b)<=1/[2(c+b)] and -Psi''(c+b)<=1/[2(c+b)^2]. Therefore
I_-^(1-r)G'=-F, with an absolutely convergent beta-integral proof.
If G vanishes on a dense sequence in [1,2], analyticity gives G=0 for
all positive b, hence F=0. The Laplace transform H of mu then satisfies
H'(b)=-u Psi'(c+b)H(b); H(0)=mu(1)=0, so H=0 and mu=0.
The bounded kernel sum_m 2^-m phi_(c,b_m,r)(x)phi_(c,b_m,r)(z)/(1+B_r^2)
is consequently characteristic on ALL probabilities on [0,infinity).
Its target expectation is zero and its first M term tail is at most
[B_r^2/(1+B_r^2)]2^-M. No finite truncation is characteristic by this proof.
This supplies the selected fractional operand for each explicit c>0.
It does not classify arbitrary selectors, arbitrary mixtures or r=1.

## Hard selection has an incoming-jump term

For a fixed 0<a<b<infinity, let p be the positive continuous original
physical density and Z_ab=integral_a^b p(x)dx>0. The inherited damped
identity implies the renewal equation
x p(x)=u integral_0^x k(x-z)p(z)dz a.e.; continuity gives it everywhere
where p is continuous. Define the strictly positive incoming flux

 J_a(x)=u integral_0^a k(x-z)p(z)dz, a<=x<=b,
 d_a(x)=x-J_a(x)/p(x)=u/p(x) integral_a^x k(x-z)p(z)dz.

Then d_a(a)=0, d_a(x)>0 for x>a and d_a(x)<=x. A direct change of order
in the compact triangle proves the CORRECT selected identity

 E_[a,b] [d_a(X) f(X)-u integral_0^(b-X) k(y)f(X+y)dy]=0.      (3)

No lower-support source point has been dropped. If d_a is incorrectly
replaced by x, the expectation for f>0 is
Z_ab^-1 integral_a^b J_a(x) f(x)dx>0. This exact residual proves that
simply truncating the forward jump integral is not a Stein operator for
hard selection away from zero. The upper cutoff only truncates outgoing
jumps; the lower cutoff supplies the missing incoming flux.

Taking f=x^-r exp(-sx) on [a,b] is harmless for every real r because a>0.
Reapplying (3) on both independent legs yields the exact four-term product,
including the two single shifts and the double shifted term. It is PSD
as an outer product of the FULL corrected scalar feature. The normalizer
and J_a require the original physical density evaluator. Characteristicness
of this hard-selection Volterra feature family and effective uniform
conditioning as a->0 remain separate open questions. Formula (3) alone
does not prove these stronger claims or supply a native random/RKHS port.

## Concrete exact hostile on a finite Gamma atom

For Exp(rate1), u=1,k(y)=exp(-y), p(x)=exp(-x). On [a,b],
J_a(x)=a exp(-x), d_a(x)=x-a. The selected operator is therefore
(x-a)f(x)-integral_0^(b-x)exp(-y)f(x+y)dy. The naive uncorrected operator
has residual a E_[a,b]f(X), strictly positive. This is a new selected-law
boundary test; the old unselected inverseweight test remains an input.
