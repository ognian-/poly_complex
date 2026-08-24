# Work 95 — Higher identities, defect linearization, and honest labels

Status: complete and independently reviewed.

Work 95 asks which of the finite higher-rewrite data surviving Work 94 can be
made into actual maps.  The answer is deliberately narrower than an analogy.
Both `P_AC` and `G_total` now have exact raw occurrence chain cuts and nonzero
generator maps to signed occurrence-defect presentations.  Only the repaired
Work-72 boundary has an attached source filler.  The other 71 AC shells and
all 3 geometric shells remain checked parallel paths without fillers.

The candidate-boundary matrices have rational nullities, but those nullspaces
are not promoted to four-cells.  The historical Work-69 associahedral map is
retained as a typed positive control: its graph-cycle maps have ranks `8,3,0`,
so the minimal Koszul direction is structurally missed only after the actual
maps are constructed.  No map from either new raw occurrence cut to those
Koszul coordinates, or from the geometric cut to the Work-83/87 local gap,
exists in the supplied data.

The honest-label branch succeeds on a bounded rebuilt object.  Python defines
the concrete category `FI_*^str` of finite pointed string sets and every
basepoint-preserving injection; the basepoint is inert.  Lean packages finite
pointed objects with arbitrary carrier types and restricts the ambient
pointed-embedding laws to actual finite morphisms.  Identity, composition,
and both chain-naturality laws are generic.  This does not turn the unlabelled
Work-73 structural tower into an `FI_*` object and does not prove finite
generation or representation stability.

Artifacts:

- `apoly/polygraphic_resolution.py` — exact occurrence bases, raw path words,
  attached-cell cuts, signed defect presentations, degreewise maps, candidate
  dependency reports, the Work-69 control, and typed comparison obstructions;
- `apoly/labelled_rewrite_functor.py` — the concrete finite-pointed-string
  category, labelled Work-72 chain complexes, injection maps, executable
  functor laws, small regressions, and the Work-73 non-upgrade record;
- `env-lean/EnvLean/HigherRewriteComparison.lean` — generic pointed-embedding
  laws, their executable finite restriction, the Work-72 chain identity,
  exact PAC/geometric generator-map ranks, and the inherited open/zero
  controls;
- `experiments/exp110_higher_rewrite_maps.py` — independent path/incidence
  reconstruction, map and rank checks, adversarial mutations, generic and
  small label tests, source hashes, and the Lean gate; and
- this Work log.

## 1. Frozen grading and exact finite cuts

The chain grading is the desuspension appropriate to the selected rewriting
translation:

| chain degree | retained datum | polygraphic dimension |
|---:|---|---:|
| 0 | raw object / potential occurrence | 1 (term) |
| 1 | raw generator / signed defect occurrence | 2 (rewrite or equation generator) |
| 2 | attached coherence generator | 3 |
| 3 | relation among attached coherence generators | 4 |

A checked parallel-path boundary is a relation *presentation*, not an
attached cell.  This distinction matters even before taking ranks: path words
and their typed shell identifiers contain information not present in an
abelianized 1-chain.  Each relation therefore stores its exact ordered left
and right edge words in addition to its sparse boundary column and explicit
source/target keys.  Verification
looks up every generator, checks adjacent target/source composability, and
requires both routes to have those same endpoints.  An empty identity route
is accepted only at its explicitly stored equal endpoint.  A zero column does
not erase its raw shell.  Each relation has its own canonical digest in
addition to the enclosing occurrence-certificate digest.
Exactly 8 of the 72 AC shells abelianize to zero.  They are the exact
degenerate diagonal self-branchings of this raw generator cut: their stored
left and right words are equal and nonempty, while their eight typed shell
identifiers and relation digests remain separate.  None of the 3 geometric
columns is zero.

Both new occurrence cuts are over `ZZ`:

| presentation | `C0` objects | `C1` generators | checked shells | attached `C2` generators |
|---|---:|---:|---:|---:|
| `P_AC` | 248 | 248 | 72 | 1 |
| `G_total` | 6 | 6 | 3 | 0 |

The AC shell total is

```text
5 strict + 22 mixed + 12 internal-E + 32 Peiffer + 1 Work-72 = 72.
```

Exactly `work72:Gamma_AZ_comm` is attached.  The 3 Peiffer residuals and 20
equation-action shells unavailable in Work 93 remain explicit.  The geometric
cut contains the one certified vertical/vertical square and two structural
inverse round trips.  None has a filler, and the incomplete geometric family
census remains explicit.

Work 94 leaves double coherence, globular coherence, and finite derivation
type `OPEN` for both presentations.  Work 95 consequently treats these as
finite candidate atlases only.  It constructs no homotopy basis.

## 2. Generator maps before quotient data

