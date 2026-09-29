# Theory316 — independent RDIC, metric and quotient review

Role: skeptical receiver-local review after the reviewer's own geometry and
source packets were frozen. Root authored the reviewed lanes. The reviewer
did not edit those proofs, executables or receipts. This packet is advisory;
`automatic_promotions=0`. Exact before/after pins are in the companion JSON.

## Verdict

The stated scoped theorems withstand this review and the independent probes
below. Two authority/normalization clarifications were requested and applied
by root before the final pins: diagonal cyclic actions over rational
coefficients, and which positive operator has the displayed determinant.
No unresolved mathematical contradiction was found. This does not promote
the results or claim exhaustive software security review.

## 1. Multiplicative folds and nonlinear repair

The all-block proof does not assume scalar blocks. The images of the source
block units are pairwise orthogonal idempotents summing to1. In the real
division algebra an idempotent c obeys c(c-1)=0, hence c=0 or1. Exactly one
survives; multiplying by each block unit eliminates the other block maps.
The remaining unital homomorphism is injective by applying it to x^-1 x,
and is therefore an automorphism by finite dimension. No forbidden
associativity is used. Fibrewise real-form maps over central L-infinity
coefficients inherit the result on a common conull set, and the selected
block is measurable. Noncentral coefficient products are outside this proof.

For the nonlinear estimate I checked the nearest-group differentiation:
for every derivation A, stationarity along g exp(tA) gives
`<g^-1 T-I,A>=0`. Left multiplication by the orthogonal automorphism g
preserves both Frobenius norms and the law-defect tensor, so the inherited
linear gap applies to exactly the correct normal component. The quadratic
term has squared norm `sum_ij |D e_i D e_j|^2=||D||^4` by real octonion norm
multiplicativity. The reverse triangle inequality then gives the claimed
`sqrt(8)d-d^2`; at d<=1/2 its coefficient is larger than2. An anchor within
1/2 guarantees this neighborhood but need not itself be nearest. The service
properly returns a distance bound, not an optimizer.

