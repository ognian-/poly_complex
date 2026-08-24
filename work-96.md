# Work 96 — Typed detector and rescue sieve

Status: complete and independently reviewed; promoted at ledger marker 96;
both the pre-promotion and phase-aware post-promotion replays passed 101/101.

Work 96 spends exactly the fifteen creative research units frozen in Work 79.
Every one of Audit 4 Section 8's ten candidate relations receives its exact
first-map, success, and early-kill contract, at least one typed attempt, an
executable attack, and a six-way disposition.  The final histogram is:

```text
2 proved maps
5 computed maps
1 finite-evidence result
1 conditional bridge
3 exact obstructions
3 rejected type mismatches
```

The creative lane produces one genuinely new central detector:
`matroid-2`, the face-composition represented-matroid shadow of the Work-87
profile theorem.  It is the sole successful new central detector, but it does
not alter the frozen move presentation, discharge `(GK)`, or change an earlier
verdict.  The theorem/ledger promotion set is empty and there are zero prior-
verdict updates.

Equivalently: there are zero theorem/ledger promotions, zero prior-verdict
updates, and the new detector does not discharge `(GK)`.

Artifacts:

- `apoly/fiber_detector_sieve.py` — exact Section-8 register, fifteen unit
  builders, typed witnesses, six-way dispositions, source bindings, attacks,
  and the aggregate sieve;
- `experiments/exp111_fiber_detector_sieve.py` — independent reconstruction,
  source/register checks, fully resealed mutations, phase-aware ledger checks,
  and the Audit-4 predecessor sweep; and
- this Work log.

## 1. Frozen research contract

The production artifact pins the complete `audit-4.md` bytes and serializes
all ten rows of its creative register.  A row contains:

- its exact relation name and owner unit IDs;
- the repaired question;
- the first required map;
- the success signal; and
- the early kill signal.

The fifteen owner IDs occur exactly once:

```text
assoc-1 assoc-2 share-1 pit-1 pit-2
squier-1 squier-2 fi-1 mono-1 mono-2
spatial-1 kz-1 hh-1 matroid-1 matroid-2.
```

Every unit stores the digest of its register row and three separate outcome
strings: what happened to the first map, whether the registered success signal
was met, and whether the kill signal fired.  This matters because Work 79's
generic `ResearchUnit` record freezes owners, objectives, budgets, and attacks
but does not itself contain Section 8's relation-specific three-column
contract.

The source layer has fifteen exact static Python pins, covering the consumed
parts of Works 65, 69--72, 74--77, 79--80, 83, 87, and 90--91.  All five pin
fields—identifier, module, artifact path, SHA-256, and role—are bound both by
the standalone verifier and the aggregate digest.

Work 95 is now bound by `Work95ReviewedBinding`.  Its builder stores literals;
it does not derive its certificate fields from the currently imported modules.
The verifier separately requires the exact repository paths, recomputes both
source hashes, rebuilds both occurrence certificates and the labelled
campaign, and checks all five live values against these frozen constants:

| consumed Work-95 value | frozen SHA-256/digest |
|---|---|
| `apoly/polygraphic_resolution.py` | `e4124778c061b0193ecece13bab3e86b49151bd3eaf767e04861228fa0446343` |
| `apoly/labelled_rewrite_functor.py` | `96979d812be06c8304919d126c7f119f09073346bb7e6dff08400921a711c3e6` |
| `P_AC` occurrence certificate | `198767fcf1a5fee21a93366d444f859e57c37b68b1f3538fbf4f564ac3ccf4f7` |
| `G_total` occurrence certificate | `d7e855c9284af572a3a84939c57232c0c2a3442f4ddb3866a9466bd6aab48aae` |
| labelled-functor aggregate | `26c4637acc7e6bae328acf8adf9bc9b921a9b5d29b6421e77aca203f0cd8b7a4` |