For each presentation, let `C` be the raw cellular cut and `D` the signed
occurrence-defect presentation.  Their bases agree in degrees zero and one.
The maps are:

```text
F0 = identity on raw object/potential occurrences,
F1 = identity on raw generator/signed-defect occurrences,
F2 = selector of the actually attached shells.
```

Thus `F1` has ranks 248 and 6 respectively.  It is not the arbitrary zero map
between unrelated modules.  Both chain squares hold literally over `ZZ`:

```text
d_D,1 F1 = F0 d_C,1,
d_D,2 F2 = F1 d_C,2.
```

For `P_AC`, `F2` selects the one Work-72 relation among 72 target relation
coordinates.  For `G_total`, source degree two is the zero-rank free module,
so `F2 : 0 -> ZZ^3` is the structurally forced empty map.  That zero is valid
because the generator map and the source/target types already exist; it is not
evidence for an equivalence.

All three maps are split coordinate inclusions, so this case needs no rank
surrogate for its kernels and cokernels.  In degrees zero and one both kernel
and cokernel vanish.  In degree two, the PAC map has zero kernel and free
cokernel `ZZ^71`, with the 71 boundary-only shell keys as its displayed
basis.  The geometric empty-source map has zero kernel and free cokernel
`ZZ^3`, with all three shell keys as its basis.  These integral splittings are
stored separately from the rational dependency calculations below.

Every selected raw generator preserves the exact scalar evaluator.  The
scalar augmentation therefore kills all signed generator defects even though
`F1` is nonzero.  This cleanly separates evaluator collapse from occurrence
collapse.

## 3. Candidate dependencies are not higher generators

After the maps exist, rational linear algebra gives:

| presentation | candidate boundary matrix | rank over `QQ` | nullity over `QQ` | attached boundary rank/nullity |
|---|---:|---:|---:|---:|
| `P_AC` | `248 x 72` | 60 | 12 | `1 / 0` |
| `G_total` | `6 x 3` | 2 | 1 | `0 / 0` |

These are presentations and rational ranks.  No integral freeness, Smith
basis, or four-dimensional attaching generator is inferred.  With the frozen
grading, a relation among attached coherence generators would lie in chain
degree 3 and polygraphic dimension 4.  The actual attached source matrices
have zero nullity, so Work 95 constructs no such generator.  The 12 and 1
candidate-boundary dependencies describe only dependencies among proposed
shell columns.

## 4. The historical Koszul control and three exact type failures

Work 69 remains the sole positive cross-level comparison.  It already
supplies the maps from the rank-8 labelled hexagon graph-cycle module to the
rank-20 raw occurrence syzygies, rank-5 compressed defect syzygies, and rank-1
minimal `QQ[a,b]` resolution coordinate.  Their ranks are respectively

```text
8, 3, 0.
```

The minimal composite is literally zero and `(1)` is the missed Koszul
generator.  This is a polynomial-module computation over `QQ[a,b]`; it is not
silently descended to the new integral occurrence cuts.

Three tempting promotions are rejected with the first absent typed map:

| proposed comparison | first missing datum | disposition |
|---|---|---|
| `P_AC` occurrence cut -> Work-69 hexagon/Koszul complex | no object or generator map from raw terms to labelled triangulations | rejected type mismatch |
| `G_total` occurrence cut -> Work-83/87 local gap | no encoder from certified carrier occurrences to the four interface-local coordinates | rejected type mismatch |
| `P_AC` -> `G_total` higher comparison | no Work-93 object map, hence no generator naturality squares or comparison homotopies | rejected type mismatch |

Equal dimensions, scalar zero, or an arbitrary zero homomorphism cannot repair
any of these missing maps.

## 5. Honest pointed labels

The Python executable category has objects equal to literal finite sets of
unique strings with one distinguished string, and morphisms equal to all
injective functions preserving that string.  Objects carry no extra display
name.  Active labels are sorted only to give deterministic coordinate bases;
the morphism may be any injection, including permutations.

For a pointed object `A`, every active label carries an independent copy of
the repaired Work-72 complex

```text
3 vertices <-d1- 3 edges <-d2- 1 filler,
d1 d2 = 0,
```

while the basepoint contributes no coordinate.  For an injection `f`, every
coordinate maps by

```text
(label, local-cell-slot) |-> (f(label), local-cell-slot).
```

This gives positive coordinate inclusions in degrees zero, one, and two.  The
generic executable API checks identity, composition, and both chain squares
for every constructor-validated object and arrow.  The small regression uses
objects with 0, 1, and 2 active labels.  It contains exactly 8 arrows,
including the two-label transposition, and 19 composable pairs.  Their chain
ranks are `(0,0,0)`, `(3,3,1)`, and `(6,6,2)`.

