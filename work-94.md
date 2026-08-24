# Work 94 — Scoped coherent completion and finite derivation type

Status: implementation complete and independently reviewed under the exact
frozen acceptance condition in Section 9.

Work 94 gives independent dispositions for double coherence, globular
coherence, and finite derivation type for each of the exact presentations

```text
P_AC=(R,E,S)                         G_total=(M_v,M_h,E_geom).
```

All six global dispositions are `OPEN`.  This is a positive result about the
precision of the theorem boundary, not a negative coherence theorem.  The
selected Dupont--Malbos sufficient criterion for `P_AC` is unavailable because
its displayed forward-`E` convergence premise is refuted by the exact Work-92
two-cycle and its equation-action cells have not been constructed.  Failure of
that sufficient criterion is not contraposed to noncoherence.  For `G_total`,
exact Work-85 finite indexing proves a finite computad internally, but no
convergent `R/E/S` role, complete square atlas, finite homotopy basis, or finite
Tietze comparison is supplied.

The one positive completion result remains deliberately small.  The repaired
Work-72 three-vertex complex has a primitive attaching word which generates
its free fundamental group normally.  Work 94 upgrades the old abelian check
to an executable decomposition of every ordered word in that one-generator
free group.  It does not transfer that bounded repair to either global
presentation.

Artifacts:

- `apoly/squier_modulo.py` — source-theorem obligation matrices, sufficient-
  criterion adapters, finite-presentation/computad profiles, the typed
  double-to-globular adapter, the scoped Work-72 word certificate, universal
  non-FDT guards, and the three `P_AC` dispositions;
- `apoly/geometric_fdt.py` — the exact `G_total` finite-computad profile,
  `R/E/S` role adapter, geometric family and source-obligation matrices,
  ground controls, the all-`M_v` orientation trial, blank cross-presentation
  transfer, and the three geometric dispositions;
- `env-lean/EnvLean/SquierModulo.lean` and
  `env-lean/EnvLean/GeometricFDT.lean` — the failed selected forward-equation
  premise, the corrected finite-generator-word certificate, typed completion
  interfaces, exact finite-computad data, and the conditional all-`M_v`
  two-cycle theorem;
- `experiments/exp109_squier_modulo.py` — exact source and aggregate replay,
  independent premise tables, nonabelian word tests, malformed-certificate
  attacks, Lean builds, and all Audit-4 predecessor gates; and
- this Work log.

## 1. Exact theorem adapters for `P_AC`

The source contract freezes three adapters and their theorem names verbatim:

| adapter | selected sufficient theorem |
|---|---|
| `adapter.dupont-malbos-modulo` | `dupont_malbos.coherent_completion_modulo` |
| `adapter.squier-fdt` | `squier_otto_kobayashi.finite_complete_implies_fdt` |
| `adapter.guiraud-malbos-fdt` | `guiraud_malbos.critical_branching_fdt` |

Each adapter consumes four separately typed obligations.  The exact
12-obligation `P_AC` matrix is:

| obligation | disposition | exact reason |
|---|---|---|
| `dm.raw-horizontal-vertical` | satisfied | Work 93 supplies the declared raw horizontal and vertical path data |
| `dm.convergence-modulo` | failed by witness | forward ADD commutativity has the exact two-cycle `a+b -> b+a -> a+b` |
| `dm.equation-actions` | not constructed | all 20 equation-action shells have no `Gamma` fillers |
| `dm.import` | satisfied | pinned source contract |
| `squier.finite-presentation` | scope mismatch | the selected source result is for a finite string presentation, not this first-order term presentation modulo equations |
| `squier.raw-convergence` | not established | symbolic `S` termination is proved, but raw convergence is not |
| `squier.raw-path-data` | not established | endpoint joins and the bounded repair do not provide the unrestricted derivation-graph homotopy data |
| `squier.import` | satisfied | pinned source contract |
| `gm.finite-computad` | scope mismatch | the finite registry has no checked source-compatible finite-computad translation |
| `gm.convergence` | not established | complete critical branchings plus convergence are unavailable |
| `gm.tietze` | incomplete | the required finite comparison and homotopies are absent |
| `gm.import` | satisfied | pinned source contract |

Exactly 4 of these 12 obligations are satisfied.  The Dupont--Malbos route
has exactly one failed premise and one unavailable premise.  The Squier route
has one scope mismatch and two unestablished premises.  The Guiraud--Malbos
route has three unavailable premises.  Every adapter is marked
`sufficient_only`; none returns either a positive or a negative conclusion.

