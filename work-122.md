# Work 122 — counterexample-corrected Z22 interaction atlas

Work 122 closes the all-zero collared Z22 scope only at the strongest level
the exact data support.  The proposed identity/square/pentagon trichotomy is
false on arbitrary admitted carriers.  This work preserves executable
counterexamples, replaces overlap heuristics by exact residual replay and a
bounded five-cycle search, and promotes the complete fixed Work-115
reverse-collared hexagon as a literal `14/42/3/6` presentation.  It does not
claim arbitrary-carrier occurrence completeness.

The focused release gate is Experiment 137.  Its ordinary and genuinely
fresh external-cache executions each finish `135 PASS, 0 FAIL`;
independent semantic and formal lanes pass after the repairs below.

## 1. Why the proposed trichotomy fails

Coinitial moves cannot be classified from the cardinality of their selected
face intersection alone.  Admission guards see created diagonals and the
complete proof-relevant occurrence payload.

Three exact fixtures make the obstruction explicit.

1. On the all-zero bipyramid with four equatorial vertices, one geometric
   diagonal has four admitted ordering/schema payloads but only two exact
   targets.  “Same branch” is therefore not the same as “same occurrence”.
2. The coinitial diagonals `(2,3)` and `(3,4)` have disjoint selected face
   supports, yet both create `(0,1)`.  Each prospective residual is rejected,
   so disjoint support does not manufacture a Peiffer square.
3. On a fixed six-vertex sphere, `(1,3)` and `(1,4)` share one selected face,
   but the complement edge `(2,5)` blocks the prospective pentagon.  The
   exact five-vertex search finds zero proof arms and zero state cycles.

These are retained positive counterexamples, not merely missing test cases.

## 2. Exact executable classifier

`enumerate_z22_occurrences` visits every semantic edge of one supplied
carrier in both orders and both Z22 schemas.  It stores accepted occurrences
and rejected candidates separately, with exact runtime types and replayable
digests.  `classify_z22_pair` then partitions a verified coinitial pair into
the following exhaustive executable taxonomy:

```text
exact identical occurrence
same branch / equal target
same branch / distinct target
disjoint / literal Peiffer square
disjoint / competing created diagonal
disjoint / residual blocked
disjoint / residual targets distinct
one shared triangle / one exact five-cycle
one shared triangle / multiple exact five-cycles
one shared triangle / no exact five-cycle
unexpected or malformed
```

The classifier replays both residual orders when they are meaningful.  A
one-triangle overlap launches a bounded search for all simple length-three
positive Z22 paths from the left target to the right target whose moves stay
on the exact five local vertices.  Proof arms and distinct state cycles are
counted separately.  This is an exact bounded algorithm, not a confluence or
arbitrary-carrier completeness theorem.

## 3. The fixed Work-115 pentagons

For the six pentagonal faces `(0,2,3,5,6,8)`, the search retains the expected
Work-115 atlas arm exactly once.  The exact proof-arm counts are

```text
(8, 16, 8, 8, 8, 16),
```

while the distinct state-cycle counts are

```text
(1, 2, 1, 1, 1, 2).
```

Thus facets `(0,3,5,6)` have one state cycle and facets `(2,8)` have two.
None has a unique proof arm: order and schema data remain visible even when
the intermediate state sequence agrees.  Work 122 records the expected arm
as membership in the complete bounded arm set, not as a false uniqueness
claim.

## 4. Strongest complete subpresentation

The promoted concrete scope is the fixed Work-115 reverse-collared labelled
hexagon.  Python independently replays its exact data:

```text
14 objects
21 undirected edge slots
42 directed arrows
3 square faces
6 pentagon faces
```

All nine face boundaries are literal closed positive words in the frozen
edge order.  Completeness is asserted only for this fixed atlas.  The finite
panel is not a census of all admitted carriers, and the historical `18 x 18`
budget or Work-115 number `649` is not used as a realized occurrence count.

## 5. Lean adapter and supplied-face quotient

`EnvLean/Z22InteractionAtlas.lean` contains two deliberately separate
constructions.

The first is a literal finite adapter: `Fin 14` vertices, `Fin 21 x Bool`
directed arrows with involutive reversal, the exact endpoint table, nine
closed face cycles, and a `FiniteFacePresentation` with exactly three squares
and six pentagons.  No theorem identifies these tables with semantic Z22
occurrences on arbitrary carriers.

The second is generic.  An `ExplicitSymmetricFacePresentation` supplies
actual typed parallel face cells over any Work-121 symmetric literal
presentation.  The augmented cell type is the sum of the two inverse-bigon
constructor schemas and the supplied face type.  Consequently endpoints
alone still create no cell.

