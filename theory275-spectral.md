# Theory275 — native group-ring Mellin collisions and cover residuals

Main mathematical reconstruction. This extends the already registered
Theory200 circle receiver; r=1 is explicitly inherited, not rediscovered.
The new atlas adapter is the all-r PRODUCT boundary and its multiplicity,
finite-cover and moment interfaces. These are scoped exact mathematics,
not a claim of new classical analysis or of arbitrary determinant approximation.

## 1. A supplied group-ring chain operator

For r>=1 put Gamma=Z^r and let u_j be its commuting translations. Take the
two-term based chain complex with one copy of ell^2(Gamma) in degrees1 and0
and actual integral group-ring boundary

    d_r=product_j(1-u_j),     Delta_r=d_r^*d_r.

This is NOT the full cellular chain complex of the r-torus when r>1, and
its homology is not called group homology. Fourier transformation identifies
N(Gamma) with L-infinity(T^r), its trace with probability Haar integral,
and Delta with multiplication by

    Lambda=product_j lambda_j,   lambda_j=4sin^2(theta_j/2).

Each lambda has density 1/[pi sqrt(lambda(4-lambda))] on(0,4), the
Theory200 circle law. Their independence is literal product Haar measure.
The zero set is a finite union of coordinate subtori of measure zero.
Thus d is injective with dense range. Its essential infimum is zero, so
the range is not closed. Both REDUCED L2-Betti numbers vanish; the
unreduced degree0 quotient does not vanish.

