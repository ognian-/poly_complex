# Theory399 independent analytic review

This is a fresh skeptical advisory review of the sealed analytic packet, baseline
84a1dc9a1c972f8bf0ffc7933d5b828a90f49bcd. All 75 sealed files match their digests.
The reviewer owns only this directory. No atlas, grammar, ledger, native-service
admission, or root authority has been changed; automatic promotions remain zero.

## Decisions requiring an explicit publication qualification

1. **Pass, with proof correction: fixed-real phase saddle.** The frozen coefficient
   `I_change_per_epsilon2M` is too strong as labelled. Its value 1125/4 bounds
   `|I(epsilon)-I(0)|/epsilon²`, without an M factor. The saved numerator remainder
   still follows, as reconstructed below. The precise conclusion is negative phase
   curvature throughout the cube and a saddle at its previously certified amplitude
   critical point. Arbitrary points of the cube are not stationary saddles.
2. **Qualified: ordered unbounded adjoint.** Publish the pairing identity on the
   supplied core and, where established, its bounded extension/closure. Range
   containment in Dom(T) does not prove equality of full operator domains.
   A literal counterexample is recorded in `independent-guard-results-v1.json`.
3. **Pass, with exact target correction: six-scale Mellin certificate.** The eighth
   target is 42583788527452160/569742484311, approximately 74742.16808484892,
   rather than the integer 74742 printed in the proof. The executable certificate
   uses the correct rational. Test 13's inherited `actual_changed_receiver` also
   still describes five scales/node 25/six residues; the current receiver has six
   scales/node 30/seven residues. Preserve history but correct the current binding.
4. **Pass: PB compactness and 121/100 norm-resolvent.** A separate stronger
   variational argument is supplied in `norm_resolvent_reopening_v1.md`. It is a
   reviewer-derived candidate, requiring root adjudication. It would remove the
   linear terminal-buffer condition for this norm-resolvent conclusion under the
   same all-level close-kernel and exact P-tail assumptions. The old failure of
   the integrated-energy estimate at 6/5 remains an honest estimate failure.

## Mellin reconstruction

The original law uses the fixed time-five transform and negative moments
M(p)=E[X^-p]. For Y~BetaPrime(5/2,1/2), X=Y/z has

    E[X^-p]=z^p Gamma(5/2-p) Gamma(1/2+p)
                  /(Gamma(5/2) Gamma(1/2)).

This gives exactly the normalization and half/one/two equations in the sealed
system after a_j=T w_j z_j^(5/2). The right-residue equations involve the same
seven original asymptotic coefficients, not values at seven sampled p points.
Positive scaling leaves the strip -1/2<Re(p)<5/2 unchanged. The service consumes
three requested rational moments; only the unknown actual-moment fibre is an
original-law match, while other rectangle fibres are nearby moment targets.

The independent half-observer calculation uses 23,680 cells, step 1/320,
window [-44,30], and 640-bit ball E1 evaluation. Its entire enclosure is strictly
inside the proposer interval. The error estimate follows from Thorin mass 5/2:
in log c, d log(f)/dt lies in [-2,1/2], and its derivative has magnitude at most
5/8. Thus |f''|<=37f/8; the tails follow from L<=1 and
L<=exp(-5c0)c^-5/2. The unchanged corrected p=1,2 intervals are necessary inputs.

An independently implemented 300-bit preconditioner and a *quartic* Taylor
Jacobian enclosure give center displacement/radius <0.5 and weighted contraction
0.315655360966, with their sum <1. The single cell is the full rectangle, all
eleven coordinates stay positive, and the five free nodes remain strictly
ordered below node 30. Banach therefore proves one root in the stated box for
each target triple. The independent eighth enclosure is approximately
[75583.930436126,77087.41931758921], disjoint from the exact original target.
This excludes whole-law equality on that branch only. Positivity, ordering,
normalization, residue matching and local uniqueness are accepted; no global
mixture uniqueness, unrestricted nonexistence, native realization or physical
clock identification follows.

The strict public subprocess checker accepted all eight rectangle corners and
three changed interior triples. Twenty-two independently chosen out-of-range,
schema, rational, duplicate-key, nonfinite, byte-limit and trailing-data inputs
were rejected. It verifies pinned evidence and returns an existence box; it
does not execute interval certification or return an exact mixture root.

