# An exact finite-random sampler and physical density for the changed cusp law

Advisory Theory376 construction. This concerns the actual Theory375
continuous-low-Thorin plus 512-positive-atom CHANGED law. It does not identify
that law with the original e^(-t) Thorin law, a finite Gamma sum, or a finite
Fox-H expression. All shapes, rates and branches below are positive real.

Put c²=3/4, epsilon=2^(-20), T=16,
t_j=2^(-20+3j/64), j=0,...,512,
w_j=(exp(-t_j)-exp(-t_(j+1)))/2, b_j=t_j t_(j+1)/c².
The Thorin measure U is the pushforward of dt/2 on (0,epsilon) by
b=t²/c², plus sum_j w_j delta_(b_j). Its total mass is

    theta=(epsilon+exp(-epsilon)-exp(-T))/2>0.

Let B=max_j b_j=b_511. Its support is in (0,B], it has no atom at zero,
and integral log(B/b)U(db)<infinity. The low contribution is integrable
because integral_0^epsilon |log t|dt is finite. Define

    Psi_plus(lambda)=integral log(1+lambda/b) U(db),
    A=u theta,
    Lambda=u integral log(B/b) U(db), u>0.

The inherited arctangent formula is exactly this low continuous contribution
evaluated at lambda=x². The new result is the following probability identity:

    X_plus,u = G + sum_(i=1)^N Y_i,                       (1)
    G~Gamma(shape A, rate B), N~Poisson(Lambda),

with all variables independent, and jump probability density

    h(y)=(u/Lambda) integral (exp(-by)-exp(-By))/y U(db), y>0. (2)

Lambda is strictly positive for this measure. This is a Gamma plus FINITE
compound-Poisson representation, with a finite number of random draws almost
surely and finite expected count. It is not a finite sum with deterministic
count, and it does not erase the infinite mean of X_plus,u.

## Exact proof and an explicit low-mark sampler

For each 0<b<=B,

    log(1+lambda/b)-log(1+lambda/B)
      =integral_0^infinity (1-exp(-lambda y))
          (exp(-by)-exp(-By)) dy/y,
    integral_0^infinity (exp(-by)-exp(-By))dy/y=log(B/b).

The integrands are nonnegative, so Tonelli proves both equalities after
integration against U. This gives the Gamma exponent plus a finite Levy
measure of mass Lambda, and proves (1). Moreover

    (exp(-by)-exp(-By))/y=integral_b^B exp(-ry)dr.

Thus a jump is sampled by first choosing b with probability measure
log(B/b)U(db)/(Lambda/u), then choosing R log-uniform on [b,B], and finally
Y~Exp(rate R). The zero-weight b=B endpoint is never selected.

For the 512 atomic marks the weights are w_j log(B/b_j). For the low
continuum put L0=log(Bc²/epsilon²)>0. Its total unnormalized mark mass is
epsilon(L0+2)/2. Conditional on selecting this continuum, choose

    t=epsilon U1                with probability L0/(L0+2),
    t=epsilon U1 U2             with probability 2/(L0+2),

where U1,U2 are independent Uniform(0,1), and set b=t²/c². Indeed the
product of two uniforms has density -log(t/epsilon)/epsilon, so this
mixture has exactly density [L0+2log(epsilon/t)]/[epsilon(L0+2)].
Then choose independent V,W~Uniform(0,1), put
R=exp((1-V)log b+V log B), and Y=-log W/R.
Endpoints of the ideal uniforms have probability zero. Logarithmic
implementation avoids underflow; the ideal law is exact, while a finite-bit
sampler needs its own certified random-bit and rounding contract.

This removes arctangent from the RANDOM sampling algorithm. The native
deterministic exponent still uses arctangent or its integral, or the
principal complex-log identity
atan z=(Log(1+iz)-Log(1-iz))/(2i) for z>=0. Two complex logarithms do not
become a real native EML operation unless its complex branch syntax and
cost model have been supplied. Gamma, Poisson and uniform random primitives
also remain an explicit native-interface obligation.

## Physical density, score, and certified Poisson truncation

Let g(x)=B^A x^(A-1)exp(-Bx)/Gamma(A), x>0, and g=0 for x<0. Then

    p(x)=exp(-Lambda) sum_(n>=0) Lambda^n/n! (g*h^(*n))(x). (3)

The n=0 term proves p(x)>=exp(-Lambda)g(x)>0 for every x>0. Formula (3)
is a positive one-dimensional Volterra convolution recursion: if f_0=g,
f_(n+1)(x)=integral_0^x f_n(x-y)h(y)dy. It has no simplex dimension growing
with the number of Thorin atoms. Practical validated quadrature still has
to account for each one-dimensional quadrature error; unvalidated floating
output is only computational evidence.

