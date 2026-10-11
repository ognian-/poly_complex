# A finite-bit law contract and an original-versus-changed metric comparison

Theory377 advisory. The inherited changed cusp Gamma/Poisson realization is
an input. Uniform/Poisson/Gamma primitives are ideal random objects until the
following output, error and cost choices are supplied; no native operation
is installed by this written contract.

## A fixed-bit discrete output cannot approximate a continuous law in TV

Every algorithm returning an ordinary finite binary string has countable
output support, even if its running time is an almost surely finite random
integer. Both the original clock and changed cusp law have densities.
Therefore the TV distance between either continuous physical law and the
algorithm's rational numerical output is exactly 1. An ideal real-valued
sampler must instead expose a lazy infinite bitstream/name, or the receiver
must compare the rounded pushforward law or bounded continuous observers.
This is a rigorous interface obstruction, not a failure of the ideal sampler.

Here is a concrete honest finite-bit contract. Fix R>0, m>=1, mesh d=R/m,
and Q(x)=d*min(m,floor(x/d)). Let pi_j=P(Q(X)=jd), j=0,...,m.
Evaluate each cumulative boundary F(jd) with absolute error at most eta,
clip the computed sequence to [0,1] and monotonize by running maxima.
Because the true CDF is monotone, running maxima preserve error eta.
Set endpoint values exactly 0 and 1 (the final category includes the tail).
Replace the resulting monotone cumulative values by their lower dyadic
roundings to b bits, keeping the last endpoint exactly one. Draw a uniform
b-bit integer and invert this finite cumulative table by binary search.

Each true cumulative boundary differs from its dyadic version by at most
eta+2^-b. The sum of the m+1 mass errors is at most 2m(eta+2^-b), hence

 TV(output, Q_*P) <= m(eta+2^-b).                         (1)

For every |f|<=1 that is L-Lipschitz,

 |E f(output)-E f(X)|
 <= 2m(eta+2^-b)+L*d+2P(X>=R).                           (2)

The last term follows by coupling X and Q(X); no finite first moment is
needed. For any 0<q<1/2, the inherited changed-law q moment gives
P(X>=R)<=M_q/R^q. An explicit positive bound avoids a tail integration:

 M_q <= B^-q Gamma(A+q)/Gamma(A)
       +u Gamma(q) integral_(0,B] (b^-q-B^-q)U(db).       (3)

Indeed (G+sum Y_i)^q<=G^q+sum Y_i^q, and integrate y^q against the
finite Poisson Levy density u integral(e^-by-e^-By)U(db)/y.
The low term in integral b^-q U(db) equals
(c^2)^q epsilon^(1-2q)/[2(1-2q)], with c^2=3/4; atomic terms are explicit.
The singularity at q=1/2 is real. Formula (3) supplies a computable R.
The draw uses exactly b fair bits and O(log(m+1)) table comparisons;
precomputation uses m CDF calls at precision eta. This is a cost in stated
CDF-oracle calls, not an unproved polynomial bit-complexity bound for them.

## Effective changed-law CDF without a growing-dimensional simplex

The changed law is G+compoundPoisson(Lambda,h). For each requested x and
K choose P(N>K)<=eta/4 with the inherited explicit Chernoff bound.
Let G_A(x) be the gamma CDF and H the jump law. Then
F(x)=exp(-Lambda) sum_n Lambda^n/n! (G_A*H^*n)(x).
All terms lie in [0,1], so the Poisson truncation costs at most eta/4.
For each retained n use the recursion
F_0(x)=G_A(x), F_(n+1)(x)=integral_0^x F_n(x-y)h(y)dy.
Here h is bounded and Lipschitz with the inherited explicit H0,H1.
Each F_n is monotone between0 and1. On mesh d, lower/upper rectangles
for F_n and interval bounds for h give rigorous enclosing sums. The
oscillation contribution from F_n telescopes to at most H0*d, while
that from h is at most H1*x*d. A propagated uniform error e_n adds at
most e_n since H has mass <=1 on [0,x]. Thus at recursion depth K a
uniform mesh satisfying K(H0+H1*x)d<=eta/4 controls these errors.
Gamma CDF calls and h interval evaluations each receive a separate eta
budget. The gamma CDF is effectively enclosed by integrating its positive
density, isolating the explicit x^A singular factor at zero; h uses the
positive integral in rates, avoiding subtraction at y=0. For this finite
positive-atom plus polynomial-low measure all constants and integrands
are computable. This proves termination of a validated scheme, but its
practical operation count can be very large (Lambda and H0 depend on B).
A practical outward implementation is still a separate deliverable.
The density/score inherited Poisson remainder bounds do not themselves
turn a floating quadrature routine into this certified CDF oracle.

## Coupling the original and changed clocks without claiming equality

Let v(t)=c^2/t^2, c^2=3/4, and let the original Thorin shape measure be
mu(dt)=exp(-t)dt/2 on (0,infinity). The changed law uses dt/2 below
epsilon, exp(-t)dt/2 on each middle interval [t_j,t_(j+1)) mapped to
v_j=c^2/(t_j*t_(j+1)), and discards t>=T. Couple by the SAME gamma
random measure of shape u mu on (0,T), with scale v(t) on the original
side and scale v(t) below epsilon or v_j on the changed side. Add the
independent original tail and the independent low extra measure
(1-exp(-t))dt/2 only to their respective sides. This constructs both
literal laws and preserves the retained rate/history choices.

For 0<p<1 the Poisson construction of the gamma random measure and
|sum z_i|^p<=sum|z_i|^p give the explicit new bound

 E|X_original-X_plus|^p <= u Gamma(p) [
   1/2 sum_j integral_(t_j)^(t_(j+1)) exp(-t)|v(t)-v_j|^p dt
  +1/2 integral_T^infinity exp(-t)v(t)^p dt
  +1/2 integral_0^epsilon(1-exp(-t))v(t)^p dt ].           (4)

The right side is finite for ALL0<p<1. Although each marginal has infinite
p-th moment when p>=1/2, their identical low-rate component is coupled
exactly and cancels in the difference. No subtraction of two infinite
values is used: both random sums are finite almost surely and their
difference is the explicitly constructed residual. The last term is at most
(c^2)^p epsilon^(2-2p)/[2(2-2p)] using 1-exp(-t)<=t;
the tail is at most (c^2)^p exp(-T)T^-2p/2. The middle term has finitely
many ordinary compact integrals, with the absolute-value cusp explicitly
split at sqrt(t_j*t_(j+1)). Every p-Hölder observer with constant C
therefore has expectation error at most C times the right side of (4).
This is a true ORIGINAL-versus-CHANGED comparison, whereas the old Poisson
truncation only compared two changed laws. It is a transport cost for
metric |x-y|^p, not TV, equality, entropy or Mellin continuation. Replacing
the density by its finite-bit output adds the separate errors (1),(2).

The original low e^-t correction, discarded tail and every middle interval
are explicit terms of (4). Setting their error to zero would be false.
For example the original Thorin total mass is1/2, while the changed mass
is (epsilon+exp(-epsilon)-exp(-T))/2; their difference is nonzero, so their
large-Laplace logarithmic slopes differ. Neither chart permutations nor
changing the reference Gamma rate B alters this intrinsic obstruction.