This table binds the exact Work-92 and Work-93 records.  In particular,
Work 92 still has 11 hypothesis dispositions, including proved symbolic `S`
termination, failed oriented-`E` termination and convergence, and an
unconstructed coherent extension `S(E)`.  Work 93 still has 5 prerequisites,
6 family rows, and 3 Peiffer residuals.  Its boundary counts remain

```text
5, 22, 12, 32, 20, 1,
```

with filler counts `0, 0, 0, 0, 0, 1`.  No bounded critical census is called
occurrence-complete.

## 2. Finite registries, finite computads, and globularization

The two finiteness profiles use one record type but have presentation-specific
verification rules.

For `P_AC`, the term signature, four `R` generators, four `E` generators,
resource generators, and declared resource relations form a finite registry
and a finite presentation.  They do not establish a source-compatible finite
computad.  Thus

```text
finite_registry = true,
finite_presentation = true,
finite_computad = false,
computad_evidence_kind = none.
```

For `G_total`, the finite-computad conclusion comes from exact Work-85
indexing data rather than from the existence of a Python registry.  Its seven
index counts are

```text
vertical / horizontal / equations / labels / contexts / substitutions / whiskers
     4    /      0     /     2     /   3    /    0     /       0       /    1.
```

The separately retained ground regression category has only 2 objects,
2 generating one-cells, 0 confluence cells, and 0 identities among
confluences.  Those ground counts are not the proof of finite computadicity.
Conversely, exact finite indexing does not imply finite convergence or a
finite homotopy basis.

The double-to-globular adapter is typed separately for both presentations.
Each instance retains three missing fields:

```text
source double coherence       = not established,
quotient compatibility        = not constructed,
comparison homotopies         = incomplete.
```

Consequently neither adapter is applicable and neither produces a positive
or negative globular-coherence conclusion.  Every globular `OPEN` blocker
contains the digest of the precise adapter it names.

## 3. The scoped Work-72 positive branch

The repaired Work-72 complex changes integral homology from `H1 = Z` to
`H1 = 0`.  Its free fundamental group has generator `g`, and the supplied
primitive attaching word is the literal one-letter word `g^-1`.  Work 94
defines signed generator letters, ordered generator words, contextual relator
steps, and evaluation of a finite basis word.

For any ordered word in `g^+1` and `g^-1`, the executable reducer removes the
last letter using the relator or its inverse in the exact prefix context.  Its
result is a step-by-step decomposition to the empty word.  Experiment 109
independently replays all 127 words of length at most six, exercises both
relator directions, and rejects an unknown generator, exponent zero, a
malformed context step, and a record which retains only homology and a
relator string.

The Lean interface was corrected so the finite basis is operational rather
than decorative.  A finite `Generator` type has a boundary map
`generatorBoundary`; `evaluateBoundary` evaluates lists of those generators;
`generatorBoundaryReplay` connects each singleton generator-word evaluation
to its declared boundary; `decompose` requires, for every scoped boundary, a
generator word whose evaluated boundary is that boundary; and `realize`
separately supplies the corresponding fillers.  The concrete theorem
`work72_every_freeWord_reduces` proves the arbitrary-word result for the
bounded one-generator scope.

This establishes only the finite Work-72 repair.  Its record says
`global_transfer = false`, and it is never used as a `P_AC` or `G_total`
homotopy basis.

## 4. Exact geometric premise matrix

The frozen presentation has four inverse-closed vertical schemas, empty
`M_h`, and two structural equations.  The local role adapter therefore says:

| role datum | disposition |
|---|---|
| selected convergent `R` role | not established |
| structural `E` role | satisfied |
| derived `S` family and raw path semantics | not constructed |

No orientation is selected and no double-coherence or FDT conclusion is
returned.

The six Work-93 geometric family rows replay exactly:

| family | schema pairs | boundaries | fillers | disposition |
|---|---:|---:|---:|---|
| vertical/vertical | 16 | 1 | 0 | not established |
| horizontal/horizontal | 0 | 0 | 0 | satisfied by exact empty-`M_h` vacuity |
| `M_v/M_h` | 0 | 0 | 0 | satisfied by exact empty-`M_h` vacuity |
| structural/move | 8 | 0 | 0 | not constructed |
| Peiffer/interchange | 16 | 1 | 0 | not constructed |
| equation coherence | 2 | 2 | 0 | not constructed |

