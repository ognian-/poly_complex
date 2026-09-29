# Theory317 — weight geometry controls tracial spectra and uniform repair

Let Q be the actual 64-coordinate real octonionic law Laplacian of Theory315,
with eigenvalues/multiplicities (0,14),(8,1),(20,7),(24,35),(36,7). This is a
necessary inherited tensor, not a newly counted spectral computation. On the
central module over L-infinity((0,t),C), t>0, let Q_w(u)=w(u)^2 Q for a bounded
nonnegative measurable scalar w. Coefficients preserve the real form when
nonlinear octonionic multiplication is used. Matrix trace is unnormalized;
the base trace is Lebesgue integration. Q_w is a weighted *law observer*,
not a claim that w times multiplication has a bounded unit.

## 1. Pushforward measure is the missing global coordinate

Functional calculus on this explicit multiplication operator gives

    N_w(lambda)=14t + sum_(c,m) m measure{u: c w(u)^2 <= lambda}, lambda>=0.

In particular N_w(0)=14t+50 measure{w=0}. Almost-everywhere positive weights
keep the kernel14t; a zero set of positive measure adds genuine kernel.
For w>0 almost everywhere, the bottom of the positive spectrum is
8 essinf(w)^2. Local eigenvalue lists alone do not determine this number.
The reduced logarithmic moment is

    t sum m log c + 100 integral_0^t log w(u) du.

For bounded positive w, determinant class is equivalent to integrability of
the negative part of log w. If the integral diverges to minus infinity, the
reduced Fuglede--Kadison determinant is zero even though there is no extra
kernel. The full determinant is always zero because of the14t kernel.

## 2. Power weights: complete exact family

For w(u)=u^a, a>0, and0<t<=1, put nu=1/(2a). Then

    N_w(lambda)=14t+sum m min(t,(lambda/c)^nu).

The small positive spectral density has exponent nu. The reduced heat is
sum m integral_0^t exp(-s c u^(2a))du, equivalently
sum m gamma(nu,s c t^(2a))/(2a (sc)^nu), using the lower incomplete gamma.
Tonelli and the change of variables in the inner gamma integral give

    Mellin(heat_reduced)(z)
      = Gamma(z) t^(1-2az)/(1-2az) sum m c^(-z),
      0<Re z<1/(2a).

Both boundaries are necessary: reduced heat tends to50t at s=0 and decays
like s^(-nu) at infinity. The logarithmic determinant of Q_w on the kernel
complement is t sum m log c +100a(t log t-t), finite for every finite a>0.
At a=0 the spectrum is discrete, the gap8 and the strip Re z>0 has no upper
bound. Do not take the a>0 formula's spectral-tail interpretation at a=0.

## 3. A second family separates determinant class from kernel and gap

Let w(u)=exp(-1/u^b), b>0. All such weights have kernel14t and positive gap0.
For sufficiently small lambda (lambda<8 exp(-2/t^b)),

    N_w(lambda)-14t = sum m (2/log(c/lambda))^(1/b).

Yet integral log w is finite exactly when b<1. In that case it is
-t^(1-b)/(1-b); for b>=1 it is minus infinity. Thus neither Betti/trace rank
nor the existence of a positive gap distinguishes this determinant transition.
The power family and this flat family share several coarse observers while
having different tails and Mellin convergence behavior. No meromorphic
continuation or unrestricted Fox-H packet is inferred from these formulas.

## 4. Uniform nonlinear repair: a necessary and sufficient weight condition

Use Theory316's pointwise estimate dist(T,G2)<=||F(T)||/2 for real T within
Frobenius distance1/2 of a supplied automorphism. A constant C satisfying

    ||dist(T,G2)||_L2 <= C ||w F(T)||_L2

for ALL bounded measurable fields in this guarded class exists if and only
if essinf w>0. Sufficiency gives C=1/(2 essinf w).

For necessity, choose fixed0<a<=1/(2sqrt8), and set T=(1+a)I on any positive-
measure E where w<epsilon, and I elsewhere. Its squared distance is
8a² measure(E); its squared weighted defect is at most
64a²(1+a)² epsilon² measure(E). Consequently any C must satisfy
C²>=1/[8(1+a)² epsilon²]. If essinf w=0 such sets exist for arbitrarily small
epsilon, contradiction. If w=0 on positive measure, one such field already
has positive distance and zero weighted defect. This is a sharp condition
for existence of a bound, not a claim that the sufficient constant is optimal.

## 5. Chart transport has its own premise

If overlap maps induce unitary operators U on endomorphisms and V on binary
law tensors, and V L_i=L_j U, then U Q_i=Q_j U. Kernel projections and all
spectral functions transport by the same conjugation. Scalar weights must
also agree under the base coordinate change, and the measure/trace must be
transported. A mere change of real trace rank, or a nonunitary Jacobian used
without transforming the metrics, does not satisfy this hypothesis.

For octonionic automorphisms g, U(D)=g D g^-1 and
V(B)(x,y)=g B(g^-1 x,g^-1 y) supply the required isometries and intertwiner.
This permits smooth G2-bundle gluing over a specified smooth base and central
measured realization once those data exist. A measurable g does not itself
provide a holomorphic coordinate transition or a differential connection.

Authority: the displayed arguments prove the stated measured-operator
families. The executable packet checks exact rational exponents and symbolic
formulas; it does not numerically prove convergence or search for a nearest
automorphism. Automatic promotions remain zero.