The Fourier/Fuglede-Kadison convention agrees with
[Lueck, Example2.15](https://him-lueck.uni-bonn.de/data/2102.04549.pdf).
Integrability of log lambda follows from log|theta| near its zero. The
circle integral is0, and finite additivity therefore gives

    log det_N(Gamma)(Delta_r)=0,       det(Delta_r)=1.      (1)

This establishes determinant class for this operator, not via weak
convergence alone and not for all group-ring matrices.

## 2. Actual Mellin packet, strip and repeated poles

By lambda=4x and the beta integral,

    Z_r(s)=trace(Delta_r^(-s))
          =[4^(-s) Gamma(1/2-s)/(sqrt(pi) Gamma(1-s))]^r,
          Re(s)<1/2.                                    (2)

The input beta identity and its positive-real-part guards are
[DLMF5.12.1](https://dlmf.nist.gov/5.12.E1).
For h_r(t)=trace(exp(-t Delta_r)), Tonelli for real s followed by absolute
convergence for complex s gives the HEAT Mellin transform

    integral_0^infinity t^(s-1) h_r(t) dt = Gamma(s) Z_r(s),
    0<Re(s)<1/2.                                        (3)

No projection is subtracted because the zero atom is absent. The right side
has a pole of EXACT order r at s=1/2; Gamma(s) and Gamma(1-s) have finite
nonzero values there. In the variable (1/2-s) its leading coefficient is

    sqrt(pi)/(2*pi)^r.

It is a branch-aware Mellin-Barnes/gamma-factor macrocell with a specified
positive trace receiver. It is not a finite EML expression. Analytic
continuation beyond the strip is not the convergent integral(3).

## 3. Real-variable proof of the logarithmic heat response

This checks pole interpretation without assuming a contour shift. Set
X=lambda/4 and Y=-log X. The density of Y is

    g(y)=exp(-y/2)*h(y),
    h(y)=1/[pi sqrt(1-exp(-y))]=c+k(y),   c=1/pi.

k is nonnegative, integrable, has all polynomial moments, behaves as
O(y^-1/2) at0, and decays exponentially at infinity. For r>=2, expand
(c+k)^{*r}. The all-constant term is c^r*y^(r-1)/(r-1)!.
Each term with j in[1,r-1] copies of k is O(y^(r-j-1)) as y tends to
infinity, by its L1 norm and the polynomial convolution kernel. The
all-k term decays exponentially times a polynomial: the bound
k(y)<=C exp(-y/2)y^-1/2 and the beta convolution prove this directly.
For r=1 use h(y)=c+O(exp(-y)). Consequently, after changing back from
sum Y to Lambda=4^r exp(-sum Y), its density has leading term

    f_r(lambda) ~ [(2*pi)^(-r)/(r-1)!]
                  lambda^-1/2 (log(1/lambda))^(r-1).     (4)

For r>=2 the remainder is O(lambda^-1/2 (log(1/lambda))^(r-2)).
Integrating(4), or substituting u=t*lambda in the heat integral, is
justified by the same polynomial-log bound and the integrability of
exp(-u)u^-1/2 |log u|^j. The part lambda>=epsilon decays exponentially.
It follows that

    N_r(lambda) ~ [2/( (2*pi)^r (r-1)!)]
                  lambda^1/2 (log(1/lambda))^(r-1),

    h_r(t) ~ t^-1/2 (log t)^(r-1)
                 /[2^r*pi^(r-1/2)*(r-1)!].             (5)

Thus all r have the SAME reduced Betti number0, determinant1 and
Novikov-Shubin exponent1 in Theory200's convention
2 lim log(N(lambda)-N(0))/log lambda. Pole order/log degree separates
every r. Incidence degree still remains(1,0); r is neither fractional
cell degree nor the claimed topological dimension of this two-term complex.

## 4. Exact finite-quotient and moment checks

Use the actual quotient Gamma->(Z/N)^r for N>=2 and the same group-ring
boundary. The eigenvalues are products of 4sin^2(pi*k_j/N). A product
vanishes exactly when some k_j=0, hence

    nullity(Delta_(r,N))=N^r-(N-1)^r,
    normalized_nullity=1-(1-1/N)^r ->0.                 (6)

The classical circle product product_(k=1)^(N-1)|1-exp(2pi*i*k/N)|^2=N^2
follows by evaluating (x^N-1)/(x-1) at x=1. In the nonzero product each
coordinate's eigenvalues recur (N-1)^(r-1) times, giving

    pdet Delta_(r,N)=(N^2)^[r*(N-1)^(r-1)],
    log(pdet)/N^r=2r*(N-1)^(r-1)*log(N)/N^r ->0.        (7)

The pseudodeterminant omits kernel; the ordinary finite determinant is0.
Thus naive determinant comparison would be an intentionally wrong hostile.
The limits are proved for fixed r. Arbitrary deck groups or r varying with
N are outside this statement.

Independently, the constant Laurent coefficient of (2-u-u^-1)^m is
binom(2m,m), by (1-u)^m(1-u^-1)^m. Product independence gives

    trace(Delta_r^m)=binom(2m,m)^r.                      (8)

Finite quotient trace aliases coefficients whose exponent is a multiple of
N. There is NO alias if N>m, so(8) is exactly preserved then. At N=m>0
the extra +/-N terms show why dropping the threshold is unsound. These
are exact moment/fold certificates, not numerical quadrature evidence.

## 5. Receiver boundaries and next transport

This supplies the missing GROUP receiver for a repeated-pole mechanism,
while preserving Theory274's different exponential-product measures as a
separate proof route. There is no assertion that those distributions equal
this arcsine-product law. Factorization gives an actual boundary operator;
Fourier trace gives the positive measure; Mellin multiplication exposes
the higher log response; finite quotients retain a kernel residual.

The sum operator sum_j(2-u_j-u_j^-1), used by the torus Laplacian, has a
different near-zero exponent and is not substituted for the product.
This is a strong hostile against confusing direct sums with Mellin products.
No native tube algebra, Jones standard invariant, nonabelian determinant
approximation or building rigidity is supplied. A useful next question is
which non-product or twisted group-ring operators preserve enough of this
factor structure to compute their pole and finite-cover corrections.

Discovery origin: main manual construction, with an independently returned
matching derivation by the search agent AFTER its questions were frozen.
The actual retrieval results are evaluated separately; this is not counted
as a search-discovered theorem.