Only the two genuinely empty families are satisfied.  A rehashed
vertical/vertical row with one boundary, zero fillers, and disposition
`satisfied` is rejected by the row verifier itself.

The same 12 source obligations are audited separately for `G_total`.  The
three source-import pins and `gm.finite-computad` are the only 4 satisfied
rows.  The latter is supported by the exact internal finite indexing.  It
does not complete the Guiraud--Malbos adapter: its convergence row remains
not established and its finite-Tietze row remains incomplete.  All source
object maps, hypothesis translations, comparison homotopies, and inferred
adapter identifiers are empty.

## 5. Ground controls and the all-`M_v` orientation trial

Two geometric ground controls remain visible without promoted fillers.

- The certified vertical/vertical fixture has one boundary, no filler, and
  is not occurrence-complete.
- The two inverse `E_geom` round trips are complete only for their exact
  two-generator ground registry.  They also have no admitted filler.

Neither control transfers globally or claims coherence or non-FDT.

The all-`M_v` trial is not a schematic placeholder.  It retains one genuine
certified move occurrence and the occurrence produced by its exact inverse
method.  Both schema kinds occur in the frozen `M_v` manifest, and their
literal endpoints form a directed two-cycle.  Therefore the provisional role
which orients every displayed `M_v` schema forward is not well-founded.  The
record rejects only that role; its global nontermination, noncoherence, and
non-FDT flags are all false, and its trial digest occurs in no global blocker.

Lean mirrors this quantifier boundary.  Given an actual occurrence and its
reverse, `allMv_not_wellFounded_of_occurrence` proves failure of that selected
orientation.  It does not state that every possible orientation fails.

## 6. No finite-Tietze or source-transfer shortcut

The `P_AC`-to-`G_total` comparison binds the exact two presentation digests and
the Work-93 comparison digest, but its forward and reverse object maps,
generator maps, and comparison homotopies are all empty.  Its finite Tietze,
double-coherence-transfer, and FDT-transfer flags are false.

The adversarial gate constructs a record with object and generator maps in
both directions but no comparison homotopies.  Even after rehashing, it cannot
verify as a finite Tietze equivalence.  Thus shared terminology, functors, or
maps in both directions do not move an FDT conclusion between the AC,
geometric, and broad ledger presentations.

## 7. Six exact global dispositions

The final result is the Cartesian product of two exact presentations and
three distinct properties:

| presentation | double coherence | globular coherence | finite derivation type |
|---|---|---|---|
| `P_AC` | `OPEN` | `OPEN` | `OPEN` |
| `G_total` | `OPEN` | `OPEN` | `OPEN` |

Every row has named blockers and no positive or negative proof digest.  The
`P_AC` and `G_total` disposition digests are disjoint.  Neither aggregate
promotes a completion, coherence, FDT, or non-FDT Boolean.

The universal non-FDT guard is fail-closed.  To prove non-FDT it requires an
artifact quantifying over every finite candidate homotopy basis and proving
non-finite generation of the identities-among-relations natural system, or a
declared equivalent universal argument closed under all contexts,
substitutions, and whiskerings.  The route-shape predicate exposes that
disjunction, while the full verifier additionally requires the exact
presentation/artifact/hash/route tuple in a source-frozen proof registry and
recomputes the registered artifact hash from the repository.  That registry
is empty in Work 94.  The analogous global-proof registry is also empty and
replays its registered artifact before any positive or negative verdict, so
an arbitrary 64-hex string cannot promote an `OPEN` disposition.
Neither presentation has a registered proof artifact.  Independence relative
to the current atlas and ground loops cannot inhabit that interface.

The inherited `rewrite.four-rule-ac-convergence`,
`rewrite.four-rule-fdt`, and broad `rewrite.fdt` rows remain byte-frozen
`OPEN`.  No quantifier-preserving identification of any of those ledger
objects with `P_AC` or `G_total` has been constructed.

## 8. Adversarial and formal gates

Experiment 109 attacks all important promotion seams after resealing the
mutated record.  Among other checks, it rejects:

- contraposition of a failed sufficient criterion;
- relabelling the finite `P_AC` registry as a finite computad, even when an
  arbitrary finite-schema evidence tag is supplied;
- erasing exact `G_total` finite indexing while retaining the finite registry;
- deletion of one critical-family or Peiffer-residual row;
- an abelian-only replacement for the ordered generator-word certificate;
- a ground loop or current-atlas independence promoted to non-FDT;
- either universal non-FDT route carrying an unregistered proof-shaped hash;
- two object and generator maps promoted to finite Tietze equivalence without
  comparison homotopies;
