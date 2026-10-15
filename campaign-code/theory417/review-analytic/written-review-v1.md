# Independent analytic review of Theory417

This is a skeptical advisory review, with no atlas mutation or automatic promotion.
All 25 analytic test records were inspected by receiver family and retained-debt
binding. The decisive new issue is an inherited NPT normalization error. The
remaining reviewed claims are supported at their stated bounds, with the
qualifications below. The integrating agent remains the sole adjudicator.

## Required NPT correction

The actual pre-Theory411 corner masses are 1261/3000 and 1739/3000, whose sum
is one. They differ from the fixed reference/reset weights 2/5 and 3/5. The
Theory411 population construction used the factors

    1 + (1/10000)/(2/5) = 4001/4000,
    1 - (1/10000)/(3/5) = 5999/6000.

Consequently its total trace becomes s = 7200061/7200000. Subsequent Cayley
rotations and trace-zero directions retain this excess. The exact failure is
preserved in `independent-quantum-diagnostic-v1.log`; the source boundary is
reconstructed in `trace-origin-receipt-v1.json`. It is not a rounding issue.

The raw positive matrices are well defined, but the raw displayed quotient is
not the quotient of a normalized state relative to the stated trace-one
reference. If E = Tr A(log A - log sigma), P = Tr L(A)(log A - log sigma), and
Tr A = s, then for the normalized state A/s,

    E_normalized = E/s - log(s),
    P_normalized = P/s,
    quotient_normalized = P / (E - s log(s)).

Here L is the same linear pinching/reset generator and Tr L(A)=0. Normalization
does not change the reference or clock. Divide each recorded direction by s
as well: the entire normalized path is then explicitly reconstructible from
the old exact matrices and rational directions. Positive scalar normalization
preserves strict positivity and NPT. Direct block logarithms, exact traces,
and actual partial-transpose determinants were independently checked.

The retained endpoints, with certified outward intervals in the JSON receipts,
are approximately:

| Endpoint | Normalized quotient |
| --- | --- |
| Before selected Theory414 population step | 2.62049774682577696122 |
| After selected Theory414 step | 2.62049726487111155716 |
| Theory415 step 1e-8 | 2.62048289569825551762 |
| Theory416 step 1e-7 / before Theory417 | 2.62035358756977380114 |
| Theory417 step 1 | 2.62020997435173741796 |
| Theory417 step 2 | 2.62006642512958016720 |
| Theory417 step 3 | 2.61992293981622047183 |

Every consecutive difference is strictly positive. This preserves the selected
fixed-direction descent claims after correction. The originally quoted final
2.619625010778789352... belongs to the unnormalized functional. Original
raw-objective gradients need not be gradients of the normalized objective.
Do not transfer the full normalized-gradient claim: recomputation of that
gradient remains a successor obligation, together with stationarity and global
optimality. This bounded repair checks selected retained Theory414--417
endpoints, not all historical trial points or all Theory411--413 derivatives.

## Whole-interval heat and same-time intertwiners

The original B81 was independently loaded as a rational matrix. An alternative
Bernstein reconstruction directly expands each scalar monomial t^k into degree
40 Bernstein weights on [1/10,1/5], at 192-bit ball precision. The rigorous
remainder uses the independently computed infinity norm of 12I-B; it does not
require replaying the inherited variational 0<=B<=12I argument. Every lower
Bernstein coefficient exceeds that norm remainder. Hence every entry is
positive throughout the whole interval. For t>=1/10, setting
n=floor(10t)-1 and s=t-n/10 gives s in [1/10,1/5), including integer endpoints;
the positive semigroup factors prove the claimed unbounded-time extension.
This does not supply positivity at time zero or a sharp onset.

The original 40/41 head was independently reconstructed from a Perron
eigenvector of its exact two-by-two matrix. Detailed balance was checked. A
good-prime reduction supplies a second proof that the two monic characteristic
polynomials have characteristic-zero gcd x: the modular gcd is x, so reduction
can only have enlarged the common degree, while exact nullvectors force x.
Modular ranks 80 and exact nullvectors also prove the exact ranks 80. The
denominators are units at the selected prime. Both self-adjoint/reversible
operators are diagonalizable. Their only common eigenspace value is zero,
so an intertwiner has rank at most one; unitality gives the indicated state
reset. Time rescaling and changed generators remain separate questions.

## Normal ancillary entropy and the exact primary theorem

The primary PDF https://arxiv.org/pdf/1805.02050v1 was opened and checked, including
the version line, Example3.6 and Theorem4.1(ii),(iv), printed pages11--12.
The theorem is for normal positive functionals on general von Neumann algebras,
operator-convex f, and normal unital positive Schwarz maps. The specialization
f(t)=t log t is Araki relative entropy. No finite dimension or hyperfinite
ancilla is required. The source theorem is not maximal f-divergence.

Write T_tau=epsilon Pi+(1-epsilon)R. The inherited normal CP floor makes R
normal UCP and nu-preserving. Its spatial tensor extension by id_N is normal
UCP for arbitrary von Neumann N. For sigma=nu tensor rho_N, the reset maps rho
to sigma and the residual fixes sigma. Joint convexity and data processing
then give the factor1-epsilon, and iteration plus the leftover-time contraction
gives the stated floor(t/tau) bound. These steps are a receiver-local proof,
not merely a finite-ancilla approximation. The service conservatively admits
normal states with finite entropy; arbitrary singular states and instantaneous
entropy-production/domain claims are not supplied.

## Mellin kernel, tails, and public service