Lean constructs the actual `CategoryTheory.Quotient`, proves supplied-face
and inverse-bigon soundness, and proves mapped registered reversal is the
formal inverse.  The coefficient, normal-coordinate, and selected functors
descend uniquely; both natural-isomorphism families, the choice diagram,
constant diagram, and natural trivialization descend as well.  The
coefficient factorization, categorical component equivalence, and transported
normal and selected maps on components remain equal to `c`.  Selected maps
are independent of the chosen section.  Noninjectivity and nonbijectivity
retain `UniformResidualStabilization` and a supplied `SemanticPhiImage`.

The eleven printed declarations use only kernel-checked dependencies:
`work115Atlas_face_cycles_closed` uses `[propext]`; the other ten use exactly
`[propext, Classical.choice, Quot.sound]`.  The final source contains no
`native_decide`, `sorry`, `admit`, custom axiom, `unsafe`, explicit `opaque`,
or `partial` declaration.

## 6. Source and executable commitments

```text
apoly/z22_interaction_atlas.py
  1056b5966628ce827518aeee333404284ddc1a709c86419b6413e00dd72f1bff
env-lean/EnvLean/Z22InteractionAtlas.lean
  90669e55f1c646bc7367bf5fc66530428964a8318e4d5186b88af3ff4cb79425
experiments/exp137_z22_interaction_atlas.py
  2d655590938f09f9f4d1741f4f5ea22b84bcb0fde8d8282052b39b8811623fb1
```

```text
counterexample suite
  7e20e904dadef996553e2606ed25516ef0379fea5abe7de413294a0a0a2bf774
fixed pentagon panel
  a86a01fc9729bdd56363c80ac95f1f5cd6e5682714ba8d7d47a7ecf058dd39ac
fixed atlas seam
  b5b8a8fbb71b0a738f26c3476da99869c7e81c10f5c05d393500170662256ecb
report
  0d294a03546779972c80312ac37f90263552d35e738f14c088799b01000e3936
```

The report carries ten live direct pins, including the committed Work-121
runtime and Lean sources and the Work-122 Lean source.  Work-121's complete
transitive pin chain is replayed as well.  The integration and concrete Lean
adapter flags are true, while finite-panel universality, arbitrary-carrier
coverage, and global square/pentagon schema flags remain false.

## 7. Review cycle and repaired blockers

1. The proposed overlap-cardinality trichotomy was refuted by exact disjoint
   and shared-triangle counterexamples.  The result was narrowed to an exact
   executable taxonomy plus the strongest complete fixed atlas.
2. The first pentagon detector followed only a preferred pair of residuals
   and a closer.  It was replaced by the complete bounded length-three search
   on the five local vertices.
3. The first report conflated proof arms with distinct state cycles.  Both
   multiplicities are now stored and independently pinned.
4. A fixed pentagon can have several exact proof arms even when its state
   cycle is unique.  The expected Work-115 arm is now asserted to occur
   exactly once in the complete arm set, not to be the only arm.
5. Phase 1 intentionally carried no Work-121 pin or categorical integration
   claim.  Phase 2 imports and replays the committed Work-121 lineage and
   binds the repaired Work-122 Lean adapter.
6. Twelve finite-table proofs initially used `native_decide`.  All were
   replaced by kernel `decide`; the isolated rebuild is faster and has no
   generated native-decision axioms.
7. The twelve digest-bearing verifier classes initially guarded their digest
   fields but not their own runtime class.  Every verifier now rejects a
   subclass before cache access, and the gate attacks every surface.
8. A zero-arm five-cycle search initially trusted its two branch digests on a
   warm cache path.  A mutated, invalid branch carrying a stale digest could
   therefore reuse the cached search.  Search verification now validates both
   exact coinitial Z22 branches and statically replays the search before cache
   access; the cache also retains and exact-compares both full branch inputs.
   The gate freezes both cold and warm invalid-branch controls, together with
   re-signed `bool`/`int` type-confusion attacks on zero counts and indices.

## 8. Exact boundary retained

Work 122 does not prove any of the following:

- occurrence completeness for arbitrary admitted carriers;
- that overlap cardinality determines a filler;
- a global Z22 square or pentagon schema;
- a semantic identification of the literal finite Lean table with every
  executable Z22 occurrence;
- uniqueness of pentagon proof arms or state cycles;
- vertical, wallet, structural, Z13, or Z31 interaction completeness;
- equality of proof-relevant two-cell derivations;
- a three-cell, arbitrary interchange, or global double/globular coherence;
- convergence or finite derivation type.

The next stage uses all nine fixed face cells exactly once to attach one
separately bounded three-cell.  It may not turn this finite atlas into a
global coherence theorem.
