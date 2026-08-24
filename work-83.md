# Work 83 — Integral local-kernel gap and functorial tower

Status: complete and independently reviewed.

Work 83 turns the bounded associahedral/Koszul discrepancy into an exact
discovery instrument for missing horizontal geometric generators.  It is a
presentation-parameterized finite computation.  It neither promotes one
hexagon calculation to a theorem about all supports nor treats rational rank
as an integral quotient calculation.

Artifacts:

- `apoly/kernel_gap.py` — immutable finite-presentation contracts, exact
  chain and integral quotient certificates, typed coordinate layers, the
  hexagon regression, and candidate-schema scoring;
- `apoly/kernel_gap_functor.py` — literal transition maps, chain squares,
  label/relabeling audits, and the surviving bound-poset persistence object;
- `experiments/exp98_kernel_gap.py` — independent deterministic replay and
  adversarial gate; and
- this Work log.

## 1. Frozen finite input

A bound records limits on changed semantic cells, changed fine cells,
vertices, incidences, valence, and label support, together with the exact
coefficient convention `{0,1,-1}`.  Every finite panel must either name a
finite atomic label alphabet or carry a replayable canonical-renaming orbit
certificate.  A support-size integer by itself does not make an infinite
fresh-label supply finite.

Each panel has one canonical outer-interface type.  Patch occurrences with
different interfaces never share a matrix.  Oriented semantic occurrences
form a free abelian module with explicit automorphism/stabilizer data; orbit
compression may be reported only alongside a checked lift to the occurrence
module.

The horizontal seed `M_h^seed` consists only of already typed exact local
moves.  `AllExact_(b,I)` is separately and finitely enumerated.  It is a
comparison ceiling for that declared panel, not a presentation of every
finite exact relation.

## 2. Exact chain and quotient contracts

For every admitted `(b,I)` panel the implementation constructs, in frozen
bases,

```text
dPhi_(b,I) : Occurrence_(b,I) -> Evaluation_(b,I)
dM_(b,I)   : Move_(b,I)       -> Occurrence_(b,I).
```

It first checks `dPhi * dM = 0` entry by entry.  A failed chain condition is a
typed failure and no quotient is formed, even if the two matrices happen to
have plausible or matching ranks.

In the implementation's unindexed notation, the frozen contract is exactly
`dPhi * dM = 0` followed by `ker_Z(dPhi) / im_Z(dM)`.

For a valid chain it computes

```text
Gap_(b,I)(M) = ker_Z(dPhi_(b,I)) / im_Z(dM_(b,I))
```

over `ZZ`.  Smith/Hermite certificates retain unimodular transforms,
integral kernel coordinates, free and torsion invariant factors, explicit
class representatives, and replayable lift or no-lift witnesses.  A rational
solution that is not integral is rejected.  Replacing a basis must transport
the witnesses and leave the certified quotient isomorphic; printed
coordinates alone are not invariant data.

Seed and all-exact computations are distinct results.  The public API accepts
a presentation parameter so Work 87 can rerun the same calculation after the
final `M_h` is frozen without changing Work 83's definitions.

## 3. Four coordinate layers stay disjoint

The following are separate exact types and require explicit checked maps:

1. oriented patch-occurrence coordinates;
2. compressed defect-polynomial coordinates;
3. flip-graph cycle coordinates; and
4. minimal-resolution/Koszul coordinates.

No rank coincidence or tuple-shape coincidence is a coercion.  In
particular, a graph cycle cannot be submitted as an algebraic syzygy.  The
labelled hexagon fixture must reproduce the previously certified missed
minimal Koszul direction through the declared comparison maps, while also
showing why that fixture alone licenses no universal polygon or geometric
claim.

## 4. Candidate discovery

Candidate schemata are evaluated against primitive integral gap classes.
Their records state exactly which classes become boundaries, provide the
integer lift, and report the required locality/support.  Ranking is
deterministic and uses killed primitive classes before locality cost; it is a
research prioritization, not evidence that a candidate is a sound geometric
move.  Soundness and liftability belong to Works 84–87.

## 5. Consecutive-bound functoriality

A transition is an actual pair of integer matrices on occurrence and
evaluation coordinates, together with the appropriate move-coordinate map.
All matrix dimensions, basis images, and both chain/naturality squares are
replayed.  Matching rank profiles do not constitute a transition map.

Where labels are honest finite sets, relabelings and injections must be total
maps on those sets and induce the displayed matrices.  Functor laws are
checked on every identity and declared composition.  If arbitrary finite-set
injections do not act, the output is named only a persistence object over the
proved finite bound poset.  Three hand-selected inclusions are never called an
FI-module or evidence of representation stability.

## 6. Independent attack surface

The final gate and read-only review must independently reconstruct primitive
matrix data and attack at least:

- rational rank substituted for integral saturation, including a torsion or
  divisibility witness;
- occurrence rows or move columns with different outer interfaces mixed;
- an infinite fresh-label alphabet hidden behind a finite support bound;
- a basis-dependent reported quotient;
- a graph-cycle vector passed directly as a minimal syzygy;
- a failed `dPhi*dM` equation hidden by rank data;
- a failed transition square hidden by equal source/target ranks;
- dropped automorphism stabilizers during orbit compression;
- selected label maps advertised as an FI action; and
- a hexagon regression advertised as a universal prediction.

Every positive gap class must end with an integral representative and a
replayable membership/nonmembership certificate.  Every transition must be
verified on literal matrices.

## 7. Exact finite result

The declared algebraic regression atlas contains three nested bounds with
coordinate tuples

```text
(1,1,3,3,1,1), (2,2,4,6,2,1), (3,3,5,9,3,1),
```

