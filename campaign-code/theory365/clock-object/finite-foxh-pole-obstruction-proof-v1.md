# Unbounded Mellin pole orders of the exact original and selected clock

Advisory receiver-local reconstruction after the prospective query freeze
`question-proposal-freeze-v2.json`. Physical primary2502.10483, lines163–216
and260–293, supplies the literal finite FoxH Gamma quotient convention and
its Mellin/contour guards. The all-order calculation below is for our actual
clock and is independent of that source. No source proximity identifies laws.
Root alone adjudicates. This is a written analytic proof, not a finite
arithmetic receipt or Lean verification.

## Receiver and precisely bounded exclusion

Fix u>0 and retain exactly

    Psi(s)=1/2 integral_0^infinity exp(-x) log(1+3s/(4x^2)) dx,
    L_u(s)=exp(-u Psi(s)),
    alpha=u/2,  Z_u~mu_u.

The inherited Gamma–GEM proof supplies a positive smooth density f_u on
(0,infinity), no zero atom, and literal absolutely convergent moment strip
`-alpha<Re w<1/2`. The first moment remains infinite. The continued functions
constructed below are NOT moments beyond that strip.

Consider the family of Mellin transforms

    C exp(d w) product_(j=1)^J Gamma(a_j+b_j w)
                 / product_(k=1)^K Gamma(c_k+e_k w),

with finite J,K, nonzero slopes, constant nonzero C, and the usual
meromorphic Gamma interpretation. Every pole has order at most J: a Gamma
factor has simple poles, affine substitution keeps them simple, and reciprocal
Gamma factors only cancel poles. Finite sums of such expressions still have
uniformly bounded pole order. This includes a single ordinary finite-parameter
FoxH density with an admitted Mellin formula on a nonempty common strip,
including a positive scale, power prefactor and nonzero real power change
`C x^d H(c x^r)`, c>0, r!=0. The Mellin variable becomes affine, and the
scale contributes an entire nonvanishing exponential. The actual source's
chi>0, separated-pole and strip hypotheses suffice; a proposed formula outside
them must independently supply its own valid Mellin formula.

We prove that both actual laws have unbounded pole order in their moment
continuations, excluding exactly this finite Gamma-ratio family. This does
not exclude positive mixtures of elementary FoxH kernels, additive
convolutions, unrestricted nonlinear compositions, infinite products,
infinite-parameter functions or limits. Those receivers have different
Mellin structure. Finite arithmetic cannot establish this exclusion.

## An exact log-analytic form, with branches and all orders

Put b=sqrt(3s)/2>0 and

    J(b)=integral_0^infinity exp(-x) log(1+b^2/x^2) dx.

For Re a>0, integration by parts gives

    F(a)=integral exp(-x)log(x+a)dx=log(a)+exp(a)E1(a).

Continue this equality to a=ib and a=-ib through the principal-log right
half-plane, or take its dominated boundary limit. For fixed b>0 the factors
x±ib never vanish on x>=0; the logarithms are integrable at x=0 and the
exponential tail dominates. The sum of the two principal logarithms is
`log(x^2+b^2)`. Also integral exp(-x)log x dx=-EulerGamma. Thus

    J(b)=2log b+2gamma+exp(ib)E1(ib)+exp(-ib)E1(-ib).

The expansion

    E1(z)=-gamma-log z-sum_(k>=1) (-z)^k/(k k!)

holds on the principal slit branch. It can be reconstructed directly:
differentiate E1(z)+log z, obtaining `(1-exp(-z))/z`, an entire function;
integrate its entire series and fix the constant at positive z->0. The
constant is -gamma. The power series converges on every compact subset.
No asymptotic interchange in the original singular x-integral is needed.

Define the entire even function

    S(b)=-exp(ib) sum_(k>=1) (-ib)^k/(k k!)
         -exp(-ib) sum_(k>=1) (ib)^k/(k k!).

Using log(±ib)=log b±i*pi/2 gives exactly

    J(b)=2(1-cos b)(gamma+log b)+pi sin b+S(b).

Let c=sqrt(3)/2 and y=sqrt s. The exact real-positive identity is

    Psi(s)=A(y)+H(s)log s,
    H(s)=(1-cos(c sqrt s))/2,
    A(y)=(gamma+log c)(1-cos(cy))+(pi/2)sin(cy)+S(cy)/2.

Here A is entire in y, A(0)=0, and H is entire in s with H(0)=0 and

    H(s)=(3/16)s+O(s^2),   A(y)=(pi sqrt(3)/4)y+O(y^2).

