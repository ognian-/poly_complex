# Whole-clock reset rate and an original-system fixed-algebra obstruction

Theory377 advisory. We use the sharp all-s whole-joint BASE reset
b(s)=beta(exp(-s))*k_s(1/2,1/2,1/2,1/2), established in Theory376,
on exactly L(F570) tensor L-infinity(T4), flat unit-period metric I4 and
scalar trace expectation E. Let nu(ds)=k(s)ds/s be the ORIGINAL Levy
measure, with k(s)=1/2 integral exp(-t-4st^2/3)dt.

## Full Levy extraction improves the interval reset certificate

Define the exact finite positive rate

 alpha_R=integral_0^infinity b(s)nu(ds).                     (1)

At s down to zero, Gaussian periodization bounds the toral antipodal
heat density by C*s^-2*exp(-c/s), and beta<=1. With k<=1/2 this is
integrable against ds/s. At infinity, b<=1 and nu has finite mass by
the Levy condition (also k(s)=O(s^-1/2)). Positivity is strict.
Since P_s=b(s)E+(1-b(s))R_s with R_s normal UCP trace-preserving,

 Psi(L)=alpha_R(Id-E)+ integral_(0,infinity)(1-b(s))(Id-R_s)nu(ds). (2)

The second expression is first interpreted on the inherited spectral/core
and by cutoff integrals. The two terms commute with E, and the cutoff
remaining semigroups are normal Markov. Their strong L2 limit provides
the nonnegative selfadjoint Markov remainder; equivalently its spectral
symbol is Psi(lambda)-alpha_R on the E-centered joint basis and0 on E.
Positivity follows from (2), not from blindly subtracting a constant from
a Bernstein function. Thus the original whole semigroup factors through
the scalar reset semigroup exp[-u alpha_R(Id-E)]. By entropy convexity
and data processing, for every ancilla and its SAME marginal reference,

 D((Id tensor Q_u)rho || rho_ancilla tensor1)
 <= exp(-u alpha_R) D(rho || rho_ancilla tensor1).           (3)

This works in extended values. It extracts the entire Levy measure,
instead of the previously chosen finite s interval. The rate is an
explicit legitimate lower bound, not the optimal complete entropy rate.

One can also recover alpha_R as lim_(u down to0) a_u/u, where a_u is the
sharp semigroup scalar CP reset. To justify this use the generator limit
for a bounded continuous function b vanishing faster than linearly at0;
cut off at epsilon and R, use the Levy small-time convergence on that
compact annulus, then dominate both omitted tails by the stated small-s
and large-s estimates. This is a standard subordinator generator argument;
if a full proof of the uniform remainder bound is unavailable, (1)--(3)
remain independently proved and the derivative characterization is a
candidate only. We DO NOT use this optional derivative assertion to
label (1) the optimal generator extraction.

## A necessary upper bound from an actual marked character

For a declared free generator g, H=(u_g+u_g*)/2 is a bounded centered
selfadjoint eigenoperator of the base generator with eigenvalue1 and
of Psi(L) with eigenvalue Psi(1). For |epsilon|<1, rho=1+epsilon H
is faithful and its scalar relative entropy has expansion
D(rho||1)=epsilon^2*tau(H^2)/2+O(epsilon^3), while
I(rho)=epsilon^2*Psi(1)*tau(H^2)+O(epsilon^3).
Consequently any complete modified entropy-production constant in the
normalization I>=alpha D must obey

 alpha_opt <= 2Psi(1).                                   (4)

This is an actual accessible tangent, not a free choice of a fixed-corner
weight ratio. Equations (3),(4) give the honest interval
alpha_R<=alpha_opt<=2Psi(1). The fixed-B conditional expectation and
originalE81 receiver have different zero modes and cannot inherit it
without their own diagrams. A CP-reset optimum alone never closes this gap.

## The changed unbounded entangled family cannot embed as original system

The Theory376 direct-sum receiver has fixed algebra containing the linearly
independent central projections p_j, j>=1. The original81 system receiver
has its stipulated finite-dimensional fixed range E81 (dimension81).
Suppose J were an injective linear map of the WHOLE changed system into
that original system, intertwining heat at all times. Each J(p_j) is fixed
by the original heat, hence lies in the81-dimensional fixed range. Injectivity
preserves linear independence; applying this to82 projections is impossible.
No positivity assumption is needed for this linear obstruction. In particular
there is no faithful unital *map with this full heat-intertwining property.

This rejects one precise route for transporting the changed entangled
endpoint proof. It does NOT reject a state-dependent noninjective channel,
a correspondence, a restricted finite block subsystem, or a declared
ancilla carrying the block labels. If arbitrary ancilla absorbs ell-infinity,
the target fixed algebra is enlarged and the argument no longer applies.
An actual ancillary map must still realize each rate Psi(exp(j)), preserve
the reference and identify the original generator on the chosen images.
The changed direct-sum entropy equality remains valid as an input; it is
not re-run as evidence for a missing original-system map.
