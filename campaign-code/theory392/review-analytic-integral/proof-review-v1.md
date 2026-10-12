# Theory392 analytic and integral skeptical review

This is an advisory review of the 21 analytic and 24 integral-history tests listed
in `advisory-review-v1.json`. All 45 receive a bounded acceptance of their current
local result, with explicit qualifications; none closes its broader binding or
authorizes an atlas promotion. The analytic and integral input seals were checked
against every declared file pin (62 and 93 respectively). The baseline is commit
`0c429c9a1571b2190dc82eaf187febb1626b3142`. The root's subsequent coordinate
qualification is a separately pinned input. The main agent retains admission
authority and `automatic_promotions = 0`.

The review read both primary derivation documents and every owned test result,
inspected the relevant implementations, verified selected primary-source windows,
and independently reconstructed the changed cases described below. It did not
rerun every historical probe, every exhaustive enumeration, or the old Lean
build. Each JSON row states its actual review depth. Finite checks support finite
claims; the infinite analytic, geometric, and homological arguments below have
written proof authority. A small formal algebra shadow does not certify them.

## Corrections and exclusions required for acceptance

Four integral v1 artifacts are superseded. The explicit supersession manifest is
an acceptance dependency, so the old files must not be selected as current
evidence merely because they remain in the append-only seal.

* Tests 2 and 67 use the corrected tensor-detail rank
  `2 * 2^m * 3^n`, where `m,n` count completed branch choices before the next
  split. A cylinder contributes `(2-1)(3-1)=2` contrasts. The old formula omitted
  this factor. Every one of the 140 corrected prefix rows was independently
  checked, including rank 12 at `(1,1)`.
* Tests 3 and 16 use the actual sphere triangulation v2. The author's earlier
  vertex-only double could identify unwanted simplices. The accepted boundary
  is a triangulated S2 with two distinct cone apices, hence S3. Its full oriented
  facet incidence was reconstructed. This is a sphere in the declared rectangle
  CW extension; an original globular attachment still needs an actual map.
* Test 5 has a nonzero marked chain map but no nonzero H3 transport. The source
  is the two-term saturated inclusion `K7 -> F_rel`. Its inclusion splits and
  its H3 is zero. Independently extending the first kernel-basis functional
  integrally across `F_rel` gives an explicit chain nullhomotopy. Coordinate
  evaluation 1 survives as a chain-level observation only. The 69 unit Smith
  factors and the degree-7 lattice equality are unaffected.
* Test 39 has a formal marked homology comparison and a separately realizable
  degree matrix between sphere wedges. Its algebraic target
  `(P1 minus {0,t,2,3,infinity}) x Gm^2` is aspherical. Consequently every sphere
  map into that target is nullhomotopic, and no proposed sphere-pinch route can
  transport its primitive H3 residue class. The homology matrix B has rank 3;
  cohomology is contravariant with matrix B transpose. A source MHS or derived
  comparison, or a different topology, remains necessary.

Test 27 also requires the root's separate coordinate qualification. The row
index h, retained phase p, and scalar coordinate j must be distinct. With
`(Tx)_(h,p,j) = 3^(3-((h+p) mod 2)) x_(h+1,p,j)`, the 3-adic norm is uniformly
at most 1/9. Thus `H = sum T^k` converges in row norm, preserves the stated c0
spaces, and commutes with the scalar shift and `D_j=3^(-j)` on its graph domain.
The same geometric series converges in graph norm. If p is instead identified
with the shifted j, the multiplier changes after shifting and the asserted
commutation can fail. The accepted companion fixes p; the original Ainf,
completed coefficient, and derived-tensor comparison debts survive.

## The complete analytic sector and delayed cusp estimate