Every branch in this calculation is fixed; there is no substitution of the
asinh clock or opportunistic Ei cut. In particular the nonzero s log s
coefficient is literally 3/16.

For each integer N>=1, Taylor-expand exp(-u A(y)) and the entire H(s) and
expand exp(-u H(s)log s) through log degree N. Since H(s)=O(s) and
s|log s|->0, the exponential-series remainder is
`O(s^(N+1)|log s|^(N+1))`. Truncating the analytic coefficients after
y-degree2N gives, on the positive s branch,

    L_u(s)=sum_(k=0)^(2N) s^(k/2) P_k(log s)
                  +O(s^(N+1/2)(1+|log s|^(N+1))),

with P_0=1 and deg P_k<=floor(k/2). The estimate follows from the ordinary
analytic Taylor bounds on a fixed small disk and the preceding exponential
remainder, so it holds to any requested finite N. At integer exponent n,
the highest log power arises only from n copies of the lowest H-term:

    coefficient_[s^n(log s)^n] L_u(s)=(-3u/16)^n/n!.

Any log factor costs at least one full s-power, and exp(-u A(0))=1;
additional half-integer or higher terms cannot cancel this coefficient.

## Fractional moments and meromorphic continuation

On 0<Re w<1/2 the positive fractional-moment identity, then analytic
continuation inside that strip, is

    M_u(w)=E Z_u^w
          =w/Gamma(1-w) integral_0^infinity (1-L_u(s))s^(-w-1) ds.

The integral from1 toinfinity is holomorphic on Re w>0, since 0<L_u<=1.
Subtract the displayed finite expansion on0<s<1. Its remainder integral
is holomorphic on Re w<N+1/2. Each subtracted term has explicit integral

    integral_0^1 s^(lambda-w-1)(log s)^j ds
                      =(-1)^j j!/(lambda-w)^(j+1).

These representations agree on their common original strip, hence agree
on overlaps by uniqueness. Taking arbitrarily large N produces a meromorphic
continuation to Re w>0. This derivation never asserts a convergent moment
outside the inherited literal strip.

At an integer n>=1, the highest pole of the integral comes from the unique
log^n coefficient of1-L_u. It is

    -(3u/16)^n/(n-w)^(n+1).

All other terms at exponent n have smaller log degree, and terms at other
exponents are holomorphic near w=n. Moreover

    w/Gamma(1-w)=(-1)^n n! (w-n)+O((w-n)^2).

Consequently the continued moment has an EXACT order-n pole at every n>=1,
with principal part

    M_u(w)=n!(3u/16)^n/(w-n)^n + lower pole orders.

The principal coefficient is positive and nonzero. The unbounded sequence
of pole orders contradicts every finite Gamma-ratio candidate agreeing on
a nonempty common Mellin strip. Agreement on a vertical line carrying the
analytic transforms also determines the same analytic continuation.

## The selected law inherits the same unbounded poles

Fix a>0, w_a(z)=gamma(a,z)/Gamma(a), and the inherited normalization
`Z_a(u)=E w_a(Z_u)>0`. The selected density is
`p_(u,a)(z)=w_a(z) f_u(z)/Z_a(u)` and its literal strip remains
`-(a+alpha)<Re w<1/2`.

The removed tail has transform

    D_a(w)=integral_0^infinity z^w (1-w_a(z))f_u(z) dz.

At zero, the inherited f_u(z)~C z^(alpha-1) makes this holomorphic for
Re w>-alpha. At infinity,

    1-w_a(z)=Gamma(a,z)/Gamma(a)
             <=2^a exp(-z/2),    z>=1,

because in the defining integral exp(-t)<=exp(-z/2)exp(-t/2).
The remaining polynomial-log factors are bounded on compact w-sets after
exponential damping, and f_u is a probability density. Thus D_a is
holomorphic at every positive integer (indeed on Re w>-alpha).

On the common moment strip,

    M_sel(w)=[M_u(w)-D_a(w)]/Z_a(u).

Its meromorphic continuation therefore has exact order n at w=n and leading
coefficient `n!(3u/16)^n/Z_a(u)`. Both original and selected densities are
outside the stated finite Gamma-ratio/FoxH family. The original positive
FoxH mixture, all-u thin-time convolution, ordinary density, sampling law,
Mellin endpoints and infinite first moments are preserved.

## Residual handoff

This answers the finite Gamma-ratio possibility under its explicit Mellin
premise. It does not supply a finite native exact-law sampler or a global
original-poly/EML realization. Useful successor questions are whether an
infinite-parameter/log-analytic Mellin class admits an effective guarded
native receiver, and how its all-order coefficients support certified
evaluation without using meromorphic continuation as moment convergence.
