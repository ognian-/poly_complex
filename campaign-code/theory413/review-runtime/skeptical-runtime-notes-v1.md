# Theory413 independent runtime review

The four mathematical constructions are scoped detached interfaces. The review
uses fresh requests and independent computations, not the author's assertion of
self-test success. The first coupling wrapper needs the lexical correction
recorded in `coupling-parser-gap-v1.json` before publication. That correction
changes the admissible input syntax, not the finite maximal-coupling theorem.

For the fixed coefficient vector, write n for the padded input width, S for the
integer weighted sum, and N=n+max(1,bitlength(S >> n)). Reading each of n columns
maintains the carry quotient of the already-read partial sum. Carry-tail steps
then emit the remaining bits, including a terminal zero column when appropriate.
All nonterminal steps move right; the final step is stationary. Consequently the
seven recorder rule counts are (N,N,1,N,N,N+1,N), with total 6N+2. The fresh
review compares 1,360 small finite executions, including zero and maximal
coefficients, against integer arithmetic and these counts. The written invariant
supplies the all-finite-length argument; finite enumeration alone does not.
The public service remains bounded to eight coefficients in 0..15 and 1,024-bit
operands. Neither its Python implementation nor this count supplies physical
clock realization or unrestricted weighted-DAG memory complexity.

For finite rational probability vectors p,q, every joint law obeys
J_ii <= min(p_i,q_i). Let a_i=min(p_i,q_i), d=1-sum(a). If d>0, the matrix
J_ij=delta_ij*a_i+(p_i-a_i)(q_j-a_j)/d has both required marginals and
nonnegative entries. Its residual diagonal is zero since at least one factor
vanishes for each i. Thus its diagonal mass attains the universal upper bound.
For d=0 use the diagonal law. The review checks both branches using new inputs.
This constructs a law, with no assertion that a random source or shared infinite
tape was built. The original permissive Fraction parser admits scientific
notation; a seven-character rational can expand to a 33,220-bit integer. The
successful zero-exponent control demonstrates why lexical rejection must happen
before conversion, even for a probability vector whose mathematical values are
zero and one. The extreme resource-exhaustion input was not run.

For XY=z^r-s^m over the complex numbers, analytic continuation cyclically
permutes the r roots by m places. On the augmentation lattice with basis
e_j-e_(r-1), the negative pairing has entries -(delta_ij+1). The action has
gcd(r,m) orbits, order r/gcd(r,m), fixed rank gcd(r,m)-1, and characteristic
polynomial (q^(r/gcd(r,m))-1)^gcd(r,m)/(q-1). A new r=10,m=4 instance is checked
using matrix powers and independently reconstructed power traces; the full
winding m=10 becomes the identity. Wrong characteristic and noninteger rank
inputs reject. The service accepts the literal normal form only. An arbitrary
family, analytic coordinate change, unit nonvanishing, global NS projection or
marked cover remains a separate mathematical obligation.

For the original-clock selected normalizer, the primary proof bounds the Taylor
remainder of F(1/z) using the positive Bell-polynomial moments of the exponential
Y variable. This does not use nonexistent positive moments of the heavy-tailed
original X. The inverse-contour formula then removes the first three signed
power contributions with a finite tail bound. The implemented p=2 evaluator
retains its rational domain, finite cutoff, quadrature precision and positivity
refusal. A fresh u=1/48,a=1 request yields a certified ball containing the closed
identity 1-exp(-u*Psi(1)). That comparison avoids the inverse contour, although
its certified closed kernel uses the same pinned Psi implementation. Separate
60-digit real expectation quadrature agrees; this latter numerical check is
corroboration, not an interval certificate or the generic a proof.

Every one of the 64 primary traces is checked against its frozen prestate,
request and result pins, content hashes, budget, type and terminal class. They
represent 32 conditioned states, with 16 actual checker calls per policy and
four executed operational families. Four benchmark labels are unexecuted
sentinels. Exact service-ID/schema matching has no learned ranking or semantic
intent inference. Temporal masks hide all current contracts; family masks hide
one operational family, not its entire historical ancestry. The two policies
have equal per-case budgets, matching outputs and independently reconstructed
literal scan work. Useful partials requested their missing native continuation
in the prestate. Companion traces and output receipts cannot be counted as
independent mathematical examples. Training ESS is zero and the RL and
return-conditioning gates remain closed.

The primary packet's four actual native API executions are independently
inspected. Two fresh reviewer calls use a new rational Euler request with a
two-callback budget and a wrong source-sort control. Across primary and reviewer
there are eight callbacks in six invocations, all belonging to one inherited
Euler family. No new native port, rule or service composition is supplied.

Version2 of the primary proposed record corrects six inherited metadata fields,
including the explicit independent-review-required flag; no arithmetic changes.
The original v1 bytes and their qualification remain evidence. The primary
current-producer summary also says entropy contraction; the operative analytic
result is differential-entropy convergence under uniform-integrability and tail
hypotheses. No monotone contraction is inferred. Completed mixed-kernel points,
local NS inertia and fixed-curve comparisons are inputs; global marked
monodromy, larger function modules, higher original cochain comparisons and
native geometric or physical realization remain open.

The parser issue is now resolved by the root's append-only
`root/law_coupling_v2.py`, selected through the reviewed dependency manifest and
entry wrapper. Eight lexical hostile inputs reject before Fraction, confirmed
by replacing Fraction with a trap in the independent check. Three new positive
laws include an unreduced rational input and retain maximality. Eight affected
coupling-policy executions reproduce their historical mathematical outputs and
terminal classes; two actual backend calls independently exercise the repaired
contract. Only the repaired service is proposed for admission. The original
64-trace trajectory set remains historical evidence, with the eight new repair
calls separately counted and no claim of new execution for unchanged families.