For test 34, the receiver is the actual smooth compact metric
`H=I+Re(aa*)`, with eigenvalues in `[1,3724/3721]`, and its normalized volume.
Smooth uniform ellipticity supplies the continuous heat kernel, volume doubling,
on-diagonal control, and Davies-Gaffney bound required by the source theorem.
The inspected primary results are Coulhon--Sikora, Theorem 4.3 and Corollary 4.4
([paper](https://arxiv.org/pdf/math/0609429)), and Gomilko--Tomilov, Theorem 1.1
([paper](https://arxiv.org/pdf/1408.1417)). The former gives complex-time kernel
control under these hypotheses; the latter preserves bounded holomorphy under
Bernstein subordination. Their exact source pins and inspected windows appear in
`source-verification-v1.json`.

The receiver argument supplies the crucial uniformity. Integrating the complex
Gaussian bound over near balls and successive annuli gives a finite kernel L1
bound on every closed subsector of the right half-plane. Taking the matrix norm
inside the same integral makes that constant independent of matrix size. Apply
the subordination theorem once to the c0 sum of `C(M;M_n)`, rather than separately
with untracked constants. Strong continuity on this sum follows by truncating
the c0 tail and using strong continuity on the remaining finitely many terms.
The literal derivative of Psi is a positive Laplace integral, so Psi is a
Bernstein function. Every matrix coordinate inherits the single resulting
analytic bound.

The normal extension is also justified. Embed `L1(mu;S1_n)` as a closed subspace
of `C(M;M_n)*`. For g in that subspace, the quotient of `T_z* g` by this closed
subspace is analytic and vanishes at every positive real time, because real
subordination preserves absolutely continuous matrix measures. The identity
theorem makes it vanish throughout the sector. Taking the adjoint of the
restricted L1 operator gives the normal L-infinity extension with the same
matrix-uniform bound. No unsupported norm-continuity at time zero on L-infinity
is used. Rotating the integration ray through plus or minus `3*pi/8` then gives
`K <= M_(3*pi/8)/sin(pi/8)` for the resolvent outside angle `pi/4`. This proves a
qualitative complete sector for the declared receiver, not a numerical K or an
E81 map from an unrelated original receiver. An unsupplied noncommuting factor
cannot be included through the commuting-factor argument.

For test 35, the negative moment strip of the time-t subordinator is `p<t/2`.
The three-dimensional heat `L1 -> L2` singularity uses `p=3/4`, so smoothing at
`s0=7/4` is legitimate. For `tau>=11/4`, the remaining subordinate time is at
least 1. The low-frequency estimate
`psi_delta(lambda)<=delta*lambda/2` on `lambda<=delta^(-1/2)` gives
`sqrt(delta)/2`. On the complementary range, the literal logarithmic exponent
gives `Psi(lambda)*exp(-Psi(lambda)) <= C lambda^(-1/4)`, hence `C delta^(1/8)`.
The fixed positive floor and smoothed L2 bound control `log rho` in L2, and the
fixed reference logarithm is annihilated in the required symmetric pairing.
These estimates prove uniform vanishing of delayed small-jump production. They
do not control the boundary layer as time tends to zero or establish the full
time-integrated entropy equality.

## Exact state, spectral, and domain distinctions

Test 62 is an infinite-dimensional obstruction, not merely a finite-stage
search. A finite-dimensional invariant image inside the generator domain has a
symmetric restricted generator and hence an eigenbasis. Strictly increasing
eigenvalues `Psi(16^k)` place each eigenvector in a finite-level eigenspace. The
entire image therefore lies in one `M_(2^N)`. A unital representation of M81
there forces `81 | 2^N`, which is impossible. The same reasoning applies to the
declared II1 closure with the same invariant-generator condition. It does not
exclude abstract M81 subalgebras of the factor or a changed compatible hierarchy.

For test 70, the source state and two-point choice measure were checked in the
Pearson--Bellissard source, including its half-trace normalization. Perron
projection for the literal positive transition matrix gives zeta dimension 1/2
and the actual cylinder state in both the stationary bulk chain and the
endpoint-initial homogeneous chain. The latter is not the finite-horizon
survival chain. I independently rebuilt the opposing-child conditional-mean
generator over `Q(sqrt(1609))`, at changed depths 2 and 3. All Haar eigenrelations
hold, with root eigenvalues `1609/360` and `(707+19 sqrt(1609))/360`. Infinite
closure and the cylinder core follow separately from the full weighted
orthogonal expansion. Finite eigenrelation checks do not certify this closure.
The original physical event remains unidentified.

Tests 8 and 65 correctly use the conditional geometric law for the probability
integral transform. Two disjoint two-bit blocks have joint probability 1/16;
the raw Q-process instead has positive adjacent covariance
`(3049-67 sqrt(1609))/6436`. The geometric, cemetery-survival, and original
symbolic cylinder events are not interchangeable. Test 10 supplies heat-smoothed
state-preserving finite operator-system channels with complete O(h) return and
O(h^2) multiplicativity estimates. A fixed dimensional comparison between the
Dirac and coordinate-gradient norms suffices; a matrix-valued scalar-isometry
claim is unnecessary. No source algebra inclusion follows.

For tests 9 and 45, the trace-resolvent tail and the actual conditional-reset
state were reviewed separately. The entropy tail has the `1/[n(n-1)]` factor;
directional production differentiates away the `1/n`. The resulting absolute
tail does not decide the sign or optimum of the exact ratio. The faithful
nonproduct population state gives a worse witness along one declared direction;
it does not settle complete optimization over the 243 fixed dimensions.

Tests 11, 12, 30, 52, and 59 retain their actual domains. Logarithmic diffusion
coordinates exclude finite original-clock absorption at zero; a changed clock
does not supply the missing excursion normalization. Contact dilation scales
horizontal and central quadratic terms differently, so its positive metric
repair is a changed metric. The q^5 Hamiltonian seam forces vanishing velocity
jets through order 3 and is incompatible with the declared curl-one force.
The reciprocal projective chart extends the carrier with the full Jacobian,
not the old affine map at its pole. The theta seam has multiplier i in the
retained hostile instance and cannot be cast as ordinary periodic data.

The remaining exact-law checks keep their bounds: tests 13 and 64 use finite
asymptotic remainders and reject specified Gamma/pole candidates, not all possible
Fox-H descriptions. Test 41's fixed-support quadratic descent is bounded above
by `-413/100000000`; its expectation of a square differs from source KSD's square
of an expectation. Test 49's shared Gamma numerator gives covariance 3/14 and
determinant 118/245, hence dependence despite finite second moments. Test 14's
two Stein identities give exact alternatives on one companion family, without
training or a learned advantage. Test 26's inverse-Frobenius product valuations
converge to positive finite limits, obstructing only the specified geometric
series transfer in the original topology. Source13 execution credit is assigned
to the integral lane once.

## Integral reconstruction and genuine realization limits

The Work2 review reconstructed all 105 secondary candidates at each of t=281
and 282: exact KKT conditions, all 85 period equations, energies, and winner 40.
Primary exhaustive statuses and enumeration code were inspected, not rerun.
All 486 coordinates of the new integral filler satisfy the original equation.
The declared affine vector pair has polynomial-minor gcd 1, proving strictly
positive Gram determinant for that pair at every real parameter. This does not
extend its fixed-face formula to a global optimizer or manufacture missing
85/95 geometric attachment data. The off-wall Boolean exhaustion in test 54
has a reviewed algorithm and saved complete counts; it was not independently
recounted.

The Conduche application is ordinary categorical unique factorization of
positive edge prefixes, with the branch-zero section and actual product
cubical cells. No globular lifting theorem is imported. Positive PF cylinder
masses and conditional contrast decomposition are valid on the four-colour
receiver, including constants and one-colour details. The inspected Farsi
Theorem 4.2 requires irreducibility of the product adjacency for its Laplacian
eigenspace identification; the declared 13/11/11 diagonal receiver fails that
hypothesis, so that conclusion is withheld.

For test 4, complete word substitution verifies the new six-term normalized
degree-4 H: d0 is the entire 11,234-term difference between the two fillings and
every other face is zero. Altering one sign fails. This is an actual integral
comparison of the selected two fillers, not arbitrary higher confluence. For
test 46, independently reconstructed signed and ordinary differentials and
Smith coordinates show that the saved modular annihilator kills every allowed
homotopy and modulus column but evaluates to `-78 = 18 mod 32` on the target.
This obstructs all such corrections for the fixed action, rather than merely
reporting a failed bounded search. Other actions remain available.

For the Heisenberg D4 result, the independent check used every stored positive
piece and boundary map: 10,572 pieces, total rational volume 256, 22,122 internal
facets paired exactly twice, and all 964 full conjugated boundary bijections.
The convex-intersection generation was inspected, not rerun. Compatible
face-flag triangulation and the affine cone identity justify the written
subdivision prism. D4 scales the coframe by 4,4,16 and volume by 256; it cannot
be homotopic to identity. The prism retains these covering and metric guards.

All 788 and 500 first-macro path edges reconstruct from the actual instruction
table. They produce the 1,288-edge connector and the declared 394,000-square
product rectangle. The three-return inverse uses full admissible states, not a
work-word observer alone. In the original deterministic first-return graph,
unique inverse and strict history growth make components trees or paths; the
free path groupoid has contractible component nerves and H3 zero. Product
squares or swap mapping cylinders are added topology and must be identified as
such when used for transport.

The arithmetic cyclic lattice action, the RAAG `Z^2 x F3` and its height kernel
`Z x F3`, the changed outside-cylinder C3 route, and the partial floor/log/reciprocal
domains were reviewed with their explicit coefficient and receiver hypotheses.
These do not respectively supply an integral inverse to index-two galleries,
erase sign 2-torsion, solve prescribed dynamics, or create stronger analytic
primitives in a polynomial signature.

The Artin--Schreier review reconstructed every saved pair of 8-torsion points
over the explicit field: they double to the retained 4-torsion points, span 64
points, and have primitive Weil-8 pairing whose square is the retained Weil-4
pairing. This is a finite compatible 8-to-4-to-2 marking, not a canonical infinite
Tate basis. For the characteristic-two Witt check, the independent W1 logarithmic
coefficient computation has nonzero odd powers, impossible for an exact
derivative in this coordinate. Restriction therefore obstructs exactness of the
canonical W2 logarithmic form. The full de Rham--Witt differential complex is
written authority, not an implemented finite checker. The separately sourced
cube density integrates to 128/45 and gives event probability 73/512; it is a
changed source law, not the original physical recorder law.

## Source20 proof-step defect and repair condition

The literal source `2609.28677v1/source/H2-SL2.tex`, lines 528--545, calls the
stable target of an incoming `d2:E2_(3,0)->E2_(1,1)` its kernel. When the outgoing
and further differentials vanish, the target is instead the cokernel. The
filtered two-term complex with differential multiplication by 2 has incoming
kernel zero but stable target Z/2, exposing exactly this proof-step error.
This does not refute the paper's main theorem. A repair can pass to cokernels
through a natural commuting square whose relevant E2 maps are isomorphisms.
Abstract isomorphisms between the source and target groups do not establish
that square. Root plans to retain this source clause on its actual test-4
consumer and carry the naturality check as the exact next probe.

## Public checker and authority handoff

The PB wrapper and candidate service entry have the appropriate finite contract:
literal rational pairs in the positive embedding of `Q(sqrt(1609))`, 128-bit
coefficients, depth 2 through 4, a 4,000-byte input limit, strict fields, duplicate
rejection, and exact state labels. I inspected the 11 root validation receipts
and independently exercised changed depths, a zero denominator, symbolic
exponent syntax, nested depth, and a state swap. The candidate entry explicitly
declares no native composition and separate written infinite authority. The
actual qualified gateway after admission is assigned to the fresh runtime
reviewer; this review does not claim to have exercised that later route.

The packet contributes a fresh skeptical mathematical/source lane and selective
exact reconstruction, including historical reopening through source20. It does
not duplicate the blind benchmark lane, corpus campaign accounting, or the
root's trajectory evaluation. The source13 implementation is not counted again
here. All broader original-receiver commitments, missing producers, and
reopening conditions in the author packets survive these local verdicts.
