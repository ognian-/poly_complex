# Theory306 — independent metric, refinement, and deformation review

Advisory review by the integral/family lane, independently of the
metric/refinement author. Baseline `7167b0488ef73250facf822c724368dd04055ffe`.
No reviewed file was changed. No mirror source was consulted. Automatic
promotions remain zero; the main agent alone adjudicates integration.

## Verdict

No blocking mathematical defect was found in the claimed scoped metric or
refinement theorems or their exact companions. The main deformation draft's
second-order obstruction and metric-transport argument are also sound under
the written finite-dimensional, native-stop guards. These conclusions do not
promote bounded search to real infeasibility, observer-minimality to full
spectrum compression, or a second-order obstruction test to all-order
deformation theory.

## Metric witness and bounded search

I checked the response formula against the inherited native triangle energy
and read the actual sample parser, all-entry checker, denominator grid,
budget accounting, and enclosure adapter. A positive-height addressed tuple
defines one common response at every negative node; its poles are positive,
so no division guard is missing. Acceptance checks all four matrix entries
at every sample with exact rational inequalities. Pole collisions do not
break this witness theorem. They remain correctly excluded only by the
separated enclosure service.

The finite grid really contains all rationals in each supplied interval
whose reduced denominators satisfy the declared bound. Deduplication does
not remove values, and a Cartesian product preserves the common-parameter
obligation. Empty grids and checker-budget stops are accurately typed and
never assert real infeasibility. The strict-feasibility/density argument is
correct only for the stated abstract unbounded enumeration; it is not a
completeness theorem for the capped executable service. Outward rational
rounding preserves enclosure inclusion, while refusal after a lower height
bound reaches zero is an honest service refusal.

The three stored successful searches each have a one-point finite grid;
this is useful existence evidence after certified localization, not evidence
of broad search efficiency. The manuscript does not claim such efficiency.
The exact witness is an existential statement about the specified native
model and the supplied uncertainty boxes, not authentication of an external
instrument or uniqueness of its geometry.

For portable reuse, retain the original epsilon and measurement request
beside a `certify_witness` return value: that return is a certificate relative
to those inputs, not a standalone encoding of the whole request. The frozen
three-case receipt already retains those requests. This is a provenance
clarification, not a false-acceptance defect.

## Observer minimality and composition

The Krylov space W is invariant by Cayley-Hamilton. G-self-adjointness of
G^-1 K makes its G-orthogonal complement invariant and annihilated by C^t.
The resulting rational congruence therefore gives the exact transfer and
full characteristic factorization, including repeated eigenvalues shared
between the observed and hidden blocks. The positive Hankel Gram proves
minimality among ordinary finite-dimensional linear realizations. The
multiport rank, rather than the number of distinct scalar poles, is the
correct dimension invariant.

A minor presentational clarification is available: the literal high-frequency
coefficients of T(z) are (-1)^k B^t G L^k B. The manuscript uses the unsigned
L-moment convention. The corresponding block Hankel matrices differ by
invertible alternating-sign row and column factors, so their ranks agree and
the minimality proof is unaffected.

I checked composition through the actual inherited chain refinement, not
just a generic Schur identity. Both lower embeddings are injective, so
retention of every original cycle passes through both stages. Pulled-back
lower and middle metrics and the unchanged upper metric give the asserted
energy pullback. The three-block basis is invertible; its metric cross terms
vanish by the two orthogonal-complement constructions. The staged Schur
formula, product of both discarded determinants, and dual-load reconstruction
are correct. In particular the first sidecar must modify the second discarded
block, exactly as the native K7 counterexample records.

The same proof does not assert that a dense rational observed basis is a
native integral cell complex, that a hidden mode is absent from the full
spectrum, or that discarded-pencil roots are genuine spectral modes. The
document and code preserve all three boundaries.

## Independent hostile probes

In addition to reading and rerunning the written tests, I ran these exact
checks without modifying implementation files:

- K=diag(2,5), G=I, C=(1,0)^t: the reduced transfer is regular at z=-5,
  where the original full inverse is undefined, and equals -1/3. The same
  service correctly rejects its genuine observed pole z=-2.
- For each of the two nonsingular rational frames
  `[[1,1,0],[0,1,1],[0,0,1]]` and
  `[[2,1,0],[1,1,0],[0,1,1]]`, I used G=F^t F,
  K=F^t diag(-2,1,1) F, and two dual-load columns F^t(e1,e2).
  The observed/hidden dimensions are2/1; transfer agrees with direct full
  inversion at z=-3,0,3, and the independently formed Hankel Gram has rank2.
  Thus nonorthogonal coordinates, indefinite symmetric energy, and repeated
  eigenvalues do not invalidate the claimed theorem when G remains positive.
- Identity-chain refinements with all coordinates retained give2->2->2;
  retaining no coordinates in the acyclic identity chain gives2->0->0.
  The composition formulas handle the zero-dimensional discarded or retained
  blocks correctly.
- Removing positivity would genuinely break the argument: K=0,
  G=diag(1,-1), C=(1,1)^t has zero transfer although its Krylov space has
  dimension1. Removing symmetry also breaks it: K=[[0,1],[0,0]], G=I,
  C=e2 has a two-dimensional Krylov space but transfer1/z. Both inputs are
  rejected by the actual structural guards.

## Deformation follow-up