From P(a,z)=z^a/Gamma(a) times the integral from0 to1 of
s^(a-1) exp(-zs), the positive Gamma representation of z^-b gives the double
integral for z^-(a+b)P(a,z). Tonelli and r=s+t give exactly the stated kernel.
For r<=1 the beta identity gives r^(a+b-1)/Gamma(a+b). For r>=1, integer
b=1,2,3 gives the finite polynomial in the packet; coefficient signs are
retained. The bound h(r)<=r^(b-1)/a is valid because 0<=s<=1<=r.

The original-law representation has
Psi(r)=0.5log(beta r)+EulerGamma+delta(r), with
0<=delta(r)<=1/(beta r), using E Exp(1)^2=2. Thus
0<=K r^-m-L_u(r)<=K u/beta r^(-m-1). The reported tail-error integral and
near-zero bound follow, and the leading tail converges exactly when m>b.
Since h has positive leading coefficient1/a and L_u(r)~K r^-m, the boundary
and beyond diverge. The normalizer must be for the same law.

Fresh strict public calls at shape1 and (u,b)=(5,1),(7,2),(9,3), error1/1000,
all returned positive outward enclosures. All three equality-boundary requests
and a noninteger offset rejected. This verifies the current three-offset
callable, not arbitrary offset or precision. The original source's stable law
has not been substituted for the Thorin receiver.

## Noninteger Gamma--GEM and source-law guard

Monotonic Gamma-CDF bisection gives a quantile bracket containing every uniform
extension of the supplied G prefix. The independent named transforms have the
advertised laws only under the external independent fair infinite-bit premise.
V=1-U^(1/alpha), X=-log W, and the finite stick recursion are correctly
enclosed. Fresh changed alpha7/4 and selection shape5/4 passed; extending every
prefix by eight bits gave a nested finite-Zn enclosure. A boundary prefix and
a deterministic-prefix-implies-iid receiver rejected.

A finite allocator output cannot itself furnish indefinitely refining
independent real names. Its conditionally fresh bits require a predictable fair
repeated request policy to feed this interface. Unbounded beta/X^2 marks prevent
using residual stick mass alone as a bound on Z-Zn. The packet keeps these debts.

## Observer, cover, W1, projective boundary, and AF

For the observer, the score bounds and the derivatives of log(1+A) give the
common Hessian envelope ((|log y|+1)^2+2)h. On y<1 its polynomial is
3+11l+7l^2+3l^3; integrating with24y^(1/2) gives3152/9. On y>=1, h<=2y^-3/2,
and (log y+1)^2+2<=2y+4 gives288. The sum is5744/9<640.
The four-input/four-output row-sum estimate is16*N*640*r, yielding a strict
contraction at r=1/250000000 for N=16623. The certified local inverse and
residual error estimate follow. The forward-code comment stating1e-11 is
stale: its actual tail bounds remain valid for the changed1e-10 inputs and
the certified radius, since k>=1.99 and the parameter prefactors remain bounded.
This comment does not invalidate the numerical assertion but should not be used
as a claim that only the old box was evaluated.

The Eplus target equation was independently checked after substituting the
actual U and V, together with w^2=1-4U and the rational inverse. The two branch
points are simple; the pole at infinity is even. A cut arc must encode the
actual double-cover character by its winding, rather than being an arbitrary
slit. Poincare--Lefschetz duality represents that character by such a relative
arc; disjoint handle cycles then have trivial character. The two sheet lifts
give the declared symplectic basis. The resulting two eigensublattices have
cup2J, zero cross pairing, and Smith1,1,2,2, independently recomputed. This is
an existence/declaration of a cut marking; it provides no comparison to the
original Work2, NS18,134,312 marking.

The absolute W1 map was independently rebuilt by tensor products of the
one-variable derivative complexes over F3[t^3], using kernels modulo boundaries
instead of the original hand-selected cohomology bases. It gives cohomology
(4,7,3)->(9,18,9) and induced ranks(3,3,0). The t direction survives, de maps to
zero, and degree-two image vanishes. Positive-length FdV and V identities retain
the coefficient d[t] term; the odd-prime dlog[-1] term vanishes. Those printed
identities are constraints, not an executed full higher-length quotient.

The projective valuation strata were reconstructed with their probabilities:
sum_{r>n}2^-r=2^-n, and the r=n and r<n terms give exactly the displayed
compression formula. Its recurrence proves all forward powers; changed exact
powers5,17,64 and rank-three inverse defect pass. The full source group and
Ando commuting strict-pair hypothesis remain unavailable.

In all nine AF phases the same actual retained/discarded prefix pairs have
the same endpoint and grade. A fresh coherence strength sqrt(wi*wj)/3 gives
determinant8wi*wj/9 and positive relative entropy loss, independently checked.
The grade expectation fixes the coherence; q/q-perp pinching removes it.
Recording both corners and their masses therefore still loses information.
The conditional entropy chain identity applies to this finite pinching because
the reference is block diagonal. It does not produce an original whole-to-corner
unital expectation or physical-clock map.

## Scope and authority

The explicit family table in `coverage-v1.json` covers all25 proposed records.
The physical quadratic-y, principal-function, metric and normalized-source
compiler results are peer inputs, not independently reproved in this analytic
review. Their inclusion in a combined record cannot transfer authority to a
different receiver. Every full parent remains open. The only correction required
for the independently reviewed conclusions is the NPT normalization/gradient
qualification; the minor observer comment discrepancy is nonblocking.

No Lean proof, native grammar admission, automatic promotion, or new parent
closure is asserted. The source input digests, independent scripts, request
outputs, original failure, corrected receipts and review seal form the evidence
boundary. Estimated substantive effort is reported separately from reading,
administration and tool waiting; no duplicate family bindings are counted as
independent experiments.