## Corrected full phase remainder

Keep the actual g=(1+B)^-1 f, lambda=Psi(2973/200)>=1,
eta=g+Bg/lambda, ||g||infinity<=1, ||eta||infinity<=3, zero means, and
M=integral g²>0. Put E=integral gBg>=0. The correct leading ratio curvature is

    epsilon² [Cm M+(Cb/lambda) E].

The missing 1/lambda in Theory398 is an actual normalization correction; its
negative-sign conclusion survives. The frozen full cube uses m=1/25, v=3/50,
epsilon=10^-12, amplitude radius 10^-7. Resolvent bounds give
||Dlog||<=1/m, ||D²log||<=1/m², ||D³log||<=2/m³. The saved cube perturbation
estimates for D,I,qK-qH,vK-vH are valid; both Cm and Cb remain negative.
Independent spectral projectors/divided differences at all eight changed cube
vertices corroborate the sign, but the uniform Lipschitz estimates, rather than
these finitely many samples, justify the entire cube.

Real/imaginary symmetry gives I'=D'=0 in the phase direction. Expanding the
exact phase second derivatives yields

    D'' = epsilon² (qK-qH) M + rD,
    I'' = epsilon² [2(qK-qH) integral(eta*g)+(vK-vH)M] + rI,
    |rD| <= (9/(2m²)) epsilon³ M,
    |rI| <= (81/(2m²)+9v/m³) epsilon³ M.

Here every cubic remainder contains |g|³ or |eta|g², bounded by M or 3M after
integration. However, no bound integral|eta*g|<=3M follows from the assumptions.
The correct change estimates are

    |D-D0| <= (3/(2m)) epsilon² M,
    |I-I0| <= (9/m+3v/(2m²)) epsilon².

Also |I''leading|/epsilon² <= 6|qK-qH|+|vK-vH| because
integral|eta*g|<=3 and M<=1. Consequently the cross products in
I''D-I D'' still have epsilon^4 M: the first uses D-D0's M, the second
uses D''s M. This is precisely the frozen code's numerator-error expression,
now with its valid interpretation. Its bound 6.714434e-10 after division by
epsilon²M is below the certified margin 0.03304318. Negative curvature at the
actual amplitude critical point is accepted. The former amplitude minimum is a
saddle in this enlarged fixed-real family; spatially varying phases, their
mixed jump terms and global optimization remain open.

## PB compactness and shifted Frobenius

For the frozen binary massmetric energy, a child-constant mean-zero wavelet at
v has an own-node eigenvalue

    mu(v)^(-2)/(mu(v0)mu(v1)) >= 4 mu(v)^(-4).

Ancestor contributions are nonnegative; descendants give zero. These wavelets
and the constant span all cylinder spaces and hence a dense L2 subspace.
Since max(P)<1 and each level is finite, the eigenvalues escape uniformly, so
the fixed form unit ball is compact in L2. Independent exact algebraic matrices
at depths 3 and 5 checked all deepest wavelets and the stated lower bound.
The same derivation works with the alternative half-normalization of the source
ordered-pair kernel, changing only the positive constant.

The current rho^100*kappa^242<1 inequality passes independently. Changed slopes
1201/1000 and 1203/1000 respectively fail and pass that sufficient integrated
energy inequality. Uniform pre-unitary kernel and L2 comparison bounds resolvent
images in the fixed form ball. The density unitary tends to identity in L2
operator norm. Together with the inherited Mosco/strong-resolvent proof, the
weak-input/selfadjoint-pairing compactness argument gives qualitative
norm-resolvent. This does not identify unbounded domains or an optimal threshold.

For the actual perfect Ainf coefficients xi_h=phi^-h(xi), the exact identity
phi(T_(h+1))=T_h proves F_shift S=S F_shift directly. Frobenius preserves the
common 3-denominator lattice and is continuous in the specified ideal topology.
A fixed coordinate shift carries finite-coordinate neighborhoods to finite-
coordinate neighborhoods; it preserves uniform convergence in the separate
tail index. This means continuity, not literal isometry of each indexed seminorm.
It gives the continuous action on the full cone and its kernel/cokernel SDR.

