# Work 84 — Finite schematic geometric presentation

Status: complete and independently reviewed.

Work 84 freezes a small horizontal semantic candidate presentation
`M_h^sem`, informed by Work 83 but independent of whether later geometric
lifts or kernel generation succeed.  It defines a finite object of study.  It
does not turn a finite schema registry into a completeness or finite
derivation type theorem.

The implementation binds every survivor to the literal Work-79 locality
contract and to Work-80 atomic semantic polynomial evaluation.  The
independent gate must independently recompute every admitted exact defect;
neither an evidence kind nor a stored digest can substitute for that replay.

Artifacts:

- `apoly/geometric_polygraph.py` — immutable semantic schemas, literal ground
  occurrences, the frozen candidate presentation, dimension grading, and the
  presentation-parameterized computad builder;
- `env-lean/EnvLean/GeometricPresentation.lean` — the formal contract and
  finite-indexing boundary;
- `experiments/exp99_geometric_polygraph.py` — independent deterministic
  replay and adversarial gate; and
- this Work log.

## 1. Frozen semantic schema contract

Structural isomorphisms and generating moves are disjoint types.  Reindexing,
orientation-preserving renaming, and declared structural equations may act on
a presentation, but they never silently become horizontal generators or
delete ground occurrences.

Every candidate schema records all of the following immutable data:

1. its literal source and target semantic patches;
2. the changed semantic and fine cells and the fixed oriented outer
   interface;
3. its finite atomic label variables and total allowed substitutions;
4. a uniformly bounded context window and the exact incidences it may alter;
5. an independently replayable symbolic defect derivation;
6. its named inverse schema or a typed failure of invertibility;
7. its full ground-occurrence stabilizer data;
8. its carrier-lift obligation for Work 85; and
9. its exact Work-79 locality coordinates.

A context metavariable may retain an arbitrary unchanged boundary word, but
the generator may inspect or alter only the recorded uniform window.  A list
metavariable whose entire value is rewritten is not finite locality.  Matching
must be effective from the source patch, substitution, and context alone: a
target-aware guard, a `Phi`-equality oracle, or a successful global search is
not a local occurrence predicate.

## 2. Evidence and rejection types

The semantic evidence kinds remain disjoint:

- exact equality in the declared coefficient ring;
- equality only in a named quotient;
- a nonzero balanced-debt record; and
- rejection with its first failed gate.

Only exact candidates satisfying locality, effective matching, and semantic
invertibility enter `M_h^sem`.  Quotient and debt edges remain queryable
research data but cannot contribute columns to the exact geometric kernel.
Rejected candidates retain the first failure among semantic soundness,
locality, regularity, carrier preservation, invertibility, and effective
matching.  A later success at a different gate does not erase that record.

The candidate census gives each of zero-port transport, local face isolation,
neutral-`1` insertion/removal, adjacent factor transposition, sign-pair
transport, zero-scaffold reduction, sector splitting, opposite-sign
birth/death, and correction-wallet transport a genuine opportunity.  A name
on this list is not admission: every survivor must pass the same exact gates,
and every rejected or debt-bearing variant remains visibly excluded.

## 3. Literal occurrences and frozen digest

Ground occurrences are reproduced from the finite schema, finite label
alphabet, declared substitution table, source patch, literal interface, and
bounded context window.  Enumeration retains every occurrence and its full
stabilizer.  Orbit representatives may be reported only beside an explicit
checked lift; quotienting by symmetry must not change the free occurrence
module.

The presentation stores a canonical semantic/locality digest over the full
ordered registry, evidence kind, source and target, interface, variables,
substitutions, context bound, inverse, defect derivation, stabilizers,
rejection gate, and lift obligation.  Mutation of any one of those fields
changes the digest.  Work 85 may retain or reject a frozen candidate but may
not change its semantic boundary under the same digest.

## 4. Geometric path category and dimensions

The associated raw geometric presentation separates:

```text
dimension 0: certified geometric objects,
dimension 1: structural equations and directed move paths,
dimension 2: confluence/interchange cells between parallel paths,
dimension 3: identities among confluences.
```

Identity paths are not generating moves; endpoint equality is not a
confluence cell; endpoint joinability is not proof-path coherence.  The
structural equation theory `E_geom` is serialized separately from the
vertical family `M_v` and the chosen horizontal presentation parameter.

The builder `G(M_v,M_h,E_geom)` is presentation-parameterized.  It reports a
finite computad only when the labels, contexts, substitutions, structural
equations, and permitted whiskering are generated by the explicitly declared
finite indexing data.  A finite-looking schema tuple with an unbounded hidden
index returns a typed finite-indexing obligation rather than a finite-polygraph
certificate.

The signed-occurrence rewrite presentation needed by Work 86 stays a separate
type.  An object or edge map to it exists only when literal source and target
data, orientations, occurrence images, and endpoint equations are supplied
and replayed.  Similar names or matching dimensions do not define that map.

## 5. Independent attack surface

The independent gate and read-only review must attack at least:

- a target-aware normalizer or `Phi` oracle disguised as a matcher;
- an unbounded list metavariable advertised as a bounded context;
- equality modulo an ideal, numerical sampling, or balanced debt submitted as
  exact equality;
- a named semantic inverse whose source/target data do not replay, and a
  semantic inverse advertised as an already constructed geometric lift;
- a symmetry quotient that loses a literal occurrence or stabilizer;
- a mutation after the generator digest is frozen;
- structural reindexing inserted among generating moves;
- hidden infinite label, context, substitution, or whiskering indices;
- a forged finite-computad result after an indexing obligation; and
- a signed-occurrence map without explicit endpoints and edge images.

Integer truthiness, mutable containers, digest-only identity, and stale
evidence must fail closed at every acceptance boundary.

## 6. Frozen result

The final candidate census is exact:

```text
globally indexed candidate rows:          28
exact admitted directed schemas:          18 (nine inverse pairs)
quotient-only directed schemas:             2
balanced-debt directed schemas:             2
rejected rows with first failed gate:        6
literal finite regression occurrences:     150
regression objects / generating one-cells: 49 / 152
declared regression 2-cells / 3-cells:       0 / 0
```

The schema-level default builder selects all eighteen exact candidates and is
a finite computad under its declared finite indices.  Honest proper and empty
horizontal selections also replay without changing `M_h^sem`; the empty case
does not become vacuous because the fixed combined support still contains all
four Work-82 vertical schemas.  The auxiliary 49-object, 152-one-cell path
category is only a finite ground regression census, not the definition of the
schema-level computad and not an enumeration of arbitrary context words.  A
separate 37-token context witness demonstrates generated contexts beyond that
census.

The frozen semantic/locality presentation digest is:

```text
3d303ba9ac4120c63d3aed3f9f33902147dbda2c834a55d0c96ac872e965f481
```

The no-argument presentation probe digest is:

```text
00194b992d72f03164e6f330fff2164efd1e4ae03fbdf99da31c630beaf51001
```

These values bind the candidate presentation only.  They do not anticipate
which candidates Work 85 will lift or obstruct.

## 7. Reproduction and final review

Required final commands:

```text
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/apoly-work84-exp99 \
  python experiments/exp99_geometric_polygraph.py
./lean-env.sh lake env lean EnvLean/GeometricPresentation.lean
./lean-env.sh lake build EnvLean
```

Live results:

```text
exp99:                         209 PASS, 0 FAIL
focused GeometricPresentation: PASS
aggregate EnvLean build:       PASS (8,734 jobs)
independent Python review:      APPROVED after adversarial repairs
independent Lean review:        APPROVED at the exact hash below
post-review replay:             209 PASS, 0 FAIL
```

Final implementation artifact SHA-256 values are:

```text
apoly/geometric_polygraph.py:                 b6c0078949cd61b503c662874822cccb10e9de3749922e88910453d98a4c91d2
env-lean/EnvLean/GeometricPresentation.lean:  13f9f3adb67d8cb6f159cdc6ec1ad04955fef9d6c97db0bca3f7d469f05325da
experiments/exp99_geometric_polygraph.py:     b63cdda7b0bdda8fcd2af31355a638cea681eb35196180e444fe941ee0318008
```

The numeric experiment manifest and this Work log's final hash are recorded
in `audit-4-coverage.md`: embedding the manifest here would make the four-file
manifest self-referential.

The independent Python review reconstructed symbolic and ground evaluation,
cyclic locality, occurrence stabilizers, selection tables, computad indexing,
and the signed-occurrence boundary.  It forced repairs that bind public
occurrence construction to the frozen mutually inverse registry, separate
schema generators from the auxiliary ground category, derive rather than
accept horizontal selections, and preserve the literal Work-82 vertical
manifest.  The final Lean review verified the complete 18/10/28 partition,
actual Work-79 and Work-80 adapters, full stabilizers, selected endpoint and
digest binding, the signed traversal orientation, and the finite-indexing
gate.  In particular, it confirmed an actual vertical-move constructor whose
endpoints are realized through Work-82 carriers, and fixed nonvacuous support
extraction over `M_v union M_h`, including the empty-`M_h` attack.

The predecessor replay remains part of the final gate: `exp94` through
`exp98` complete **97/97**, **145/145**, **162/162**, **146/146**, and
**124/124** respectively.

## 8. Exact nonclaims

Work 84 does not claim that any semantic candidate has a ball-preserving
geometric lift; Work 85 must discharge that obligation independently.  It
does not claim that `M_h^sem`, its later lifted subfamily, or any finite
computad generates the equality-`Phi` kernel.  It does not prove path
connectivity, bounds, coherence, convergence, finite derivation type, FI
functoriality, or representation stability.  The unrestricted Work-47 macro
calculus is not silently identified with this finite local presentation.

<!-- audit4-review-v1
{"accepted_disposition":"definition","accepted_scope":"M_h^sem is a finite semantic schema registry awaiting geometric lifts","accepted_statuses":[{"id":"geometry.semantic-move-presentation","status":"definition"}],"artifacts":[{"path":"apoly/geometric_polygraph.py","sha256":"b6c0078949cd61b503c662874822cccb10e9de3749922e88910453d98a4c91d2"},{"path":"env-lean/EnvLean/GeometricPresentation.lean","sha256":"13f9f3adb67d8cb6f159cdc6ec1ad04955fef9d6c97db0bca3f7d469f05325da"},{"path":"experiments/exp99_geometric_polygraph.py","sha256":"b63cdda7b0bdda8fcd2af31355a638cea681eb35196180e444fe941ee0318008"},{"path":"work-84.md","sha256":"a05d81973b52e04076f6a732be422bd7fc4a7e0a915664416fd49a755be6c84e"}],"attacks":[{"control":"inject an evaluator guard","description":"Reconstructed enumerate small schema instances and attack locality; the registered implementation control 'inject an evaluator guard' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"implementation","passed":true},{"control":"hide an unbounded patch","description":"Reconstructed enumerate small schema instances and attack locality; the registered implementation control 'hide an unbounded patch' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"implementation","passed":true}],"bundle_sha256":"31a3a72b71f519b899429e0dd7d2cec466dd57a74c154e4c6897aa31d95ccfb4","findings":["The exact definition disposition, ordered stable-ID statuses, and Work-84 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"a05d81973b52e04076f6a732be422bd7fc4a7e0a915664416fd49a755be6c84e","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":209,"gate":"audit4.exp99","passed":true,"stdout":"Experiment 99 complete: 209 PASS, 0 FAIL\n","stdout_sha256":"b5e54eb91534200c8b8de6a744754d28a2ea21101f2b5a1aebbfd6b4e5dd8fc8"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:05Z","reviewer":"/root","schema":"audit4-review-v1","work":84}
-->