The phase marker is exactly
`independently-reviewed-and-promoted-work95`.  The ledger is at marker 95 and
the final gate freezes the complete Work-0--95 ledger and artifact prefix.
The three consuming unit records use the single canonical source label
`work95-reviewed`: `squier-2`, `fi-1`, and `mono-2`.  No provisional Work-95
source label survives in the finalized package.
The final `exp111` check count remains fixed at 101.

## 2. Complete disposition table

| unit | disposition | first-map result | success / kill result |
|---|---|---|---|
| `assoc-1` | computed map | modified Work-69 cellular-to-defect map; no `Gap_(b,I)` map | raw/compressed image is nonzero, minimal image is zero; the local encoder is absent |
| `assoc-2` | computed map | modified chosen-root/site pentagon-to-hexagon cellular map | cellular and defect squares pass; root/site erasure and the missing `Gap` encoder stop the original proposal |
| `share-1` | proved map | modified general charged `CircuitMacroball -> Macroball` expansion; it is not size-preserving | evaluator and occurrence squares pass; incompatible size conventions and the fanout countercontrol block a path bound |
| `pit-1` | exact obstruction | the polynomial-output flat encoder is refuted | the all-`n` active-face theorem fires before move compatibility is relevant |
| `pit-2` | conditional bridge | modified succinct `CircuitMacroball` encoder/evaluator | the implication activates under six named premises; moves, lifts, kernel completeness, and certificate bounds remain absent |
| `squier-1` | finite evidence | no natural family map; one ground occurrence loop only | the class is primitive in the unfilled fixture; no schematic persistence follows |
| `squier-2` | exact obstruction | no inclusion natural in labels/contexts relative to every filler | the exact admitted `Gamma_AZ_comm` filler kills the ground class |
| `fi-1` | proved map | the finite-pointed-set relabelling functor is constructed | generic identity, composition, and both chain squares pass; invalid noninjections are rejected |
| `mono-1` | computed map | modified realization-fibre local system, not an `M_total` generator functor | fixed-`Phi` holonomy changes and the Legendre intertwiner is exact; generator naturality is absent |
| `mono-2` | rejected type mismatch | no common realization object or geometric-generator functor | the chart/potential trials supply no genuine intertwiner |
| `spatial-1` | exact obstruction | no framed-flow or Burnside attaching object | the complete current-input audit stops at chain and homology data |
| `kz-1` | computed map | modified Legendre Gauss--Manin/hypergeometric realization, not KZ conformal blocks | exact generator matrices intertwine; categorical connection/tensor data are absent |
| `hh-1` | rejected type mismatch | no degree-preserving cochain map from `M_total` deformations | the candidate `HH3` class is zero and the endpoints mismatch |
| `matroid-1` | rejected type mismatch | no natural Work-77 rigidity encoder to macroballs or flip cycles | representation dependence kills the proposed Hodge/rigidity bridge |
| `matroid-2` | computed map | every semantic face maps to `(1,#ONE vertices)` through the Work-87 profile | all frozen schemas conserve the represented matroid and `K0/G(empty)` are separated by ranks `1/2` |

The descriptive dispositions do not become new theorem-ledger status values.
They are payload inside the single computed Work-96 record.

## 3. Associahedral lane

`assoc-1` replays the actual Work-69 degreewise maps.  From the rank-eight
hexagon cycle lattice their images have ranks

```text
raw occurrences       8
compressed defects    3
minimal coordinates   0.
```

This is an executable map, not a dimension analogy, but its target is the
historical defect-syzygy presentation rather than an interface-local
`Gap_(b,I)`.

`assoc-2` gives the discarded family idea a narrower viable target.  The
rooted pentagon with marked edge `(0,1)` and insertion site `2` maps to the
fixed-diagonal hexagon facet.  The exact `F0,F1,F2` ranks are `5,5,1`; the
cellular square, potential shift, and defect naturality all pass.  Moving the
site changes the fixed diagonal and relabelling, while changing the root
changes the rooted word.  Hence neither datum may be erased.  This is a
chosen-root/site adjacent-polygon map, not an unchosen family and not a map to
the Work-83 gap.

