# Work 93 — Mixed completion and the rewrite/equation square atlas

Status: complete and independently reviewed after scoped repair.

Work 93 constructs the candidate square atlases for the exact Work-92
presentation `P_AC=(R,E,S)` and the exact final Work-85 presentation
`G_total`.  A checked boundary and an attached filler are different machine
types throughout.  Equal endpoints, deterministic normalizations, integral
homology, and fundamental-group regressions never create a filler by
themselves.

The AC result is intentionally split.  The literal generator cuts have exact
boundary inventories, but forward commutativity still has the schematic
two-cycle `a+b -> b+a -> a+b`.  Thus oriented-`E` termination and convergence
fail, while `E`-normalization and diconvergence remain unavailable.  The
finite cuts cannot be promoted to all `E^top-R-E^top` prefixes or to a
coherent extension `S(E)`.

The geometric split is sharper because the frozen Work-85 result is

```text
M_h = empty,    M_total = M_v.
```

Horizontal/horizontal and `M_v/M_h` families are therefore exactly vacuous.
The vertical family is not vacuous: one fully certified `2 -> 3` / `2 -> 3`
interchange square is retained as a bounded regression witness.  It is not
occurrence-complete for all vertical criticals.

Artifacts:

- `apoly/ac_modulo_squares.py` — raw AC critical boundaries, prequotient orbit
  records, constructor-indexed Peiffer boundaries, typed open interaction
  residuals, equation-action shells, prerequisite ledger, and the Work-72
  inclusion/collapse comparison;
- `apoly/geometric_interchange.py` — the frozen geometric family census,
  certified vertical square, structural roundtrip boundaries, and the exact
  unavailable `P_AC -> G_total` comparison;
- `env-lean/EnvLean/ACModuloSquares.lean` and
  `env-lean/EnvLean/GeometricInterchange.lean` — typed boundaries, separately
  indexed fillers, schematic interchange, exact vacuity, and the failed
  oriented-equation prerequisite;
- `experiments/exp108_ac_modulo_squares.py` — independent raw-overlap,
  integral, carrier, path, malformed-input, and focused-Lean checks; and
- this Work log.

## 1. The AC boundary census

The AC atlas has six separately dispositioned families:

| family | constructed boundaries or shells | supplied fillers | exact scope |
|---|---:|---:|---|
| strict `S/S` | 5 | 0 | every literal nonvariable overlap of the four raw `R` generators |
| mixed `S/E` | 22 | 0 | every literal nonvariable `R`/forward-`E` overlap in both orders |
| internal `E/E` | 12 | 0 | every literal nonvariable overlap of four forward-`E` generators |
| Peiffer/interchange | 32 | 0 | all `2 x 4 x 4` constructor/ordered-primary rows at sibling children of symbolic ADD and MUL contexts |
| equation action `E semidirect Gamma` | 20 | 0 | the `5 x 4` strict-boundary/equation dependency table |
| selected Work-72 fixture | 1 | 1 | only its three-vertex ground complex |

The 5 and 22 rows consume Work 92's independently generated branchings.  Each
initial peak retains its exact source, two corners, typed first edges,
occurrence/unifier digest, and two normalization routes to one literal target.
The routes are endpoint paths, not fillers.

The 12 internal-equation rows are rebuilt directly from standardized-apart
equation schemas.  Robinson unification visits every nonvariable raw address.
Both forward equation branches are then completed in the groupoidal `E^top`
closure to the same AC representative.  This uses the proved groupoid
compiler and makes no oriented-normalization claim.

Every strict, mixed, and internal-equation row stores its raw member map and
stabilizer before quotient.  At this cut the action is the identity on the
literal indexed occurrence, the stabilizer is exactly `{identity}`, and
`quotient_taken = false`.  No representative is allowed to stand for a
larger unproved orbit.

## 2. Symbolic Peiffer boundaries and equation-action shells

For each binary constructor (ADD and MUL) and each ordered pair of primary
schemas, use independent generic substitutions in the left and right
children of that symbolic constructor context.  The two paths

```text
left step; right step       and       right step; left step
```

contain two genuine contextual `S` edges and have literally equal endpoints.
This proves the exact sibling-occurrence boundary scheme for all
`2 x 4 x 4 = 32` constructor-indexed rows, with 16 ordered pairs in each
constructor bucket.  The constructor tag, literal ADD/MUL root, contextual
frame order, both proof paths, and boundary digest are all retained.

Three remaining interaction scopes are explicit typed, fail-closed residual
records:

- arbitrary outer contexts require typed whiskering on complete two-route
  boundaries plus an occurrence-completeness proof;