- a forged global all-`M_v` nontermination claim;
- an `OPEN` row changed to `proved` with cleared blockers and an unregistered
  proof-shaped hash;
- globularization with missing source, quotient, or comparison data;
- a source obligation omitted, erased, or promoted to a complete adapter;
- a ground boundary silently assigned a filler;
- empty-family vacuity changed or the unfilled vertical/vertical row marked
  satisfied; and
- the exact failed forward-`E` witness softened inside the aggregate.

The Lean modules contain no `sorry`, `admit`, or custom axiom declaration.
They compile independently and through the aggregate root.  The experiment
also reruns every Audit-4 predecessor experiment from `exp94` through
`exp108`, freezes the inherited ledger prefixes, and accepts only the planned
or exact evidence-bound Work-94 repository phase.

## 9. Verification result

Review date: 2026-08-16, Europe/Sofia.

The implementer ran the final no-argument gate
`experiments/exp109_squier_modulo.py` in the `apoly` environment on the exact
pre-promotion repository phase.  It returned

```text
SUMMARY: 142 PASS, 0 FAIL
```

This included both focused Lean modules, the aggregate Lean root, the full
8,744-job `EnvLean` build, and fresh isolated runs of every Audit-4
predecessor from `exp94` through `exp108`.  The predecessor runner prepends
the active Python executable's directory to `PATH`, so Sage-backed gates use
the matching `Singular` executable.  It prints a live `RUN`/`PASS` marker for
each predecessor; no timeout or cached-result shortcut is used.

The frozen non-self-referential artifact hashes are:

| artifact | SHA-256 |
|---|---|
| `apoly/squier_modulo.py` | `b9323fb5db03b6f967cd262f70fbadd81463f6bbd8200139dedc2116a3b80599` |
| `apoly/geometric_fdt.py` | `b4ef4317aa2ebac99cf7778920f0cebd766415aac2678aacf90a74bd865d8b76` |
| `env-lean/EnvLean/SquierModulo.lean` | `02deffb98b7ce44c507ae5dccf3b746bab6faad3bd7f99771b04862dc1069cd1` |
| `env-lean/EnvLean/GeometricFDT.lean` | `9c8be45c834587774186a57b176dce01fa718b575142cbcd6b4a467c9b80ee39` |
| `experiments/exp109_squier_modulo.py` | `e5bfb97d391bfb0e1c0cd12beadfee2195b1803a410bd9862f476d00baa48e6a` |
| `env-lean/EnvLean.lean` | `1235c22d8f4a530d2c87ff991e62983c2616bb7fe8abb1df47965362bd05390b` |

The aggregate certificate digests are

```text
P_AC:    0fdbeb2ad80222e3a6720b329e51eb25df2beb052f2ad33355181b231f465023
G_total: d251268947e60e67a105c757d08e9e145d44a84866a88d1108f83436a37907bc
```

`work-94.md` is intentionally excluded from its own embedded hash table.  Its
bytes are nevertheless checked dynamically by Experiment 109 alongside all
five other primary artifacts.

An independent reviewer inspected both production modules, both Lean modules,
the experiment, and this report; independently reconstructed both aggregates;
and ran focused adversarial probes.  The review exercised the arbitrary-word
certificate, exact source adapters, typed globular interfaces, genuine
all-`M_v` occurrence/inverse cycle, empty proof registries, and Lean theorem
boundaries.  It found and required these repairs before acceptance:

- make the finite-profile verifier presentation-specific, so `P_AC` cannot be
  rehashed into a finite computad and exact `G_total` indexing cannot be
  erased;
- bind every geometric family row to its exact identifier, disposition,
  target properties, census, and vacuity status;
- make the finite-basis Lean interface evaluate actual generator words, and
  describe `generatorBoundaryReplay` as the singleton evaluation theorem
  while keeping `realize` separate;
- separate the two valid universal non-FDT route shapes from proof
  acceptance, and require an exact registered artifact whose hash is replayed;
- require the analogous exact registered artifact for positive or negative
  global dispositions, with both Work-94 registries empty;
- attack object and generator maps in both directions without comparison
  homotopies, rather than calling them a finite Tietze equivalence;
- test the exact finite-index counts separately from the small regression
  category; and
- make predecessor execution environment-safe and later-phase replay safe,
  while byte-freezing the immutable 81-row prefix, the three protected broad
  or four-rule records, and the literal planned/promoted Work-94 row.

