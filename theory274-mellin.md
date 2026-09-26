# Theory274 — a native continuous spectral collision receiver

This extends the Wave36/T254 finite-atomic suggestion using an actual bounded
positive operator, a positive trace, its heat function, and a Mellin packet.
It is a new client in this atlas, not a novelty claim for exponential
convolution or the Mellin transform. No group Laplacian, tube algebra,
subfactor standard invariant or perfectoid comparison is inferred.

## 1. Positive spectral families before their formula

Let a_1,...,a_r be positive real numbers, r>=1. Independently choose T_j
with density a_j exp(-a_j t) on t>0; set Lambda=exp(-sum_j T_j).
Its law mu_a on (0,1) is a probability measure, defined even when rates
coincide. For complex s with Re(s)<min_j a_j, Tonelli followed by absolute
Fubini gives

    int lambda^(-s) dmu_a(lambda) = prod_j a_j/(a_j-s).       (1)

In particular its moments are m_n=prod_j a_j/(a_j+n), n>=0, and

    int log(lambda) dmu_a = -sum_j 1/a_j.                    (2)

For distinct rates, partial fractions give a density

    f_a(lambda) = sum_j [prod_k a_k / prod_(k!=j)(a_k-a_j)]
                          * lambda^(a_j-1).

Individual coefficients can be negative. Positivity comes from the
probabilistic convolution, not from pretending this is a positive mixture.
For rates (a,b), it is ab(lambda^(a-1)-lambda^(b-1))/(b-a).

As all rates tend to a>0 the limiting law is

    f_(a,r)(lambda)=a^r/(r-1)! * lambda^(a-1)*(-log lambda)^(r-1).

One rigorous coupling uses T_j=U_j/a_j with fixed independent unit-rate
exponentials U_j. Almost sure convergence gives weak convergence; keeping
all rates >=epsilon>0 dominates their log moments by sum U_j/epsilon.
Thus (2) also converges. This is a determinant-class collision, unlike
unguarded weak convergence of arbitrary trace measures.

## 2. Actual Hilbert complex, not only a distribution label

Let A=L-infinity((0,1),mu_a) with its probability trace tau. Multiplication
by sqrt(lambda) on L2(A,tau), the Hilbert space carrying its standard right
A-action (a finite Hilbert von Neumann module, not an A-valued Hilbert
C*-module), is bounded,
adjointable, injective and has dense nonclosed image. Injectivity/dense
image follow because lambda>0 almost everywhere and the operator is
self-adjoint. Its image is not closed since every neighborhood of0 has
positive spectral mass; normalized vectors supported on (0,epsilon) have
norm-one input and image norm at most sqrt(epsilon).

The two-term complex C_1 --d--> C_0 with both C_i=L2(A) and d=sqrt(lambda)
therefore has ordinary chain degrees1,0 and module trace dimensions1,1.
Both Laplacians are Delta=lambda, both reduced L2-Betti numbers are zero,
and neither zero Betti number asserts closed range or a spectral gap.
The positive-operator Fuglede--Kadison logarithmic determinant convention is

    log det_A(Delta)=tau(log Delta)=-sum_j 1/a_j,
    log det_A(d)=-1/2 sum_j 1/a_j.

Here determinant class is proved by the finite absolute log moment in(2);
no uncontrolled limit or zero-eigenvalue subtraction is hidden. This gives
actual reduced-L2-acyclic, non-gap examples distinguished by their determinant.
The unreduced quotient H_0=L2(A)/im(d) is nonzero because the dense image
is proper; algebraic acyclicity is not asserted.
For instance rates(1) and(2) have equal trace ranks and zero Betti numbers,
but log determinants -1 and -1/2. Torsion sign conventions are not silently
assigned, and this is not an assertion that A is a group von Neumann algebra.

## 3. Heat, Mellin and a gamma-ratio contour

The heat trace h_a(t)=tau(exp(-t Delta)) is entire in complex t since
0<lambda<1 and the measure is finite. For 0<Re(s)<min_j a_j,
absolute Fubini and the Euler Gamma integral give

    int_0^infinity t^(s-1) h_a(t) dt
       = Gamma(s) prod_j a_j/(a_j-s).                      (3)

This strip is essential: h(0)=1 imposes Re(s)>0 and the near-zero spectrum
imposes the upper boundary. Inserting
1/(a_j-s)=Gamma(a_j-s)/Gamma(a_j+1-s) gives a typed gamma-ratio packet,
with its poles, multiplicities and contour c between0 and min a_j retained.
The inverse Mellin integral on that upward contour equals h_a(t) for
t>0. It converges absolutely and represents the same holomorphic function
on |arg t|<pi/2. One proof applies Fourier inversion to the integrable
smooth function x->exp(cx)h_a(exp x); its Fourier transform is(3),
integrable by Gamma's vertical decay and the rational factors.

The original integral need not represent h outside this sector. The entire
heat function supplies the continuation by its own receiver, without claiming
arbitrary Fox-H contour existence or identifying this family with T273's
triple-Gamma solution.

The transform and inversion conventions are checked against
[DLMF 2.5](https://dlmf.nist.gov/2.5); the Euler integral convention against
[DLMF 5.9](https://dlmf.nist.gov/5.9). The family-specific assertions above
are established by the displayed absolute-integrability arguments.

## 4. Collision retains logarithmic spectral information

At a repeated rate a the spectral distribution is explicitly

    N_(a,r)(lambda)=lambda^a * sum_(j=0)^(r-1)
                        [a*(-log lambda)]^j/j!,  0<lambda<1.

Its near-zero logarithmic exponent satisfies
lim_(lambda->0) log N(lambda)/log lambda=a, for every r. Nevertheless(3)
has a pole of order r at s=a, and N retains the log multiplicity r-1.
Thus the exponent alone forgets an entire collision invariant. This is a
spectral-distribution exponent, not a fractional chain degree or an
unannounced choice between Laplacian and singular-value NS conventions.

Directly substitute u=t lambda in the heat integral. For real t->infinity,

    h_(a,r)(t)=a^r/(r-1)! * t^(-a)
      * sum_(j=0)^(r-1) binom(r-1,j) (log t)^(r-1-j) (-1)^j Gamma^(j)(a)
      + O(exp(-t)*t^(-r)).                                (4)

To bound the remainder, the omitted integral is over u>=t; write u=t+v,
use log(1+v/t)<=v/t and exponential decay. For a fixed a,r and t>=1,
the remaining polynomial factor is uniformly integrable against exp(-v).
Equation(4) follows without guessing a contour orientation sign.

## 5. A finite-observer hostile and remaining adapters

For any integer N>=0 take the shifted Legendre polynomial
L_(N+1)(lambda)=P_(N+1)(2lambda-1). Orthogonality gives
int_0^1 lambda^k L_(N+1)(lambda)d lambda=0 for 0<=k<=N.
Since |L_(N+1)|<=1 on[0,1], the probability densities
1 and 1+epsilon L_(N+1), 0<|epsilon|<1, are positive and share their
first N moments, but are distinct. Their heat derivatives through order N
at zero coincide while a higher coefficient separates them. A finite
observer list does not reconstruct the trace measure.

The exact bounded checker verifies rational moments, collision limits,
partial fractions and selected polynomial hostiles; it does not replace
the analytic proof for all positive rates. Native adapters to a specified
group/subfactor trace, boundary operator or geometric cycle remain missing.
The useful common mechanism is multiplicity-preserving factorization and
response, not an equivalence between all Mellin receivers.