Lean separates the ambient theorem from its finite restriction.  An ambient
`PointedEmbedding` can relate arbitrary types.  `FinitePointedObject` carries
actual `Fintype` and decidable-equality data; `FIStarMorphism` restricts an
embedding between two such objects; and `fiStarRelabel` is the executable
bridge.  The finite identity, composition, `d1` naturality, and `d2`
naturality corollaries reduce to the generic coordinate theorems.

## 6. Why Work 73 is still not an `FI_*` module

Work 73 has one indistinguishable variable `x`.  Its occurrence keys are
constructor paths and operand slots, not elements of a finite label set.  Its
actual category remains the three-object thin bound poset

```text
(4,3) < (5,3) < (5,4).
```

The old smallest attempted transposition fixes the unlabelled AC-term
vertices and exchanges two structural occurrence edges.  It fails the `d1`
naturality square.  Work 95 rebuilds the Work-49 tower and Work-50 natural
three-complex, reruns the Work-73 campaign, and binds the actual bound, source
vertex, two edge and target coordinates, sparse nonzero residual, rank
sequence `(21,236,339)`, and failed-square digest.  The surviving three-bound
functor must verify again.  This is not a self-attested string summary.  Work
95 does not use the new labelled direct sums to rename or replace the old
tower.

The replayed smallest failure lies at bound `(4,3)` and has sparse `d1`
residual `((10,1),(48,-1))`.  Its exact failure-record digest is
`8d06455e796490eb71ec1803fcdb7a5c8f34dd73615678d003bb3a75c3eeaac6`.

The new functor is also only a bounded test family of independent Work-72
ground squares.  No finite-generation theorem over a coefficient category,
stable range, character polynomial, or representation stability result is
supplied.

## 7. Formal and adversarial gates

`HigherRewriteComparison.lean` proves:

- the exact Work-72 identity `d1*d2=0`;
- generic relabelling identity and composition;
- generic preservation of every `d1` and `d2` coefficient, plus zero support
  outside the injection image;
- executable finite-object identity, composition, `d1`, and `d2` corollaries
  through `fiStarRelabel`;
- nonzero diagonal coordinates for the exact rank-248 PAC and rank-6
  geometric generator-map instances;
- the inherited Work-69 structural-zero composite; and
- the inherited `OPEN` FDT dispositions for both presentations.

Experiment 110 independently reconstructs every sparse boundary from the two
stored path words, reconstructs every endpoint incidence, and checks every
ordered route and cycle before consulting ranks.  Its adversarial panel
reseals and rejects a disconnected same-multiset edge reorder at both nested
and aggregate levels.  It also rejects a post-hoc zero generator map, wrong
coefficient ring, grading shift, erased path, filler on a boundary-only shell,
a same-rational-rank doubled selector with torsion cokernel, a `QQ[a,b]`
control relabelled over `ZZ`, candidate nullspace promoted to four-cells,
noninjective map, active basepoint, finite panel called a generic proof,
representation-stability toggle, and erasure of the Work-73 missing-label
fact.

## 8. Verification result

The authoritative pre-promotion command

```text
PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1 \
  python -u experiments/exp110_higher_rewrite_maps.py
```

ran in the `apoly` environment and completed

```text
SUMMARY: 87 PASS, 0 FAIL
```

The gate typechecked and built `HigherRewriteComparison.lean`, emitting the
importable object before replaying every Audit-4 predecessor from `exp94`
through `exp109`.  This ordering is required on a clean promoted checkout:
the Work-94 aggregate-root check imports the newly promoted module before its
own later full build.  The nested Work-94 gate in turn replayed `exp94`
through `exp108`; no cached-result or timeout shortcut was used.

The first authoritative attempt stopped at B4.  It exposed a false prose and
test assumption that every abelianized-zero shell retained two distinct path
words.  Exact reconstruction showed instead that all eight are the diagonal
self-branchings listed in Section 1: each has equal nonempty left/right words,
while its typed shell key and relation digest remain separate.  The report and
gate were repaired to state and check that exact fact.  B4 now fixes the eight
keys and equal paths, and B4a requires eight distinct keys and eight distinct
relation digests.  The full 87-check replay above is post-repair.

The pre-promotion artifact hashes are:

| artifact | SHA-256 |
|---|---|
| `apoly/polygraphic_resolution.py` | `e4124778c061b0193ecece13bab3e86b49151bd3eaf767e04861228fa0446343` |
| `apoly/labelled_rewrite_functor.py` | `96979d812be06c8304919d126c7f119f09073346bb7e6dff08400921a711c3e6` |
| `env-lean/EnvLean/HigherRewriteComparison.lean` | `ae2e21b8cac0d08d5526517da0d0e163e85e0162f1d1dec9d43cfaaace2645ae` |
| `experiments/exp110_higher_rewrite_maps.py` | `48101e477da53691cee14f998f3c16e82227fa9cafcf397b83258c5cdf3c665a` |

