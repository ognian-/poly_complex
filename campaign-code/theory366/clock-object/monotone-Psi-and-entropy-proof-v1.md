# Operational original-clock evaluation and entropy-sensitive approximation

Advisory receiver-local mathematics. The source selection and proposed moves
were frozen in `question-proposal-freeze-v1.json` before constructor coding.
The actual public Source run is separately root owned. Nothing here admits an
atlas claim or closes a broad parent automatically.

## An exact positive nonsingular exponent

Retain the original clock, for s>0,

    Psi(s) = (1/2) integral_0^infinity exp(-x) log(1+3s/(4x^2)) dx.

Write b^2=3s/4 and a(x)=(1-exp(-x))/x, with a(0)=1. Integration by
parts with primitive 1-exp(-x) gives the exact identity

    Psi(s) = integral_0^infinity h_s(x) dx,
    h_s(x)=a(x)b^2/(x^2+b^2), h_s(0)=1.

At zero the boundary term is O(x |log x|); at infinity it is O(x^-2).
Both vanish. The sign is positive because the logarithm's derivative is
-2b^2/[x(x^2+b^2)]. This derivation uses no first moment of the clock.
Also a(x)=integral_0^1 exp(-tx)dt. Both a and b^2/(x^2+b^2) are positive
and decreasing. Hence h_s is positive, continuous and decreasing, and

    0 <= integral_R^infinity h_s(x)dx <= b^2/(2R^2), R>0.

For Delta=R/N, exact endpoint sums therefore enclose the exponent:

    Delta sum_(j=1)^N h_s(j Delta)
       <= Psi(s)
       <= Delta sum_(j=0)^(N-1) h_s(j Delta) + b^2/(2R^2).

The width is at most Delta+b^2/(2R^2). This follows by telescoping the
upper minus lower sums, Delta(h_s(0)-h_s(R))<=Delta. There is no hidden
derivative constant diverging as s decreases to zero. For a requested
positive rational tolerance eta, choose R with b^2/(2R^2)<=eta/3 and
N with R/N<=eta/3; evaluate the finitely many exponentials with outward
error at most eta/3 after integration. This is a terminating effective
real evaluator for positive computable s. Psi(0)=0 is a separate exact
case, rather than dividing by b=0. Rational Taylor bounds or Sage/Arb
outward balls supply elementary endpoint certification. Ordinary floating
quadrature supplies no such proof.

The same certificate evaluates L_u(s)=exp(-u Psi(s)), the exact a=1
selection normalizer A=1-L_u(1), and the previously written variational
arguments. For u>0, Psi(1)>0 proves A>0; sufficiently fine certification
must eventually return a strictly positive lower bound. This is an actual
normalizer operand, rather than the normalization of a container cell.

The fresh primary 2609.23236 interval-cover mechanism motivates exhaustive
coverage and outward elementary evaluation. The rational-log remainder in
2609.28526 supplies an alternative elementary certification path. Neither
paper proves this clock formula; the receiver derivation above does.

## An entropy-sensitive domain on arbitrary normal von Neumann ancillas

Let T_t be the actual normal UCP joint heat on the actual graph/deck
receiver, amplified by any von Neumann ancillary algebra R. Retain its
predual Bochner continuity and its common spatial fixed expectation E_R.
For a normal input state omega put sigma=omega composed E_R. The actual
heat fixes sigma. Impose the explicit additional order premise

    omega <= M sigma, with a known finite M>=1.

This is normal-functional order, equivalently a finite max-relative entropy
bound. It does not require a trace on R, a scalar fixed algebra, a finite
ancilla, a density lower bound, or a first clock moment. Positivity and
sigma invariance imply omega composed T_t <= M sigma for every t, and
the same holds for any positive probability mixture of these states.

Use natural-log Araki relative entropy D. Standard order monotonicity in
the reference, its scaling law and D(rho||rho)=0 give

    0 <= D(rho||sigma) <= log M whenever rho <= M sigma.

The fresh primary 2607.07997v2 defines precisely this order-based
max-relative entropy, normal channel data processing and Donald's identity
on arbitrary von Neumann algebras. Its logarithms are base2; conversion to
natural logarithms is explicit here. No asymptotic exponent or smoothing
theorem from that paper is imported.

For normal states xi,eta with both dominated by M sigma and 0<=e<=1,
let rho=(1-e)xi+e eta. Donald's identity says

    (1-e)D(xi||sigma)+eD(eta||sigma)-D(rho||sigma)
       =(1-e)D(xi||rho)+eD(eta||rho).

The right side lies in [0,H_2(e)]. Indeed rho>=(1-e)xi and rho>=e eta,
so order monotonicity and scaling give D(xi||rho)<=-log(1-e) and
D(eta||rho)<=-log e. Endpoints follow by their limiting interpretation.
This proves both mixture bounds without assuming finite dimensional
matrices or manipulating a typeIII trace.

Let two probability time laws mu,nu have TV distance e, with TV equal to
half signed-measure L1. Their measure-theoretic common part lambda has
mass 1-e, and

    mu=(1-e)lambda_bar+e mu_bar,
    nu=(1-e)lambda_bar+e nu_bar.

Their normal output states are correspondingly rho=(1-e)xi+e eta and
rho_n=(1-e)xi+e zeta. All three component states are dominated by the
SAME M sigma, since they are mixtures of the actual heat orbit. The two
weighted entropy averages differ by at most e log M; each entropy differs
from its weighted average by a number in [0,H_2(e)]. Therefore

    |D(rho||sigma)-D(rho_n||sigma)| <= e log M + H_2(e).

This bound depends on the common time-law decomposition, not merely a
norm estimate between arbitrary states. For the actual GEM approximants
e<=epsilon_n from Theory365. If epsilon_n<=1/2, monotonicity on [0,1/2]
gives the fully effective error

    epsilon_n log M + H_2(epsilon_n).

For a larger bound use the universal log M, rather than incorrectly
applying binary-entropy monotonicity beyond one half. Selected time laws
use their actual TV bound min(1,2 epsilon_n/A), with a certified positive
normalizer lower bound. The state order premise is unchanged.

If the exact clock has the inherited entropy decay
D(omega composed Q_u||sigma)<=exp(-c u)D(omega||sigma), the genuine
finite GEM channel now satisfies

    D(omega composed Q_(u,n)||sigma)
       <= exp(-c u)D(omega||sigma)
          + epsilon_n log M + H_2(epsilon_n)

on this order-bounded input domain, once epsilon_n<=1/2. This transports
the exact theorem with an explicit additive error. It does not make the
finite channels a semigroup in u and does not identify the optimal c.

## Hostiles and remaining scope

The preceding Theory365 l-infinity reference pi(k)=2^(-k-1) and states
(1-1/n)delta_0+(1/n)delta_(n^2) have domination constants at least
2^(n^2+1)/n. Thus no common finite M exists. Their divergent entropy is
consistent with the new guarded bound and still rejects an unguarded
norm-to-entropy cast. A supplied M must be checked on the actual state
and actual expectation; a confidence score or finite sample does not
certify this operator order. Nonnormal states, unbounded max-relative
entropy domains, exact optimum and the original addressed poly/RDIC
realization remain separate obligations.

For numerical exponent evaluation, a missing terminal interval, an omitted
tail, a negative s, an incorrectly substituted asinh clock, a floating
midpoint without its error, and a changed deck marking are hostile inputs.
The supplied operational evaluator is a certified finite analytic
computation, not one of the three old rational arithmetic-only ports and
not a kernel-checked analytic Lean proof.
