# Theory304 independent skeptical metric review

Reviewer role: independent native-lane agent reviewing the metric theorem,
implementation, tests, and frozen receipt at baseline
`1e4646c5e02f3f5e6da64ddc0c2181cb1a5788e3`.
This reviewer did not author the metric packet and consulted no corpus
material for this review. `automatic_promotions=0`.

Verdict: PASS within the explicit rational native-model and compact-design
guards. No mathematical proof flaw or implementation mismatch was found.
This advisory review does not promote an atlas claim and is not a formal
verification of the all-size theorem.

## Reconstructed proof obligations

1. **Cancellation and the scalar producer.** Contracting by ONE removes the
   L term and uses ONE^T w_i=1. The identity

       (-a_i-a_i lambda_i/(z-lambda_i))/z = -a_i/(z-lambda_i)

   proves the displayed scalar H exactly. At a collision, the grouped
   stiffness sum remains strictly positive. Therefore every native pole
   survives the scalar reduction. Negative sample nodes avoid positive poles
   and avoid the z=0 division. Both positivity and the selected contraction
   are essential; an arbitrary entry need not expose every pole.

2. **Exactly 2m samples and coefficient uniqueness.** For reduced proper
   fractions P_i/Q_i with degrees k_i<=m, the cross difference has degree
   at most k_1+k_2-1<=2m-1. Agreement at 2m distinct regular nodes forces it
   to vanish. At the true degree, any solution of the interpolation linear
   equations satisfies P Q_true=P_true Q, even before assuming the candidate
   denominator is nonzero at samples. Coprimality forces Q_true to divide
   Q. Equal degrees and monicity then force Q=Q_true and P=P_true. Thus
   neither a spurious lower-degree solution nor a nonunique true-degree
   solution is being silently assumed away.

3. **Matrix reconstruction and signs.** Multiplication of R-zI by the reduced
   common denominator gives a polynomial matrix N of degree at most k. Since
   k+1<=2m for every 1<=k<=m, interpolation at k+1 samples is valid, including
   m=k=1. The leading coefficient is -D, and the pole formula is
   S_lambda=-N(lambda)/Q'(lambda). The implementation checks every remaining
   matrix sample and the reconstructed complete response. The constant block
   is retained and passed to the native inverse, which checks rebuilt energy.

4. **Native inverse and collision boundaries.** The scalar stage is not a
   native certificate: positive rational poles alone do not force positive,
   normalized rank-one residues or correct codes. These properties and D
   equality are checked by the inherited inverse. A response with k<m is
   reconstructed as a response but refused as a separated addressed geometry.
   The proof comparing different native collision patterns is valid because
   scalar equality identifies the complete visible reduced denominator;
   the remaining matrix difference has degree at most k after clearing it.

5. **Finite intervention count.** Pairwise equality of poles is

       (a_i-a_j)+(a_i c_j-a_j c_i) epsilon=0.

   Its two coefficients cannot both vanish when stiffnesses are positive and
   codes are distinct. Each pair excludes at most one positive intervention.
   Hence binomial(m,2)+1 distinct interventions suffice and each uses 2m
   matrix samples. No sample-minimality claim follows or is made.

6. **Compact unequal-stiffness design.** On [l,u], positivity yields the
   derivative bound a_i c_i/(1+c_i l)^2. Reverse triangle inequality bounds
   every absolute pair gap through crossings. The minimum of those finitely
   many gaps is K-Lipschitz with K=max(M_i+M_j). A nearest grid node is at
   distance at most h/2, including at the endpoints. Thus [G,G+Kh/2] encloses
   the compact optimum. This is a valid enclosure, potentially very loose;
   it is not an exact optimizer or a guarantee of uniform conditioning.

## Independent executable controls

The supplied suite passes all 14 tests in the audited Python environment
(0.609 seconds on this review run). A separate inline review program adds:

- Three apices with stiffnesses (2,3,21/5), codes (1,2,3), positions (0,1,-1),
  and heights (1/4,1/6,5/42). The interventions 1,11/9,2 produce three
  different pair collisions; intervention 3 separates. Extracted degrees
  are exactly (2,2,2,3). Six nonuniform negative sample nodes per intervention
  give 24 matrix samples for that ordered schedule, and the final geometry
  is recovered exactly. This realizes all three collision slots for this
  schedule; it does not establish an adaptive or global lower bound.
- At each intervention the reconstructed response equals the independently
  forwarded response at unsampled frequencies -2/5,-37,0. This checks D and
  residue extraction, not merely the scalar contraction.
- Zero scalar response, zero intervention, zero code, zero stiffness, zero
  lower design endpoint, and zero grid count are rejected.
- A one-pole packet with D=S=diag(-1,0), lambda=1 has H=1/(z-1). Its positive
  simple pole is correctly extracted as an interpolation certificate, while
  native recovery rejects its negative total residue. No geometry authority
  is granted by the pole stage.
- For three unequal stiffnesses on [1/10,4], a one-subinterval design grid
  reports exactly two evaluated probes and the interval
  [15/22,26707/1144]. At 101 independent rational validation nodes, every
  actual gap lies below the stated upper bound. The analytic Lipschitz
  proof, not this finite validation, is the authority for all points.
- Recomputed `receipt()` equals the complete frozen `theory304-metric.json`.

The first attempted wrong-sign-residue control used D=diag(1,0), S=diag(-1,0).
That introduces an extra scalar zero pole: H=(2-z)/(z(z-1)). The m=1 receiver
correctly rejected it before native positivity checking. Setting D=-diag(1,0)
preserves scalar cancellation and isolates the intended wrong-sign control.
This was a review-fixture correction, not a change to the implementation.

## Scope and remaining debt

The sample theorem identifies the unique compatible response in the given
native rational class; it cannot authenticate an unrestricted apparatus.
The documented alias has zero scalar contraction and vanishes at all sample
nodes, so it is a genuine hostile control outside the degree/simple-pole
class. The positivity, exact-rational, known-incidence, known-code, and
separated-probe guards must remain attached to any published constructor.
Noisy root certification, unknown incidence, sample optimality, global
unequal-stiffness probe optimization, and apparatus provenance remain open.
No requested repair is outstanding from this bounded review.

The reviewed paths and SHA-256 values are frozen in the companion JSON.