## 4. Sharing and PIT

The `share-1` rescue uses Work 91's total exact forgetful construction for
every validated `CircuitMacroball`:

```text
shared semantic DAG
  -> expand every integer coefficient into charged unit occurrences
  -> Work80.G
  -> ordinary Macroball.
```

Both evaluation and the `U(G(a))=a` occurrence square commute.  In the `p_3`
control, `9` reachable node records and `5` operations expand to `8` active
faces.  Work 74's recursive extended formulation is separately typed.  The
fanout attack still loses four Newton vertices under a naive shared
projection.  Thus proof-DAG, extended-formulation, operation, face, and move-
distance sizes are not identified.

The two PIT units take different exits.

- `pit-1` uses the exact all-`n` theorem for
  `p_n=product_i(1+x_i)`: source records grow as `3n`, while every unchanged
  flat target commuting with evaluation has at least `2^n` active faces.
  This is an exact obstruction to polynomial output in that target.  A finite
  cutoff is explicitly rejected as a substitute for the asymptotic theorem.
- `pit-2` retains the succinct syntax.  `CircuitMacroball` has exact
  evaluation and a charged forgetful expansion.  The reduction to geometric
  connectivity remains conditional on six named facts.  The current evidence
  supplies typed succinct encoding, evaluation, and polynomial encoded-object
  size, but not sound local moves/lifts, target kernel completeness, or a
  polynomial verifiable path bound.  Starting from all six assumed premises
  activates the implication; deleting even one deactivates it.

Work 74's scalar PIT/kernel interreductions are retained as positive controls
in both records.  They do not manufacture geometry or connectivity.

## 5. Squier and labelled-functor lane

The Work-72 ground loop has `H1 = Z`, primitive separator pairing `+/-1`, and
fundamental group `Z`.  This earns only finite evidence.  Attaching the exact
admitted `Gamma_AZ_comm` filler changes the ground `H1` rank from `1` to `0`,
so the proposed persistent tower is stopped before any claim of label/context
naturality.

The separate `fi-1` unit succeeds.  Work 95's exact `FI_*^str` construction
has generic identity, composition, and both chain-naturality laws.  The
basepoint is inert and noninjective active-label maps fail at construction.
The result neither upgrades the old Work-73 tower nor proves finite generation
or representation stability.

## 6. Realization, spatial, KZ, and deformation lanes

The realization-space local system is a genuine computed detector on its own
typed fibre.  Its fixed-`Phi` loop changes the projective-homology refinement,
and the exact Legendre intertwiner relates the two rank-two local systems.
There is still no functor natural on every `G_total` generator; the direct
monodromy-to-geometric proposal is therefore rejected in `mono-2`.

`spatial-1` records an exact *current-input debt*, not a universal no-go
theorem.  Work 75 supplies filtered chain complexes and homology profiles but
none of the required moduli spaces, boundary-stratum compositions, embeddings,
framings, Burnside correspondences, coherent 2-isomorphisms, or applicable
realization data.  Toggling a spectrum flag without those inputs is rejected.

`kz-1` preserves the failed categorical KZ boundary while rescuing the exact
smaller theorem.  The Legendre Picard--Fuchs system, three puncture monodromy
matrices, and nonidentity integral conjugacy give a Gauss--Manin/
hypergeometric realization of the Work-65 local system.  No KZ conformal-
block space, monodromy tensor functor, or tensor compatibility is supplied.

`hh-1` is a type mismatch rather than an `M_total` obstruction.  The
quantum-plane `HH2` class and square cochain are nonzero, but the displayed
`HH3` obstruction class is zero.  More basically, there is no degree-
preserving cochain map from presentation deformations of `M_total` to that
Hochschild complex.

## 7. Represented-matroid detector

The original Work-77 rigidity-to-associahedron proposal remains ill-typed.
`matroid-1` cannot construct a ground-set-to-flip-cycle map natural in
represented-matroid morphisms, and rank coincidences do not recover the
missing Koszul direction.