- `E^top`-conjugated Peiffer interchange requires explicit prefixes and
  suffixes on all four sides and completeness under the nonnormalizing
  equation action; and
- resource naturality requires typed copy/erase/swap paths and naturality
  cells for their contextual rewrite/equation interactions.

Each residual has nonempty required-data fields, an empty constructed-boundary
registry, `not-established` completeness, `occurrence_complete = false`, and
`filler = none`.  Thus the exact 32-row sibling cut does not classify nested
occurrences, arbitrary enclosing context words, `E^top` conjugation, or
resource-management interactions.

The equation-action layer is kept one dimension higher.  For each of the five
strict candidate boundaries and four equation generators, its shell records
the required source-whiskered `Gamma`, target-whiskered `Gamma`, and Peiffer
faces.  Since no strict `Gamma` filler has been adjoined, all 20 shells have

```text
gamma_filler_available = false,
shell_closed = false,
filler = none.
```

This is an exact residual-family table, not a failed endpoint join and not a
silently partial higher cell.

## 3. The theorem prerequisites fail where they are consumed

The Work-92 commutativity witness uses two forward instances and is a literal
directed cycle.  The Work-93 prerequisite table therefore records:

| prerequisite | disposition | consequence |
|---|---|---|
| oriented-`E` termination | failed by exact witness | no oriented normalization theorem |
| oriented-`E` convergence | failed by the same witness | no diconvergence deduction |
| `E`-normalizing `P_AC` | not established | coherent-confluence-modulo theorem unavailable |
| diconvergence | not established | unrestricted completion unavailable |
| coherent extension `S(E)` | not constructed | equation-action shells remain open |

Symmetric `E^top` canonicalization remains proved and useful for typed paths.
It is not relabelled as any failed premise in this table.

## 4. Work 72 is omitted historically, not intrinsically unfillable

The old three-vertex fixture includes literally into the repaired bounded
atlas on all vertices and edges.  Its old cell map is empty.  The usual raw
four-sided square is also compared explicitly with the three-edge CW model:
the identity side maps to the zero chain, while the other three sides map to

```text
z = (1,-1,-1).
```

Thus the implementation retains both an inclusion and the historical
identity-side collapse rather than identifying the two models by prose.

The integral matrices are recomputed:

```text
        [ -1  -1   0 ]                  [  1 ]
d1  =   [  1   0   1 ],    d2(new)  =  [ -1 ].
        [  0   1  -1 ]                  [ -1 ]
```

The vector `z` is primitive, `d1 z = 0`, and it is exactly the new `d2`
column.  Consequently its image under inclusion into the repaired disk is
zero in homology:

```text
H1: Z -> 0,       selected pi1: Z -> 1.
```

A doubled fake attachment still leaves `H1 = Z/2`.  Production constructs
that doubled proof complex and sends it through the exact integral homology
engine; Experiment 108 independently solves for the relation coordinate and
checks its Smith invariant and maximal-minor gcd are both 2.  These are
integral and selected nonabelian regression checks.  They neither replace a coherent-
extension theorem nor say that the old loop was intrinsically unfillable.
Only the explicit bounded `Gamma_AZ,comm` is entered in the filler table.

## 5. The frozen geometric family census

The final presentation binds the reviewed Work-85 digest

```text
M_total = 9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8.
```

It has four vertical schemas, no horizontal schemas, and two ground
structural reindexing generators.  Every required family remains visible:

| family | schema pairs | constructed boundaries | disposition |
|---|---:|---:|---|
| vertical/vertical | 16 | 1 | bounded witness only; residual overlaps open |
| horizontal/horizontal | 0 | 0 | exact vacuity from `M_h = empty` |
| `M_v/M_h` | 0 | 0 | exact vacuity from `M_h = empty` |
| structural/move | 8 | 0 | not established |
| Peiffer/interchange | 16 | 1 | the same bounded vertical witness only |
| equation coherence | 2 | 2 | exact for the two-generator ground `E_geom` registry |

The pair counts are schema-level Cartesian products, not claims that every
pair overlaps.

The nonvacuous square begins at the canonical certified fibre over a labelled
tetrahedral semantic sphere.  An exact search selects the first two guarded
`2 -> 3` occurrences that commute literally.  The record contains:

- both sites, inverse sites, changed stars, and effective-link guard digests;
- source, left-corner, right-corner, and terminal certified carrier states;
- both two-edge forward vertical-path certificates;
- both two-edge reverse paths;
- exact oriented-boundary and inert-decoration/semantic-`Phi` preservation;
- the explicit absence of label substitutions; and
- `occurrence_complete = false` and `filler = none`.

It is a genuine geometric interchange boundary, not a scalar defect
telescope and not a classification of all `M_v/M_v` critical occurrences.