The higher-comparison aggregate digest is
`d30fe041d41d46faaec779bce04156d28af7f821db1005913487a378f3cb9dbb`;
the labelled-functor aggregate digest is
`26c4637acc7e6bae328acf8adf9bc9b921a9b5d29b6421e77aca203f0cd8b7a4`.
The Work log is intentionally excluded from its own embedded hash table and
is hashed dynamically by Experiment 110.

Independent reviewer `/root/work93_review` reran the exact 87-check gate in a
fresh external cache and accepted the pre-promotion hash-bound package.  The
review reconstructed all eight diagonal shells, challenged the equal-path
premise directly, replayed every source-pin and duck-type attack, and
confirmed the maps, split cokernels, typed failures, and exact nonclaims.  The
first promoted replay then exposed and repaired the clean-cache `.olean`
ordering seam described above; the same reviewer checked that narrow repair
before the final promoted replay.  The reviewed promotion advances the ledger
to Work 95 and adds the single aggregate Lean import; no inherited record or
artifact is changed.

## 9. Exact nonclaims

Work 95 does not claim:

- that a checked candidate shell is an attached coherence generator;
- that a candidate-boundary nullspace is a basis of four-cells;
- an integral form of the Work-69 `QQ[a,b]` calculation;
- any nonzero map from `P_AC` or `G_total` to the historical complexes;
- a coherent completion, globularization, finite homotopy basis, or FDT
  theorem for either global presentation;
- that the Work-73 bound-poset tower has acquired labels;
- finite generation or representation stability; or
- that the Python concrete string category is a proved skeleton or proved
  equivalent presentation of every finite pointed set.

## 10. Recommended next scope

Proceed to Work 96, **the typed detector and rescue sieve**.  Work 95 now
provides the grading, raw occurrence maps, explicit type failures, and honest
label transport needed to attack the Detour bridges without analogy.  The
next implementation should spend the preregistered 15 research units across
all ten Audit-4 creative-relation rows, with the five extra units assigned to
the associahedral gap, PIT encoder, Squier loop, monodromy, and matroid
rigidity rows.

Every unit should produce a source check, the smallest typed map or a proved
type failure, one adversarial attack, and an exact disposition.  In
particular, the Work-95 nullspaces are only inputs for the associahedral and
Squier tests; they may become higher generators only if Work 96 constructs
the required natural maps and surviving primitive classes.  Killed ideas
remain completed results when their first missing map or failing naturality
square is serialized and replayed.

<!-- audit4-review-v1
{"accepted_disposition":"computed-higher-linearization","accepted_scope":"the exact finite occurrence cuts carry integral degreewise maps and honest finite-pointed-label relabelling laws","accepted_statuses":[{"id":"rewrite.higher-linearization","status":"computed"}],"artifacts":[{"path":"apoly/polygraphic_resolution.py","sha256":"e4124778c061b0193ecece13bab3e86b49151bd3eaf767e04861228fa0446343"},{"path":"apoly/labelled_rewrite_functor.py","sha256":"96979d812be06c8304919d126c7f119f09073346bb7e6dff08400921a711c3e6"},{"path":"env-lean/EnvLean/HigherRewriteComparison.lean","sha256":"ae2e21b8cac0d08d5526517da0d0e163e85e0162f1d1dec9d43cfaaace2645ae"},{"path":"experiments/exp110_higher_rewrite_maps.py","sha256":"48101e477da53691cee14f998f3c16e82227fa9cafcf397b83258c5cdf3c665a"},{"path":"work-95.md","sha256":"988cd4f75dd28d192313955672f1aa695ff027f31fe1466696a729ea7a44692d"}],"attacks":[{"control":"use a rank match as a map","description":"Reconstructed check degreewise maps and generic FI_* laws; the registered mathematical control 'use a rank match as a map' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true},{"control":"identify two labels","description":"Reconstructed check degreewise maps and generic FI_* laws; the registered implementation control 'identify two labels' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"implementation","passed":true}],"bundle_sha256":"846883c9eff3698a74d36122c9926edb77753ccd8d391ec698d4d185d355b801","findings":["The exact computed-higher-linearization disposition, ordered stable-ID statuses, and Work-95 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"988cd4f75dd28d192313955672f1aa695ff027f31fe1466696a729ea7a44692d","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":87,"gate":"audit4.exp110","passed":true,"stdout":"SUMMARY: 87 PASS, 0 FAIL\n","stdout_sha256":"be8e1aa84a8e1d8d072ca0701d17233b1d98668d382cf3d177332131ed6eb5bf"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:16Z","reviewer":"/root","schema":"audit4-review-v1","work":95}
-->