`matroid-2` succeeds after changing the encoder.  For every semantic face
`f`, define the rational column

```text
c(f) = (1, number of ONE-labelled vertices incident to f).
```

The multiset of second coordinates factors through Work 87's oriented face-
label-cycle profile.  Every `M_v` occurrence fixes the semantic boundary
literally.  Every `E_geom` occurrence is a total label- and oriented-face-
preserving cellular isomorphism.  Therefore the represented matroid is
conserved up to ground-set relabelling along every path in the exact frozen
grammar.

For the decisive equal-`Phi` endpoints, the serialized matrices are

```text
K0:
  [1 1 1 1]
  [0 0 0 0]       rank_Q = 1

G(empty):
  [1 1 1 1]
  [2 2 1 1]       rank_Q = 2.
```

Changing one `ONE` endpoint label to `ZERO` changes the matrix, so the
face-label mutation attack cannot retain the old represented matroid.  This
is an exact, all-schema detector and a useful compression of the existing
Work-87 separator.  It is not the Work-77 Hodge/rigidity construction, not a
classification of represented matroids, and not a new proof of `(GK)` beyond
the already frozen Work-87/88 negative result.

## 8. Fail-closed controls

The public verifier requires exact types before equality or nested verifier
calls.  In particular it rejects fully resealed replacements of:

- a `DetectorWitness` by an equality/verifier duck;
- a `DetectorUnitResult` by a duck inside the aggregate;
- a static source pin or any of its five fields;
- the reviewed Work-95 binding, including fully resealed source-hash,
  certificate/aggregate-digest, and phase-rollback mutations;
- a Section-8 register row, criterion string, or whole register;
- a unit's recorded first-map/success/kill outcome;
- a shape-valid endpoint matrix;
- a disposition, attack result, central-effect field, unit order, or
  theorem/ledger promotion list.

The aggregate distinguishes four sets:

```text
typed diagnostic maps             7 units
successful central detectors      {matroid-2}
theorem/ledger promotions          empty
prior-verdict updates              empty.
```

The first line is a six-way classification count.  Only the second line is a
new detector affecting the central vocabulary.  Neither of the last two
lines is inferred from it, and no unit changes `M_total` or discharges `(GK)`.

## 9. Verification state

The reviewed Work-95 dependency is frozen at ledger marker 95.  A lightweight
finalization replay passed the exact-path binding, both occurrence
certificates, the labelled aggregate, the complete Work-96 sieve, all fifteen
builders, the `2/5/1/1/3/3` histogram, and the four fully resealed Work-95
source/certificate/phase mutations without starting the expensive predecessor
sweep.  The frozen Work-95 binding digest is
`53713b6f360bf65b54333830587186c06fdd2ba1ef0570b4d3899c130e299310`;
the finalized Work-96 aggregate digest is
`3a58db19418e9eb08587be492eebe5704ad432eed0d61d13c272f9c23ae2b454`.
The three source-tuple-dependent unit digests are
`3f668c905bdd46621ef3fa823f47b58941b2c5bfa4b2f2d236c1db063b1f5c17`
for `squier-2`,
`9d79d95ed7622d1c99ed332ff496c95e252a7efd0c4203cdf6efccdb7ee50d36`
for `fi-1`, and
`003e85f55aa53721aebaea3eeb1ef09b83f6b15d421b8fad830add03268995fc`
for `mono-2`.

The finalized production and gate SHA-256 values are
`de74054c6825fe587bce70192f6b89e7d567fe785f2d68d0f771447e560ae717`
and
`7e55cc4987f16a11f9edfda490ce352cc9357c1510a68f03b36b1e284207075f`.
The Work log is excluded from its own embedded hash statement and is hashed by
the gate and final attestation.  The no-argument `exp111` remains fixed at 101
top-level checks and replays every Audit-4 predecessor from `exp94` through
`exp110`.