## 6. Structural equations and the missing action on moves

The two frozen `E_geom` generators are literal inverses in the ground
regression category.  Work 93 constructs both composable roundtrips and places
beside each the explicit identity path.  The endpoints agree while the path
tuples differ.  No equation-coherence filler is inferred.

There are `4 x 2 = 8` formal structural/move schema pairs, but the frozen APIs
do not supply a typed action of a ground semantic reindexing on a certified
carrier occurrence.  Those eight obligations therefore have no constructed
boundary and remain nonschematic.  This is not called a naturality failure:
the naturality square has not yet been typed.

Horizontal/horizontal and `M_v/M_h` rows are vacuous only for the exact empty
Work-85 manifest.  They say nothing about the revised collared horizontal
schemas retained as future rescue directions in Work 85.

## 7. No map is inferred from shared vocabulary

The comparison record binds the exact `P_AC` and `G_total` digests but has

```text
object_map = empty,
generator_map = empty,
naturality_squares = empty,
complete = false,
transfer_claim = false.
```

A typed object map from raw arithmetic terms to certified geometric objects,
images of every `R`, `E`, and `S` generator, and naturality squares are all
missing.  In particular, the shared words “horizontal,” “interchange,” and
“coherence” provide no typed generator map and transport no conclusion.

## 8. Formal artifacts

`EnvLean.ACModuloSquares` defines proof paths with separate `E^top` and `S`
constructors, square boundaries as two typed paths, and fillers as a separate
type indexed by a boundary.  It proves generic ADD and MUL sibling Peiffer
boundaries and equation-interchange boundaries, stores the three unresolved
interaction families without filler data, types the bounded Work-72
attachment separately, rejects a doubled integral column, and re-exports the forward-`E`
non-well-foundedness theorem at the normalization prerequisite.

`EnvLean.GeometricInterchange` defines four-edge vertical square boundaries
and separately indexed fillers.  It constructs reverse routes from the four
typed occurrences, proves horizontal/horizontal and vertical/horizontal
vacuity for `ULift Empty`, and replays the four-schema inverse-closed Work-82
registry.

There is no custom axiom declaration, `sorry`, or admitted placeholder.
Focused compilation reports no axioms for the Peiffer and equation-boundary
constructors or the failed normalization premise.  Some supporting equality
and inverse-replay theorems inherit only the standard Mathlib dependencies
already visible in their source modules.

## 9. Adversarial gate

Experiment 108 independently reconstructs the 12 raw `E/E` overlaps, the
complete 32-key ADD/MUL sibling set and literal context-frame order, and the
Work-72 integral matrices.  It also rebuilds the doubled attachment and
computes its exact Smith invariant/maximal minor independently, then checks
every carrier occurrence and both directions of the vertical square.  Its
negative controls include:

- reversing or reassigning one boundary edge;
- promoting an endpoint join or commuting carrier endpoint to a filler;
- changing a corner under a fresh seal;
- quotienting before storing raw orbit members;
- inventing an orbit stabilizer;
- drifting an internal-equation occurrence address;
- deduplicating two proof paths with equal endpoints;
- deleting the complete MUL sibling bucket;
- deleting each of the three typed Peiffer residuals;
- promoting any residual to occurrence completeness;
- closing an `E semidirect Gamma` shell without `Gamma` fillers;
- omitting equation-action or equation-coherence families;
- replacing a primitive boundary by its double, detected by exact Smith data;
- assuming the Work-72 class survives inclusion;
- inserting a scalar defect telescope as a 2-cell;
- changing a geometric occurrence context;
- promoting one vertical witness to occurrence completeness;
- inventing a horizontal pair despite `M_h = empty`;
- supplying generator maps without typed objects or naturality squares; and
- replacing the final `M_total` digest by the horizontal digest.

The experiment also recompiles both focused Lean modules and supports the
planned and evidence-bound ledger phases without editing the ledger itself.

The frozen implementation results are:

```text
exp108:                         110 PASS, 0 FAIL
focused ACModuloSquares:       PASS
focused GeometricInterchange:  PASS
AC square-atlas digest:        462cfe9294b29fa3fed0d817288a60646ff506c4fa1588190607c249188e5ad3
geometric atlas digest:        0467218e898366d78794d8d0ce0aa0cd95cd8051cd4868a5c5e059e5dc2419d9
```

Implementation artifact SHA-256 values are:

```text
apoly/ac_modulo_squares.py:                    f3c36100336e2c496767f5df13ec2067a80732027bb95418561e7f6d73b1f5ac
apoly/geometric_interchange.py:                e75abbcde4e53a2086a05b19410960e46602aad9ab18711f217acfc2e67cd35c
env-lean/EnvLean/ACModuloSquares.lean:          261c036b13a1da93874272c42576eb31c8dd19af254c3fac9c9370daac1c01e5
env-lean/EnvLean/GeometricInterchange.lean:     5daa842f7375009c7cae918b58eaa655624ee050396af4f62f271f9a762f564e
experiments/exp108_ac_modulo_squares.py:        84e2e660342c7ba565dd5e207244cf95ecb9b834368da644b8d0b2bd9918e152
```

Independent review first rejected the 16-row ADD-only Peiffer table because
the Work-92 context language also contains multiplication and resource
interfaces.  The repaired review independently recovered all 32 exact rows,
split as 16 ADD and 16 MUL sibling boundaries with literal constructor roots,
frame orders, composable corners, and unique digests.  It verified all three
unfilled residual types and rejected deletion, fabricated-boundary, and
occurrence-completeness promotions.  A fresh integral computation recovered
primitive invariant one for the repaired Work-72 cell and invariant/minor two
for the doubled control, hence `H1=0` versus `H1=Z/2`.  The geometric carrier
census, all paths and corners, focused Lean, aggregate 8,742-job build, and
the final 110-check gate passed without a remaining blocker.

## 10. Exact conclusions and nonclaims

Work 93 establishes exact boundary and residual-family atlases for the
declared finite raw-generator cuts of `P_AC`, including both ADD and MUL
sibling constructors, an exact bounded repair comparison for Work 72, exact
geometric vacuity where `M_h` is empty, one genuine certified vertical
interchange boundary, and the two ground `E_geom` roundtrip boundaries.

It does not establish coherence.  It does not establish finite derivation
type.  It does not construct `S(E)`, diconvergence, or a globally normalizing
forward equation theory.  The AC generator cuts are not occurrence-complete
for arbitrary `E^top-R-E^top` prefixes.  The geometric vertical witness is
not occurrence-complete for all carrier contexts.  No typed generator map
relates `P_AC` to `G_total`.  Selected vanishing homology or fundamental-group
regressions do not replace any of these missing theorems.

The next scope is Work 94: issue separate double-coherence, globular-
coherence, and finite-derivation-type dispositions by matching every theorem
hypothesis to one exact Work-92/93 artifact or failed premise.  The AC and
geometric presentations must remain separate, and no positive transfer is
available without a complete finite-Tietze or homotopy-basis comparison.

<!-- audit4-review-v1
{"accepted_disposition":"presentation_only","accepted_scope":"finite cut atlases and one bounded repair leave schematic residual families open","accepted_statuses":[{"id":"rewrite.ac-mixed-completion","status":"presentation_only"},{"id":"rewrite.geometric-mixed-completion","status":"presentation_only"}],"artifacts":[{"path":"apoly/ac_modulo_squares.py","sha256":"f3c36100336e2c496767f5df13ec2067a80732027bb95418561e7f6d73b1f5ac"},{"path":"apoly/geometric_interchange.py","sha256":"e75abbcde4e53a2086a05b19410960e46602aad9ab18711f217acfc2e67cd35c"},{"path":"env-lean/EnvLean/ACModuloSquares.lean","sha256":"261c036b13a1da93874272c42576eb31c8dd19af254c3fac9c9370daac1c01e5"},{"path":"env-lean/EnvLean/GeometricInterchange.lean","sha256":"5daa842f7375009c7cae918b58eaa655624ee050396af4f62f271f9a762f564e"},{"path":"experiments/exp108_ac_modulo_squares.py","sha256":"84e2e660342c7ba565dd5e207244cf95ecb9b834368da644b8d0b2bd9918e152"},{"path":"work-93.md","sha256":"3c1ed0bcfd43c97e497bad93d4f16124f647b34b4dc8346b8ad6fd0b08136697"}],"attacks":[{"control":"promote a boundary to a filler","description":"Reconstructed audit occurrence completeness and one member of each family; the registered mathematical control 'promote a boundary to a filler' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true}],"bundle_sha256":"12985430ddfbe4c553f2d5966bdcdd3630bc7a7556aea69f86201f4d007e7873","findings":["The exact presentation_only disposition, ordered stable-ID statuses, and Work-93 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"3c1ed0bcfd43c97e497bad93d4f16124f647b34b4dc8346b8ad6fd0b08136697","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":110,"gate":"audit4.exp108","passed":true,"stdout":"SUMMARY: 110 PASS, 0 FAIL\n","stdout_sha256":"4106a23ab9365cf4afd1c0acb47aecf3f2b2b42e304e26062a1f9cca6ff50f89"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:14Z","reviewer":"/root","schema":"audit4-review-v1","work":93}
-->