one finite atomic label, one literal oriented outer interface, four oriented
occurrences, and evaluation row `(-1,-1,0,0)`.  At every bound the two typed
seed columns `(-1,1,-1,0)` and `(-1,1,1,0)` give the exact integral quotient

```text
Gap(M_fixture^seed) = Z + Z/2.
```

The free and torsion classes have replayable representatives and integral
lift/no-lift witnesses.  The separately enumerated `AllExact` presentation
contains all thirteen oriented nonzero `{0,1,-1}` kernel relations and has
zero gap at each of the same three bounds.  This fixture is deliberately an
algebraic regression atlas, not an assertion that its two seed columns are
geometric moves or the later `M_h^seed`.

The three candidate records respectively kill the free class, the torsion
class, or both; the last ranks first and carries both exact integer kill
lifts.  All three remain typed algebraic candidates pending Works 84--87.

The Work-69 hexagon regression retains four distinct coordinate types and the
literal historical matrices.  Its graph-cycle maps have ranks `8`, `3`, and
`0` into raw, compressed, and minimal coordinates.  Thus the primitive
minimal Koszul representative `(1)` has an exact no-lift witness from graph
cycles.  The fixture also pins 14 triangulations, 21 flips, and 9 facets, but
does not extrapolate those data to arbitrary polygons or supports.

The functor layer constructs separate three-object seed and `AllExact`
persistence objects.  Every identity, consecutive map, and declared
composition replays both chain squares, full stabilizers, and its induced
integral quotient map.  A signed-permutation basis change gives an exact
covariance certificate.  Equal-rank wrong squares and seed/`AllExact` mixed
arrows fail with typed obstructions.  Only the explicitly constructed finite
bound-poset and label maps survive; the FI promotion audit records a concrete
missing injection.

## 8. Reproduction and live review

The required final command is:

```text
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/apoly-work83-exp98 \
  python experiments/exp98_kernel_gap.py
```

Live results:

```text
exp98:                  124 PASS, 0 FAIL
independent review:     APPROVED; no blockers
post-review replay:     124 PASS, 0 FAIL
manifest SHA-256:       printed by the gate and recorded in audit-4-coverage.md
```

The numeric manifest is intentionally not embedded here: `exp98` hashes this
Work log as one of its four primary artifacts, so doing so would create an
impossible self-referential digest.  The cumulative coverage file is outside
that manifest and records the stable post-promotion value.

Final implementation artifact SHA-256 values are:

```text
apoly/kernel_gap.py:                  073700c359cc93e23780b83018fcb59cf7d6e4cf073d7029e7127df4ae233edc
apoly/kernel_gap_functor.py:          920e6573f0c331c06490c22d6a55bf76e41ab26480ec44cea832d18448b1a7e3
experiments/exp98_kernel_gap.py:      fad2bb3bcc248373f8609ec0eb2d27b4d148406a2eacabb356c9b3974a53279c
```

The predecessor replay is clean: `exp94`, `exp95`, `exp96`, and `exp97`
completed **97/97**, **145/145**, **162/162**, and **146/146** respectively.
The independent experiment author reconstructed the Smith/Hermite and
lattice-membership oracles separately and attacked saturation, torsion,
rational-only lifts, interface mixing, structural move digests, coordinate
types, failed chain and transition squares, stabilizers, label annotations,
FI promotion, basis covariance, Boolean aliases, and the hexagon nonclaim.
The final read-only repository review checked the frozen implementation,
experiment, Work log, and exact Audit-4 scope before approval.

## 9. Exact nonclaims

Vanishing at finitely many bounds does not prove global finite generation.
Nonvanishing against `M_h^seed`, or later against the selected `M_h`,
obstructs only that chosen family.  Even a finite `AllExact` computation does
not refute all finite local presentations: that requires a diagonal family
quantified over every support bound.  Work 83 does not establish
geometric soundness of proposed new schemata.  It also does not establish equality-`Phi`
connectivity, FI functoriality, representation stability, or an unbounded stabilization theorem.

<!-- audit4-review-v1
{"accepted_disposition":"computed","accepted_scope":"the exact finite atlas is computed without an all-size stabilization claim","accepted_statuses":[{"id":"geometry.kernel-gap","status":"computed"}],"artifacts":[{"path":"apoly/kernel_gap.py","sha256":"073700c359cc93e23780b83018fcb59cf7d6e4cf073d7029e7127df4ae233edc"},{"path":"apoly/kernel_gap_functor.py","sha256":"920e6573f0c331c06490c22d6a55bf76e41ab26480ec44cea832d18448b1a7e3"},{"path":"experiments/exp98_kernel_gap.py","sha256":"fad2bb3bcc248373f8609ec0eb2d27b4d148406a2eacabb356c9b3974a53279c"},{"path":"work-83.md","sha256":"a20dfc6020259203dd22b8bf2e93863904c769bf291fa614235359f00ac1ae66"}],"attacks":[{"control":"break the chain square","description":"Reconstructed recompute one integral quotient independently; the registered mathematical control 'break the chain square' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true},{"control":"change saturation","description":"Reconstructed recompute one integral quotient independently; the registered implementation control 'change saturation' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"implementation","passed":true}],"bundle_sha256":"a880a85cee4a064372bfbcfdcf6b1d70f919fa51321e699a42ec84b912971d12","findings":["The exact computed disposition, ordered stable-ID statuses, and Work-83 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"a20dfc6020259203dd22b8bf2e93863904c769bf291fa614235359f00ac1ae66","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":124,"gate":"audit4.exp98","passed":true,"stdout":"Experiment 98 complete: 124 PASS, 0 FAIL\n","stdout_sha256":"33431ecaff04fc41bb3503ba50f5b9e1530b091bffe9bca0dcd1ca8b06c016b4"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:04Z","reviewer":"/root","schema":"audit4-review-v1","work":83}
-->
