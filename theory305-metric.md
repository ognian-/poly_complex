# Theory305 — noisy samples produce certified pole and geometry boxes

Main-agent proof draft, pending independent review. The known addressed
triangle model is unchanged from Theory304. This closes a bounded missing
producer: input pole boxes are no longer assumed. It does NOT authenticate
an unrestricted apparatus or prove that arbitrary noisy data have a native
realization. Every returned geometric enclosure is conditional on at least
one native response consistent with the certified measurement intervals.

Let m be the supplied number of addressed apices, epsilon>0 the intervention,
and c_i distinct positive codes. Take2m distinct negative frequencies z_j.
Each response entry is within an exact rational error gamma_j of its supplied
center. For the scalar H=(1^t R1-2z)/z, the induced absolute error is at most
4 gamma_j/|z_j|. Positive native stiffness prevents scalar pole cancellation.
At a separated intervention the native H=P/Q has Q monic of degree m and
degree P<m. No roots or residues are included in the input.

## Certified rational-interpolation family

Write the interpolation equations as A(h)x=b(h), with x the m numerator
and m nonleading denominator coefficients. At the measured scalar centers
let A0 be invertible and x0=A0^-1 b0. Entrywise error bounds give
|Delta A|<=E and |Delta b|<=f. Put M=|A0^-1|E. If its maximum row sum is<1,
the nonnegative Neumann series yields the rigorous coefficient radius

    r=(I-M)^-1 |A0^-1| (f+E|x0|).                       (1)

Indeed |x-x0|<=|A0^-1|(f+E|x0|)+M|x-x0|; the same norm bound proves every
A in the interval family invertible. Thus (1) encloses all coefficient
solutions. There is no empirical conditioning threshold or floating rounding.
Failure of this sufficient contraction bound is an unresolved enclosure,
not proof that the physical system lacks a solution.

## Root boxes derived from samples

Isolate the real roots of the exact central Q0 over Q. Expand rational
brackets until interval evaluation of Q at each pair of endpoints has
strict opposite signs. Require m disjoint positive brackets. For EVERY
polynomial in the coefficient box, the intermediate value theorem gives
one root in each bracket. Degree m implies these are all its roots, each
simple. Interval evaluation of Q' must avoid zero on every bracket before
residue division is allowed. All operations are exact rational interval
operations; central roots are seeds for certified brackets, not ground truth.

This produces a genuine sample-to-pole certificate. If uncertainty prevents
disjoint signs or derivative separation, the service refuses certification.
The finite implementation handles m<=4 and bounded bracket expansion;
its failure is explicitly budget/guard-scoped.

## Matrix residues and metric recovery

The matrix polynomial N(z)=Q(z)(R(z)-zI) has degree at most m. Evaluate its
sample intervals at m+1 nodes and apply the fixed rational Vandermonde inverse
entrywise. This encloses every coefficient of every compatible native N.
At every remaining sample node, the interval residual
N(z_j)-Q(z_j)(R_j-z_j I) must contain zero entrywise. This necessary check
rejects a response altered only at an otherwise unused matrix node. The
independent review found that the first implementation omitted this check:
its universal-conditional enclosure remained sound, but could accept that
inconsistent input. The current implementation and hostile test close this
gap without claiming native existence.
For a certified pole interval lambda, evaluate

    a=-P(lambda)/Q'(lambda),   S=-N(lambda)/Q'(lambda).

Require positive a and positive total residue. The code interval
(a/lambda-1)/epsilon must contain exactly one supplied c_i, and these unique
addresses must form a bijection. Then

    h=1/(2a),       p=(S01+S11)/(sum_ab S_ab)

gives the requested metric-coordinate boxes. The leading coefficient of N
encloses -D. Native rank-one and constant-energy identities supply additional
necessary compatibility checks; excluding zero in one of their residual
boxes rejects that input under the native contract. Conversely, containing
zero does NOT prove simultaneous native realization. Correlations lost by
interval arithmetic only widen bounds; they do not create existence authority.

## Experiments and limits

The native two-apex fixture has heights1/4,1/6 and positions1/3,2/3. Its
stiffnesses2,3 collide at epsilon1. At epsilon2,3,4, certified sample errors
1/10^12 enclose the actual geometry even when each measured matrix center
is perturbed away from the true response. Exact-data compatibility, collision,
large uncertainty, duplicate addresses, missing samples, floating input and
constant-energy corruption are tested. Three supplied probes are compared
by their largest certified position width. That selects the best of THIS
finite experiment list, not a globally optimal noise-aware design.

An initial development check reparsed a long internally generated rational
width through the300-character untrusted-input guard. It failed the guard;
the comparison now keeps the exact internal rational instead. No mathematical
conclusion depended on that serialization failure.

Theory304's unrestricted rational alias still defeats model authentication.
The native model, physical intervention and measurement-error guarantees are
external premises. The new contribution is a verified producer of pole,
residue and geometry boxes FROM those measurements, instead of a conditional
consumer of already supplied spectral boxes. General analytic inverse
problems, learned design and unknown incidence remain open.

Automatic promotions remain zero; independent review is pending.