All repaired attacks pass.  In particular, an all-truthy non-FDT record or a
`PROVED` disposition with a plausible but unregistered SHA-256 proves
nothing.  The reviewer found no remaining Work-94 source-level blocker.

Final review disposition: accept this package as the exact Work-94
pre-promotion evidence if and only if an independent fresh run on the hashes
above returns `142 PASS, 0 FAIL`.  That executable condition is the final
acceptance gate; any later byte change invalidates the attestation and requires
a new run.  The mathematical disposition remains six separate `OPEN` rows.
No theorem-ledger or coverage promotion is part of this implementation slice.

## 10. Recommended next scope

Proceed to Work 95, **higher identities, defect linearization, and honest
labels**.  Work 94 leaves both global homotopy bases open, so Work 95 must use
only the explicitly finite candidate atlases and must not call them completed
presentations.  The next scope should:

1. freeze the CW and polygraphic gradings, source and target presentations,
   and coefficient rings;
2. construct an actual generator-level map from raw rewrite occurrences and
   proof cells to signed defect occurrences and syzygies before extending it
   degreewise;
3. distinguish constant integral Smith/Hermite certificates from polynomial-
   module calculations over `QQ[a,b]`, and report kernel/cokernel
   presentations unless freeness is proved;
4. search for relations among the admitted higher cells at the correct next
   dimension without inferring them from bounded `H3=0`; and
5. rebuild the occurrence syntax over the genuine category `FI_*` of finite
   pointed sets and basepoint-preserving injections, proving identity,
   composition, and chain naturality generically before using any stability
   language.

The recommended Work-95 outcome is a table of actual degreewise maps and
functor laws, including structurally forced zero maps and rejected type
mismatches.  It need not produce a nonzero Koszul comparison,
representation stability, or a finite four-dimensional homotopy basis.

<!-- audit4-review-v1
{"accepted_disposition":"six-scoped-open-dispositions","accepted_scope":"P_AC and G_total each retain separate OPEN double, globular, and FDT rows","accepted_statuses":[{"id":"rewrite.four-rule-ac-convergence","status":"open"},{"id":"rewrite.four-rule-fdt","status":"open"},{"id":"rewrite.geometric-fdt","status":"open"},{"id":"rewrite.fdt","status":"open"}],"artifacts":[{"path":"apoly/squier_modulo.py","sha256":"b9323fb5db03b6f967cd262f70fbadd81463f6bbd8200139dedc2116a3b80599"},{"path":"apoly/geometric_fdt.py","sha256":"b4ef4317aa2ebac99cf7778920f0cebd766415aac2678aacf90a74bd865d8b76"},{"path":"env-lean/EnvLean/SquierModulo.lean","sha256":"02deffb98b7ce44c507ae5dccf3b746bab6faad3bd7f99771b04862dc1069cd1"},{"path":"env-lean/EnvLean/GeometricFDT.lean","sha256":"9c8be45c834587774186a57b176dce01fa718b575142cbcd6b4a467c9b80ee39"},{"path":"experiments/exp109_squier_modulo.py","sha256":"e5bfb97d391bfb0e1c0cd12beadfee2195b1803a410bd9862f476d00baa48e6a"},{"path":"work-94.md","sha256":"dc51baf7bcc48d9e41edbc4a34b9e246321000b32694bbe6ccb189690e21ee10"}],"attacks":[{"control":"infer non-FDT from a failed criterion","description":"Reconstructed replay every theorem adapter and branch-appropriate blocker; the registered mathematical control 'infer non-FDT from a failed criterion' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true},{"control":"erase double/globular scope","description":"Reconstructed replay every theorem adapter and branch-appropriate blocker; the registered implementation control 'erase double/globular scope' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"implementation","passed":true}],"bundle_sha256":"d42b7a032afd77c3a9f15b48c272beab3f11ff7849e146575e73ef6b26a79a30","findings":["The exact six-scoped-open-dispositions disposition, ordered stable-ID statuses, and Work-94 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"dc51baf7bcc48d9e41edbc4a34b9e246321000b32694bbe6ccb189690e21ee10","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":142,"gate":"audit4.exp109","passed":true,"stdout":"SUMMARY: 142 PASS, 0 FAIL\n","stdout_sha256":"1218d2cd05e796ea8d6faee26bea608bd5058e3263b920584a83748d505a2a52"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:15Z","reviewer":"/root","schema":"audit4-review-v1","work":94}
-->