Direct calculation gives FV=3, VF=3(1-P0), and the sole commutator term
(delta V-V delta)x at h=0 is -3T0 phi^-1(x0); at h>=1 it vanishes.
The boundary failure is accepted. Finite totalization with the Koszul sign
retains negative cohomology. The finite Z/9 example verifies the existence of
such a retained class; it does not supply an absent original derived Witt
complex. Geometric sections, full Galois action, V/restriction boundary repair,
singular inverse Frobenius, and completed/solid tensors remain pending.

## Remaining tests and source mechanisms

All 21 tests and the 12 literal plus 8 supplemental source actions have explicit
claimwise decisions in `review-packet-v1.json`. The following are accepted only
on their declared receivers:

- Integer Gamma midpoint quantiles have W1 error r log(2N)/N plus arithmetic
  width. Independent changed digits/shapes and carry bases 2,5,11 retain both
  carries. Disjoint post-stop blocks are essential. Finite outputs remain atomic;
  rational logarithm evaluation is not native instruction compilation.
- The Thorin pushforward density and capped exponential estimates follow by
  substitution and the s^-3/2 majorant. The derivative multiplier through order
  four dominates 14*4^r*r!. The source's finite-first-moment assumption fails;
  this is a damped receiver-local extension, not direct source theorem transport.
  Full X quantiles, independent two-leg execution, and original timing remain debt.
- The fixed-force shear uniqueness is an energy identity with positive rho,
  equal initialization and homogeneous compatible boundary difference. It is
  confined to that shear class. Changed higher-dimensional observers stay open.
- Neumann heat smoothing gives positive state-adjoint return maps, the stated
  Lipschitz/product errors, and all powers of its own operator. Its geometry is
  explicitly changed. Modular noise covariances are rho_bb and rho_aa; orthogonal
  spectral coefficients obey the displayed graph-domain criterion. Full
  noncommutative inverse, Fock realization, E81, original H and physical time
  have not been obtained. The ordered adjoint needs the qualification above.
- Block-filtration Abel summation retains the terminal coefficient and gives
  the cb sector and derivative bounds. Cauchy bounds concern that changed block
  generator. The weak-star source has the proper continuity setting; norm-C0
  subordination and geometric Davies--Gaffney estimates require their separate
  hypotheses, which are not inferred for AF.
- Infinite reducing corners give entropy 2log2 and the exact summable tail.
  Independent changed ranks/rates verify -D'=I. Tonelli and dominated convergence
  prove no initial entropy atom. The source's general finite-entropy inequality
  is not upgraded for arbitrary supports or infinite PF states.
- The first contact crossing is sqrt(17-1/(2pi)); eight toral labels meet two
  signed charged modes. The rank-two isolated cluster stops there. Positive
  compact parameter intervals preserve elliptic domains. D3/D4 horizontal and
  central scales cannot share one unchanged physical clock.
- The disjoint killed Dirichlet interval construction gives the product zeta
  function on its absolute-convergence half-plane. The additional Riemann factor
  is nonzero on the leading pole line. Infinitely many Neumann zero modes and
  the changed spectrum/state remain explicit. Closed K3 cycle/orientation and
  marking are geometry-owned producer inputs; this review grants no independent
  algebraic-cycle authority to a nonzero holomorphic period.
- The full third-jet chain rule and coefficient-three reparametrization invariant
  are verified symbolically in the audited source code. They remain local smooth
  statements. Work2 cable energy and minimal memory are root-owned inputs; the
  analytic vertex trace clock does not identify them with edge-length heat or
  physical time. Nine coupled finite gradients are meaningful at the declared
  rational midpoint, with exact positivity and outward finite improvements;
  they do not certify every point of the old bracket or new-step NPT.

Exact mirrored TeX windows were read under their recorded hashes. Primary PDF
checks independently confirmed the [PB choice-form formula and pure-point
statement](https://arxiv.org/pdf/0802.1336), the [Davies--Gaffney/continuous-kernel
hypotheses](https://arxiv.org/pdf/math/0609429), and the [bounded holomorphic C0
subordination hypothesis](https://arxiv.org/pdf/1408.1417). All cached PDF hashes
match; no mirrored corpus file was modified. Each source comparison retains its
own theorem hypotheses and the receiver-local proof burden.

No broad parent is closed by this review. The strongest new reopening is the
pre-unitary variational norm-resolvent argument. Other successors retain the
eighth-residue/additional-observer problem, spatial phases, actual source clocks,
original observation geometry, V boundary repair, and source-to-native law cost.