The no-argument pre-promotion replay completed **101 PASS, 0 FAIL** under the
exact pinned Python 3.11.15, SageMath 10.7, Singular 4.4.1, Regina 7.4.1, and
Lean 4.33.0 environment.  It replayed every Audit-4 predecessor from `exp94`
through `exp110`, including their required nested predecessor sweeps, without
a cached-result or timeout shortcut.  The artifact and aggregate hashes
printed by that run agree exactly with the frozen values above.

Independent continuation reviewer `/root` inspected the original checkpoint
before any source or ledger edit, reconstructed the Work-95/96 phase boundary,
verified all seven frozen AST bindings under Python 3.11, rebuilt all 8,745
Lean jobs, and ran the complete 101-check gate.  The review accepted the exact
`2/5/1/1/3/3` disposition, the sole `matroid-2` central detector, every
fail-closed mutation, and the zero theorem/ledger-promotion, prior-verdict, and
`(GK)`-discharge claims.  Promotion changes only
`geometry.detector-sieve`.  The phase-aware post-promotion replay then
completed **101 PASS, 0 FAIL** under the same pinned environment.  It accepted
the exact marker-96 payload and artifact row and again replayed every Audit-4
predecessor through `exp110`; no Work-97 or capstone row was promoted.

## Recommended next scope

Proceed to **Work 97, geometric `UAPoly` disposition**.  Propagate Work 88's
exact branch to the induced map

```text
pi0(M_total) -> im(Phi),
```

using the certified `K0/G(empty)` witness on the negative branch.  Report
Work-94 double coherence, globular coherence, and finite derivation type
separately; none is a premise for the set-level noninjectivity result.  The
new `matroid-2` detector may be recorded as a compact shadow of the decisive
Work-87 invariant, but it must not replace that certificate or broaden the
quantifiers.  Work 97 should continue to exclude `CircuitMacroball`, braided/
ribbon syntax, and arbitrary PL complexes unless separate comparison maps are
constructed.

<!-- audit4-review-v1
{"accepted_disposition":"computed-detector-sieve","accepted_scope":"all fifteen preregistered detector/rescue units have exact dispositions; matroid-2 is the sole new central detector shadow and promotes no theorem","accepted_statuses":[{"id":"geometry.detector-sieve","status":"computed"}],"artifacts":[{"path":"apoly/fiber_detector_sieve.py","sha256":"de74054c6825fe587bce70192f6b89e7d567fe785f2d68d0f771447e560ae717"},{"path":"experiments/exp111_fiber_detector_sieve.py","sha256":"7e55cc4987f16a11f9edfda490ce352cc9357c1510a68f03b36b1e284207075f"},{"path":"work-96.md","sha256":"8df7717abbd2e4ed4c0cefbc1b7ffd4f4e57785d3120d807d861d38bd36ca200"}],"attacks":[{"control":"compose matroid-2 to the Work-87 profile","description":"Reconstructed compose every promoted detector and break naturality; the registered mathematical control 'compose matroid-2 to the Work-87 profile' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true},{"control":"forge a ledger promotion","description":"Reconstructed compose every promoted detector and break naturality; the registered implementation control 'forge a ledger promotion' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"implementation","passed":true}],"bundle_sha256":"5b4eb949b789655ae672dc2922226b97603f2f5da62779353e60ecb08cb12ef9","findings":["The 2/5/1/1/3/3 detector accounting, seven typed maps, sole matroid-2 central shadow, and empty promotion/update/GK-discharge fields were independently reconstructed from all fifteen exact units."],"independent":true,"prefix_sha256":"8df7717abbd2e4ed4c0cefbc1b7ffd4f4e57785d3120d807d861d38bd36ca200","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":101,"gate":"audit4.exp111","passed":true,"stdout":"SUMMARY: 101 PASS, 0 FAIL\n","stdout_sha256":"992116998d08d6b77f969cf1540690ed6f255320ccdbac69c16680405f51e5f2"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:17Z","reviewer":"/root","schema":"audit4-review-v1","work":96}
-->