Write

    H0=(u/Lambda)integral(B-b)U(db),
    H1=(u/(2Lambda))integral(B²-b²)U(db).

The exponential integral in (2) gives 0<=h<=H0 and |h'|<=H1 globally.
These constants are finite and explicit. The low terms are
integral_0^epsilon (B-t²/c²)dt/2 and
integral_0^epsilon (B²-t^4/c^4)dt/2, respectively; the atom terms are finite
sums. This also removes the apparent y=0 cancellation in numerical h.

Let K>=0 and let p_K retain n=0,...,K in (3), with omitted Poisson
probability eta_K=P(N>K). Because every n>=1 convolution is bounded by H0,

    0<=p-p_K<=H0 eta_K.                                 (4)

On any compact [a,b] subset (0,infinity), put G_ab=sup_[a,b]g and
C_ab=H0 max(G_ab,H0)+H1. The derivative of the n=1 convolution equals
g(x)h(0)+integral_0^x g(z)h'(x-z)dz. For n>=2 apply the same formula to
h*h^(*(n-1)): its derivative is bounded by H0²+H1. Consequently every
n>=1 term has derivative bounded on [a,b] by C_ab, and

    |p'-p_K'|<=C_ab eta_K.                              (5)

These arguments hold for EVERY A>0, including A<=1, since g is locally
integrable and the derivative is put on the smooth jump factor. Term n=0
is computed explicitly and need not have a globally bounded derivative.
The normally convergent derivative series proves p is continuously
differentiable away from zero. Further derivatives follow in the same way
with the finite rate moments of U.

The lower bound m_ab=exp(-Lambda)min_[a,b]g>0 gives an explicit score
certificate. If |p_K'|<=M_K on the compact interval, then

    |p'/p-p_K'/p_K|
       <=C_ab eta_K/m_ab + M_K H0 eta_K/m_ab².           (6)

Quadrature error adds separately to (4)--(6). The subprobability p_K has
missing mass eta_K exactly. Normalizing it gives the conditional law
X|N<=K and total-variation error at most eta_K, by the mixture decomposition.
This is a WHOLE-law TV certificate for truncating the changed sampler;
it is not a TV certificate comparing the changed and original laws.
For K+1>Lambda the elementary exponential Markov bound is
eta_K<=exp(-Lambda)[e Lambda/(K+1)]^(K+1).

## Both Mellin endpoints are explicit and sharp

The bounded jump density implies that the n>=1 contribution to p is
O(x^A) at zero, whereas the no-jump term is
exp(-Lambda)B^A x^(A-1)/Gamma(A)(1+O(x)). Thus negative moments
E[X^(-a)] are finite exactly for 0<a<A. In that range Tonelli gives

    E[X^(-a)]=1/Gamma(a) integral_0^infinity
                lambda^(a-1) exp(-u Psi_plus(lambda))dlambda.

For the upper endpoint, the low component of the Levy density is
c sqrt(pi)/(4 y^(3/2)) erf(epsilon sqrt(y)/c). Subtracting the finite
Gamma reference and adding the middle atoms changes it only by exponential
terms. Therefore h(y) is bounded above and below by positive constants
times y^(-3/2) for sufficiently large y. Its p-th moment is finite exactly
for 0<p<1/2. One jump has positive probability, so X has infinite p-th
moment for p>=1/2; for 0<p<1/2, subadditivity of x^p and E[N]<infinity
give finiteness of the compound-Poisson moment. The Gamma summand causes
no upper-tail restriction. Consequently the physical density Mellin
transform integral x^(z-1)p(x)dx has the sharp absolute-convergence strip

    1-A < Re z < 3/2.                                  (7)

There is no meromorphic continuation claim. A finite-atomic replacement
would remove the right endpoint obstruction and cannot reproduce this
law, despite arbitrarily close compact Laplace observations.

## Identifiability and remaining receiver comparisons

The intrinsic Thorin measure is a measure; permuting or fusing equal-rate
atom marks does not change it or (1). Different mark parametrizations of
the low mixture do not identify different intrinsic laws. The Gamma/Poisson
reference rate B is a selectable representation parameter: any larger B
gives a different sampler for the SAME Psi_plus, with adjusted Lambda.
This is a new exact chart-redundancy test. B is not an intrinsic invariant.

The original clock has unbounded Thorin rate support and cannot use this
single finite B decomposition unchanged. Its retained positive-rate
mixture evaluator, original Fox-H continuation, chosen law/state/E81/core
map, selected-event normalization, full operator-first Stein observer and
native syntax remain separate questions. The new finite stochastic
construction supplies an actual changed law and exact cost/tail operands
with which those original receiver maps must be tested.