I checked the cited structural source directly: [Baez, The Octonions,
section4.1](https://math.ucr.edu/home/baez/octonions/node14.html), accessed
2026-09-29, identifies Aut(O), Der(O), and their orthogonal/skew-adjoint
realizations. The quantitative repair estimate is not imported from that
page. The finite Theory315 law spectrum was retained as a necessary input;
the full historical spectrum computation was not replayed.

Independent exact probes went beyond the producer's sign automorphism.
Conjugation by the rational unit quaternion(3/5,4/5,0,0) acts on each half
of the Cayley–Dickson model. Its quaternion matrix fixes1,i and rotates j,k
by `[[-7/25,-24/25],[24/25,-7/25]]`. The block diagonal8-by8 matrix g is
therefore a non-scalar rational octonion automorphism. The exact service
accepts `[0,g,0]`, selecting only block1. For T=(17/16)g, it gives radius
squared1/32 and defect squared289/1024, independently predicted from
`F(lambda g)=lambda(1-lambda)g mu` and `||mu||^2=64`. The mixed coisometry
`[3I/5,4I/5]` has exact tensor defect4352/125, agreeing with a direct
same-block/mixed-block unit calculation.

The real guard has a concrete falsifier, not merely a missing citation:
over complex coefficients take v=1+i e1 and a matrix D with first column v
and all others zero. Then the Hermitian squared norm of v^2 is8, whereas
the fourth power of the norm of v is4. Thus the real quadratic norm identity
cannot be reused after complexification. T=0 independently defeats the
unguarded implication from zero defect to an automorphism.

## 2. Diffuse spectra, Mellin and weighted instability

For each positive eigenvalue c with multiplicity m, the spectral trace is
the pushforward of m times Lebesgue measure under u->c u^2. This gives
`m min(t,sqrt(lambda/c))`, with the14t kernel added separately. The positive
multiplicities sum50. Direct integration gives the heat formula and
`t sum m log c +100t(log t-1)` for the reduced logarithmic moment.
The Mellin interchange has both necessary endpoint bounds: the reduced
heat is bounded at small time and decays as time^-1/2 at infinity, so the
strip is exactly `0<Re z<1/2`. At z=1/4, an independent evaluation via
`integral_0^t u^-1/2 du=2 sqrt(t)` agrees with the consumer formula. The
symbolic reduced logarithmic moment also agrees exactly.

The determinant is that of Q_a on its kernel complement. Root's correction
now explicitly distinguishes it from the square-root determinant of
|L_a|. The ordinary determinant on the whole domain is zero. No group or
subfactor torsion theorem follows from these abelian multiplication operators.

The weighted nonlinear hostile is valid. For scalar T=(1+a)I, I minimizes
distance even among all orthogonal matrices: maximize tr(g)<=8. Restricting
to automorphisms retains this minimizer. Integrating its squared distance
on(0,epsilon) gives8a^2 epsilon, while the weighted defect gives
`64a^2(1+a)^2 epsilon^3/3`. Their ratio diverges like epsilon^-2. For
a=1/16 the exact ratio is `96/(289 epsilon^2)`. A positive lower bound on
the weight is genuinely required to integrate the pointwise repair bound.

## 3. Integral transport and Schur correction

The metric theorem uses the entire integral bijection x=Vy, not merely a
rational isometry. Unimodularity transports every minimizer and preserves
the denominator of the continuous normalized minimizer in both directions.
The Schur identity independently expands to

    48(x0-(x1-x2)/3)^2
      +(44 x1^2-28 x1 x2+59 x2^2)/3.

Distance to the nearest integer is zero or1/3, giving correction0 or16/3.
The congruence kernel has determinant/index3 with columns(1,1),(0,3).
I independently enumerated x0=-20,...,20 for all289 pairs
(x1,x2) in[-8,8]^2; this contains every minimizer because the continuous
center lies in[-16/3,16/3]. All values and all minimizer sets agree.

An additional signed-permutation basis change (not the producer's upper
triangular example) with covector(0,2,3) and boundary7 yields minimum65 and
the sole transformed minimizer(2,0,-1). A direct box enumeration agrees;
that box is a bounded cross-check, not the completeness proof. The integral
bijection and inherited nearest-lattice bound remain the proof. The
determinant2 hostile cannot be treated as a full-lattice basis change.

## 4. Quotient primitives and the resolved field guard

The Euler contraction proof is valid in every positive polynomial weight
in characteristic0. Closedness yields `d(i_E alpha_w)=w alpha_w`, and
the Euler vector field commutes with linear actions, so the primitive is
invariant. The quotient Kähler class is literally df, not a guessed inverse
to a reflexive-form map. Nonclosed forms in the Kähler image are correctly
left undecided by this exact-primitive test.

I independently tested a mixed-weight primitive
`f=x^2+3x^4+5x^2 y^2`, whose derivative was reconstructed exactly. The
order3 packet with weights(1,1) and form3x^2 dx returns x^3, exposing the
need to say what the action means over Q. Root now specifies the diagonal
mu_m group scheme over Q, equivalently the cyclic action after adjoining
zeta_m, with rational invariant output. The corrected proof and executable
authority are pinned, and the old receipt remains intact beside active v2.
All five quotient tests pass after that clarification.

## Validation and boundary

The three current receipts (RDICv2, metric, quotientv2), stripped only of
their producer metadata, exactly regenerate from their current constructors.
Independent arithmetic probes used the absolute Sage compatibility wrapper,
absolute PYTHONPATH, and the campaign TMPDIR. No historical atlas or grammar
was changed. Remaining boundaries are constructive nearest-G2 optimization,
noncentral/correspondence transport, spectral weight boundedness, integral
lattice saturation, polynomial/characteristic-zero domain, and native
geometric realization. Main review alone decides authoritative admission.