I read the main deformation draft and companion in full and reran all seven
tests. At a zero of F, differentiating the literal relation SG=0 gives DJ=0;
for Jv=0 its second derivative gives D r(v)=0. Expanding a putative path
p+t v+t^2 w gives the actual equation Jw=-r(v). The fixed cokernel covector
(3,1,2,0) has pairing4, so there is no second-order correction for that
nonzero tangent direction or any nonzero scalar multiple. This rules out a
twice-differentiable solution path with that initial velocity, not every
possible singular path solely by a first-jet argument.

Projection onto the first three constraints identifies ker D with R^3,
so the redundant fourth equation contributes no spurious obstruction class.
The metric W is positive because its quadratic form is
||Qy||^2+||(I-P)y||^2, which vanishes only for y=0. Hence L^t W L=I and
J^t W J=J0^t J0 are valid. One wording improvement would be to call this the
**least-squares energy Hessian**, since the individual vector-valued
constraint Hessians are different objects. No mathematical formula requires
correction.

The deformation JSON was absent when this review checked it. I therefore
claim code/tests and written-proof review there, not frozen JSON replay.

## Execution and frozen review targets

The audited `apoly-audit4` interpreter through `glibc-local-run`, with
absolute PYTHONPATH and bytecode disabled, ran the combined23 tests in1.679s:
all passed. Both metric and refinement receipt functions reproduced their
entire existing JSON values exactly. The additional hostile probes above
passed. An initial combined replay attempted to read the not-yet-created
deformation JSON and raised FileNotFoundError; rerunning the two available
receipts succeeded. This was an evidence-availability issue, not a failed
mathematical check.

SHA256 targets at review time:

| Target | SHA256 |
|---|---|
| theory306-metric.md | c16c9feaaea7239689793a7f474f71d3077d33391e5f2e5ed53a4cc09242c469 |
| theory306-metric.json | 69e21713231ec4c069dad3bd284b3706ec16e513b5a877a0381cc81a7c54f4aa |
| theory306-refinement.md | e86ebd31a046ea0f6b53ad0763654e44a48ad0da20a62a3ddebf8cdc66ab8ec9 |
| theory306-refinement.json | 5d3569f44761e83c9498d1b9fea8021ae6198efa19843ce62f3e80541d2205b8 |
| apoly/theory306_metric.py | b2eea2e1d635bbe02036bd7c1973be87f4ce75bd297bef06949ca2b909b573e1 |
| apoly/theory306_refinement.py | d9d5eba33d780241ee4a9629031abfd06dd65294bd06fbb101577b55edb5441a |
| apoly/test_theory306_metric.py | f39c2c16615cc17bd79fe7a493c5a9b0ed35ae7d1f3d4d62d81a49dafab307d5 |
| apoly/test_theory306_refinement.py | c04abcb107ea557bfc5172057a4da451fdefa90fde97cf28ad92b701a12211d5 |
| theory306-deformation.md | 1bc16a3aa200a26d15454c8bcc85f67e330b43cab8c9329502a2fa177aad425c |
| apoly/theory306_deformation.py | c623f1e364249fd99e3bf74c67867f371ba6d444d4aa48eab0b35773c85ebfc2 |
| apoly/test_theory306_deformation.py | 0b101a0f7e1bfac7893fb82f1aeb233949a947369456bd3f43a9b7bc6c9f414b |

Remaining debt is correctly explicit: general real feasibility and rigorous
infeasibility, unknown-incidence authentication, sparse/native minimal
realizations, integral or all-degree refinement, and complete/all-order
deformation resolutions. No further authority follows from this review.

## Later bounded follow-up: EML, module, and permitted construction

After completing the primary Prym review, I also read the three main-agent
EML/module/construction records and their modules/tests. No blocking defect
was found. Their combined13 tests passed in27.756s in the same audited
environment; no existing implementation or evidence file was edited.

For EML, I inspected the actual inherited Work127 definitions of A,N,M_opt,R.
The positive helper exp(x)-x>=1 and positive-product decomposition make the
claimed polynomial compilation globally real-domain safe. Reciprocal macros
receive only positive integer denominators. The primitive Hessian formula
has the correct positive bg*bg^t/b^2 term, and no polynomial evaluator is
substituted for E gates. The local exact jet check and global macro-domain
proof are properly distinguished. Computational cost and numeric instability
remain genuine limitations, not hidden claims of efficient general evaluation.

For the matrix-factor module, p M_n(C) has ordinary complex dimension k*n;
dividing scalar-extended ordinary dimensions by n^2 gives the normalized
right-module trace dimension k/n. Scalar differential matrices are genuinely
right-linear. The covector pairing is4p, and the unitary left transport and
noncentral right-multiplication hostile have the stated variance. The phrase
"obstruction remains nonzero" needs p!=0; the implementation correctly
enforces k>=1. The conditional extension to a general finite von Neumann
algebra should preserve that nonzero-projection guard. Nothing here constructs
a nonlinear matrix-valued marked-ruler geometry.

For the construction lane, singular-chart determinant zero implies
t^2+R^2=1/4 and hence the claimed rank-one unit Frobenius norm. The minimum
solution M^t w and its perpendicular square-root lifts are correct. The
recorded trace derives them from the original rational parameters, not from
new root literals. I tested the additional zero-first-row/tangent case
R=0,rho=2,a=0,b=3,t=1/2: it yields the sole direction (0,1) with sqrt removed
from the permitted list. Every trace step was then replayed from operation
names and backward input addresses, independently of its saved value. All
saved values and the output matched. This also checks that refusal without
sqrt in the existing two-lift fixture is not being misinterpreted as a
universal need for sqrt at every singular stop.
