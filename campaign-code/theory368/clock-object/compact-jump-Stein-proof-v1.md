# A positive-halfline jump receiver for the actual infinite-mean law

Advisory independent reconstruction after the source/question and constructor
freezes. Fresh source2609.24681v1 lines1005–1101 assumes a finite first scale
moment and uses characteristic differentiation. That theorem is not imported.
The following Laplace argument repairs the actual receiver on stated domains.

Retain beta=u/2>0, Y=3/(4X^2), X~Exp(1), nu=beta Law(Y), and
L(t)=exp[-int log(1+ty)nu(dy)]. Nu has total beta, but int y nu(dy)=infinity.
For t>0, y/(1+ty)<=1/t justifies differentiation under the finite nu integral.
The positive original clock law has

    -L'(t)=L(t) int y/(1+ty)nu(dy).

Define k(a)=int exp(-a/y)nu(dy), a>=0. Then 0<k(a)<=beta, k(0)=beta,
and its Laplace transform is int y/(1+ty)nu(dy), by positive Tonelli. The
locally finite positive measure x mu_u(dx) and the convolution mu_u*(k da)
have equal finite Laplace transforms at every t>0. Tilt both by exp(-t0 x)
to obtain finite measures, and use uniqueness of finite-measure Laplace
transforms. Therefore they are equal as locally finite measures. No finite
unweighted first moment or characteristic derivative at0 has been assumed.

For every bounded Borel phi supported in [0,R], Fubini is absolutely valid:

    E[X phi(X)]=E[int_0^infinity k(a)phi(X+a)da],
    |int k(a)phi(x+a)da|<=beta R ||phi||_infinity.

Here X denotes clock time in the expectation; the Exp variable used above
is a separate named producer. Thus

    T phi(x)=x phi(x)-int_0^infinity k(a)phi(x+a)da

is a genuine Stein expectation operator on the positive halfline, including
C_c^infinity((0,infinity)). It is not the invalid pointwise equation
T phi=0 and does not silently identify finite chart observations with laws.
The same identity holds for phi(x)=exp(-t x), t>0: its absolute shift integral
is at most beta/t and x exp(-t x) is bounded. Conversely a probability P on
[0,infinity) satisfying these exponential tests has a differentiable Laplace
transform solving -L_P'=a(t)L_P with the same a(t). Hence L_P/L is constant
on t>0, and continuity at0 and mass1 give that constant1. These full damped
tests characterize the original law and its no-atom0 condition. A finite
test table does not.

The actual kernel is explicitly one-dimensional:

    k(a)=beta int_0^infinity exp(-z-4az^2/3)dz,
    k(a)=beta sqrt(3pi)/(4sqrt a) exp(3/(16a))
                     erfc(sqrt3/(4sqrt a)), a>0.

The integral formula avoids cancellation in the erfc form near a=0. A finite
positive-cutoff integral0..R has omitted tail at most beta exp(-R), uniformly
for a>=0. On a whole complex quadrature ball the integrand is entire; for
parameter families a in[amin,amax]>=0 use separate real outward parameter
monotonicity. The exact bounds k(amax)<=k(a)<=k(amin) are retained.

For an arbitrary supplied selection w_a(x)=gamma(a,x)/Gamma(a), a>0,
g=w_a f/A_a and A_a>0, apply the original identity to phi/w_a on a compact
positive support [epsilon,R]. The resulting selected operator is

    T_sel phi(x)=x phi(x)-w_a(x) int k(y)phi(x+y)/w_a(x+y)dy.

Its expectation under g is zero. On that compact domain w_a(epsilon)>0,
so its shift part is bounded by beta R ||phi||/w_a(epsilon). A_a is the
normalization of the selected LAW and never a pointwise floor for w_a.
The compact score Stein identity and this jump identity are useful alternate
operators on the same selected law; neither substitutes the selected law
for the original independent subordinator time law.

For a supplied positive lower bound A_a>=A0, the original-law conditional
restriction to [epsilon,R] has selected omitted mass at most
[w_a(epsilon) F(epsilon)+S(R)]/A0. For every bounded selected Stein observable
B with an ACTUAL certified sup norm K, the expectation discrepancy after
conditioning is at most 2K times that omitted mass. This follows from the
standard total-variation dual convention sup_events and includes the factor2.
An arbitrary unbounded Stein observable does not inherit this estimate.

Residuals: arbitrary endpoint/inverse-weight domains, quantitative solution
bounds for the Stein equation, RKHS characteristic kernels, random primitive
semantics, native EML/FoxH/poly dispatch and unrestricted chart gluing remain.
The source finite-dimensional parameter chart cannot replace the continuous
intrinsic nu. Reopen with a supplied test/domain/normalizer or exact native
implementation; the broader Stein and chart parents remain pending.
