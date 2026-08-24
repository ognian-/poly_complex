# Work 79 — Audit-4 contracts, source adapters, and theorem-ledger gate

Status: complete and independently reviewed.

Work 79 opens Audit 4 by freezing the quantified object and the meaning of
finite local generation before any generator search sees an answer.  It is a
definition and trust gate.  It does not promote any inherited theorem, close
the global geometric-kernel question, or certify a future Work from its plan.

Artifacts:

- `apoly/audit4_contracts.py` — executable object, locality, evidence,
  source-adapter, effort, stage, artifact, and ledger contracts;
- `env-lean/EnvLean/GeometricKernelContracts.lean` — stable algebraic contract
  surface for exact labels, signed occurrences, move kinds, and the soundness
  boundary;
- `experiments/exp94_audit4_contracts.py` — deterministic fail-closed Work-79
  gate;
- `audit-4.md` — independently reviewed campaign specification;
- `audit-4-coverage.md` — cumulative 103-row human parity surface;
- `theorem-ledger.json` — immutable 81-row inherited prefix plus 22 Audit-4
  identifiers; and
- this Work log.

The artifact names above are the required integration surface, not an assertion
that an unrun artifact has passed.  Live execution and review outcomes are
recorded only in Section 8.

## 1. Frozen mathematical object boundary

The executable contract must represent the Audit-4 arithmetic macroball as the
two-level object

```text
certified triangulated PL 3-ball T
                 -> regular semantic boundary macrocomplex S
                 -> signed occurrence multiset U(S)
                 -> Z[X].
```

The coefficient ring is the integer polynomial ring on atomic semantic labels.
Semantic vertex decorations, not independent face weights, provide the
arithmetic: `0` makes a face inactive and `-1` contributes its sign.  `Phi` is
the sum of products around semantic polygonal macrofaces.  A sum over fine
boundary triangles is a separately named diagnostic and cannot replace the
semantic evaluator.  This preserves arbitrary monomial degree and the original
vertex-product semantics without contradicting the inherited triangle-degree
obstruction.

The carrier is connected and oriented.  Equality is label-preserving oriented
cellular isomorphism with explicit semantic/fine data; it is not equality of a
printed serialization or of `Phi`.  The zero-polynomial representative is a
declared constructor, not an empty or malformed carrier.  `RecognizedBall` may
retain the pinned backend trust of Work 61, while `CertifiedBall` requires a
locally replayable certificate.  No implicit coercion erases that distinction.

Work 79 freezes these types and distinctions; Work 80 constructs the full
immutable macroball implementation, and Work 81 constructs proof-producing
carrier certificates.

## 2. Finite locality and move evidence

A finite local schema has a uniformly bounded changed subcomplex, a finite
outer interface, effective matching, atomic-label substitution, and
interface-preserving insertion into an unchanged context.  An arbitrary
unchanged context word may be transported, but a list or whole-input
metavariable may not hide unbounded changed incidence.  The schema cannot
mention the requested target, invoke `Phi` or a polynomial-equality oracle as
its applicability guard, perform arbitrary hidden redecoration, or use a
retained inverse certificate as a forward generator.

The evidence kinds are disjoint:

```text
M_exact          one edge has literal defect zero in Z[X]
M_quotient(I)    one edge is sound only after quotienting by I
M_debt           only a balanced path telescope has total defect zero.
```

Only `M_exact` may enter the edge presentation used by the central geometric
kernel implication.  Quotient and debt evidence remain useful diagnostics but
cannot be silently promoted.  A finite Python tuple of schema constructors is
also not automatically a finite polygraph: Work 94 must separately exhibit a
finite computad and finite homotopy basis at the exact claimed scope.

The Work-79 adversarial gate therefore includes at least these forgeries:

- an unbounded changed patch hidden in a list metavariable;
- a schema guard that invokes `Phi`;
- an occurrence inverse presented as a move generator;
- a quotient-sound edge inserted into `M_exact`;
- a source theorem adapter with a boundary hypothesis removed; and
- a new narrow Audit-4 result used to overwrite a broader inherited record.

Each must fail closed.  Merely documenting the intended prohibition is not an
executable exit condition.

## 3. Source-local theorem adapters

The source manifest pins only the statements later Works may actually use.
Every pin stores a primary locator, a source-local statement, the hypotheses
needed here, a data-to-hypothesis adapter, and obligations deliberately left
outside trusted code.

| source | permitted Audit-4 use | hypothesis that must remain visible |
|---|---|---|
| Casali, DOI `10.1007/BF01263566` | relative bistellar connectivity | triangulations agree on the boundary and satisfy the source PL-manifold scope |
| Pachner, DOI `10.1016/S0195-6698(13)80080-7` | ambient PL move/shelling theorem | source move and PL-homeomorphism hypotheses, not decorated macroface semantics |
| Squier--Otto--Kobayashi, DOI `10.1016/0304-3975(94)90175-9` | finite complete presentation/FDT implication | exact string-rewriting and monoid finiteness assumptions |
| Guiraud--Malbos, `arXiv:0810.1442` | finite Tietze and critical-branching transfer | the additional finite-indexing and polygraphic hypotheses |
| Dupont--Malbos, `arXiv:1810.08184` | coherent completion modulo equations | the raw square, normalization, and modulo-presentation hypotheses |
| Mijatovic, `arXiv:math/0008107` | possible quantitative carrier bound | the theorem's `S^3` scope, not arbitrary decorated balls with boundary |

A name, DOI, abstract summary, or folklore reformulation is not an adapter.
In particular, Casali/Pachner do not by themselves prove the horizontal
semantic theorem, Squier does not turn endpoint joins into proof cells, and an
`S^3` simplification bound does not automatically bound fixed-boundary
decorated-ball paths.

## 4. Preregistered effort and dependency contract

The campaign manifest has 100 unique unit IDs and charges each unit once:

```text
65 units: central kernel, carrier, path, circuit boundary, UAPoly, capstone
20 units: proof-level AC/geometric coherence, FDT, and higher maps
15 units: typed detector/rescue research.
```

Each unit has an owner, lane, capped maximum work, required attack, and—where
applicable—a candidate relation.  The fifteen creative units use the frozen
IDs

```text
assoc-1 assoc-2 share-1 pit-1 pit-2
squier-1 squier-2 fi-1 mono-1 mono-2
spatial-1 kz-1 hh-1 matroid-1 matroid-2.
```

Every one of the ten Detour relation rows receives at least one unit.  The
associahedral-gap, PIT, Squier-loop, monodromy, and matroid-rigidity rows receive
the five second units.  Equal dimensions, analogy, or a bounded screen cannot
count as a typed map, and the detector lane cannot modify the frozen move
presentation without reopening its dependent Works.

The twenty Work stages are exactly 79 through 98 and the experiment mapping is
exactly `Work w -> exp(w+15)`, namely `exp94` through `exp113`.  The dependency
graph is the one in `audit-4.md`: Work 87 waits for the final Work-85 move
digest; Work 88 depends on Works 82, 86, and 87; the geometric branch of Work
93 waits for Work 85; Work 95 waits for Works 83--85 and 94; and Work 98 waits
for every preceding Work.  Works 81, 85, 88, 94, and 98 have enhanced
independent-review gates.

## 5. Exact ledger migration

The Work-78 ledger is the authoritative inherited snapshot.  Work 79 changes
only the top-level live-work metadata and appends Audit-4 entries:

```text
updated_after_work = 79
audit3_completed_after_work = 67
detour1_started_after_work = 68
detour1_completed_after_work = 78
audit4_started_after_work = 79
```

The first 81 record objects compare equal, in order, to the Work-78 ledger.
The first 81 artifact-index keys have the same order and every inherited
artifact list compares equal.  Their canonical JSON digests are:

```text
records:  d3bdbcc6a46749279ef307be8080dca37455a232c4dc62989ff073f278d339bc
artifacts: 68731e4c91b3912d63fdb7df4e2ca32d1ebc5e71d9fe391bd892f48afffabda9
artifact-key order: 664ae141a745a34f433052f90ed343ebb6e0d84e3e76bd20a5c5d8861cd2c661
```

The append contains 22 unique records and matching artifact entries, for 103
records and 103 artifact rows.  `audit4.contracts` is `definition`; all other
new rows are `open`.  Future records point only to `audit-4.md` and
`audit-4-coverage.md`, both existing planning evidence, until their Work
creates reviewed artifacts.  This avoids claiming evidence from a nonexistent
file and preserves the inherited artifact-existence gate.

The 22 appended identifiers, in exact order, are:

```text
audit4.contracts
geometry.macroball-contract
carrier.local-proof-recognition
geometry.boundary-fibration
geometry.kernel-gap
geometry.semantic-move-presentation
geometry.finite-move-presentation
geometry.kernel-gadgets
geometry.kernel-reduction
geometry.kernel-falsifier
geometry.kernel-finite-generation
geometry.kernel-paths
geometry.kernel-path-complexity
geometry.circuit-encoder
rewrite.ac-proof-presentation
rewrite.ac-mixed-completion
rewrite.geometric-mixed-completion
rewrite.geometric-fdt
rewrite.higher-linearization
geometry.detector-sieve
category.geometric-uapoly
audit4.capstone
```

The inherited records remain guarded exactly as planned.  In particular,
`rewrite.unrestricted-evaluation-connectivity`, `rewrite.fdt`,
`rewrite.four-rule-ac-convergence`, and `rewrite.four-rule-fdt` remain `open`;
`category.uapoly-universality` remains `conditional`; and
`carrier.global-recognition` retains its original relative trust statement.
A later narrow result updates its new narrow record, not one of those inherited
rows.

## 6. Human parity and historical snapshots

`audit-4-coverage.md` contains all 103 identifiers exactly once in machine
order.  Its first 81 table rows are the literal ordered human-row prefix from
`detour-1-coverage.md`: machine status, mapped Markdown disposition, and human
coverage wording are unchanged.  It records the Audit-4 metadata, the two
canonical inherited-prefix digests, all twenty stage gates, and the Work-79
nonclaims.

The exact historical layers therefore remain independently auditable:

```text
Audit 3: 70 frozen records through Work 67
Detour 1: those 70 plus 11 frozen records through Work 78
Audit 4 live surface at Work 79: those 81 plus 22 planned/new records.
```

Cardinality alone is not the historical check.  Record payloads, artifact
lists, ordering, and human rows must agree with their snapshots.

## 7. Reproduction and adversarial replay

Run the Work-79 experiment in Environment A with a fresh external cache:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work79-pycache \
  python experiments/exp94_audit4_contracts.py
```

Run the Lean contract with the repository's pinned toolchain from
`env-lean/`.  The proportional regression surface must include at least
`exp54`, `exp62`, `exp76`--`exp78`, `exp82`, and `exp83`--`exp93`; any direct
historical dependency adds its own gate.

The final integrated replay used fresh external bytecode caches.  The
independent reviewer reconstructed the quantifier/locality table, forged a
broad-ledger promotion, attacked the principal malformed inputs, compared the
81-row prefixes, and replayed the repaired tree.  Exact outcomes follow.

## 8. Live integration and independent review

- `exp94` result: **97 PASS, 0 FAIL** under Environment A with a fresh
  external `PYTHONPYCACHEPREFIX`.
- Lean result: the focused module and aggregate `lake build EnvLean` both
  exited zero under Lean `4.33.0`; the aggregate built **8,730 jobs**.  The
  printed axiom surface contains only standard Mathlib dependencies
  (`propext`, `Classical.choice`, and `Quot.sound`) and no project axiom,
  `sorry`, or proof placeholder.
- Historical regression result: final spot gates `exp54`, `exp62`, and
  repaired `exp83` reported **56**, **56**, and **80** passing checks.  A
  provenance-tracked clean `exp93` replay started at
  `2026-08-15T06:39:53Z` with cache
  `/tmp/apoly-work79-final-exp93.i5mQJo`; it ran all 14 historical gates
  (**1,043** advertised checks), all ten Detour gates (**812** advertised
  checks), and finished **109 PASS, 0 FAIL**, exit zero, in 1,213.034 seconds.
- Runtime assignment: implementation was split across `/root`,
  `/root/work79_python`, `/root/work79_lean`, and `/root/work79_ledger`;
  `/root/work79_review` was the disjoint read-only adversarial reviewer and
  `/root/work79_regressions` independently replayed the final regression
  surface on 2026-08-15.
- Reviewed targets: canonical contract-manifest digest
  `cd9035c9ecf69e76ae0217d12692201d9b8b4008991ea548e1dbf1c6f36dbc4f`;
  Python implementation SHA-256
  `5857bcad016164baba7837f48f911bc302f0cb4555d0da044a2e702fa62a9b74`;
  experiment SHA-256
  `8b3ff870eebfb3a3834529d932ba9dc32aaa1a83ebd57c38803186498998bc04`;
  and final Lean SHA-256
  `a6d3c1f740990be72fd734397e879ba5cc436ec9eb507bc8d37e18f81ba9b70b`.

The first adversarial read refused sign-off because locality admitted arbitrary
numeric caps and insufficiently structural patches; source hashes could be
mistaken for discharged obligations; role units could double-charge work;
forward and reverse declarations were not load-bearing enough; and inherited
artifact ordering was not separately hashed.  Repairs replaced locality with
a closed finite patch AST and per-schema derived bounds, made all six source
adapters retain typed verification debt, froze 100 distinct objectives and
disjoint role slots, admitted forward schemata through one frozen registry,
and added the ordered-prefix digest.

A second pass found that Lean's raw incidence and interface indices could be
dangling, self-referential, or duplicated.  `LocalPatch.WellFormed` now checks
in-range endpoints and ports, non-self/unique incidence pairs, and unique
interface attachments; every `LocalSchema` carries left/right proofs and
substitution preserves them.  The final reviewer independently compiled SHA
`a6d3c1f...`, replayed all 97 Python checks, and found no remaining blocker.
The machine status `definition` still says only that this is a reviewed
contract gate; none of the later geometric theorems follows from it.

## 9. Exact nonclaims

Work 79 proves none of the following:

- local proof-producing recognition for every admitted carrier;
- fixed-boundary relative Pachner connectivity for the decorated type;
- finite generation of the semantic or geometric `Phi` kernel;
- existence or completeness of any Work-84/85 move family;
- a global normal form, path compiler, path-size bound, or lower obstruction;
- a polynomial-size circuit-to-geometric-ball encoder or geometric PIT
  reduction;
- proof-level AC convergence, coherent completion, or finite derivation type;
- a nonzero higher/Koszul comparison, honest `FI_*` module, or representation
  stability;
- recovery of any Detour analogy as a theorem; or
- geometric `UAPoly` injectivity.

Those statements remain assigned to later Works with their original positive,
negative, conditional, and exact-open exits intact.

<!-- audit4-review-v1
{"accepted_disposition":"definition","accepted_scope":"the exact campaign boundary is executable and proves no geometric theorem","accepted_statuses":[{"id":"audit4.contracts","status":"definition"}],"artifacts":[{"path":"apoly/audit4_contracts.py","sha256":"5857bcad016164baba7837f48f911bc302f0cb4555d0da044a2e702fa62a9b74"},{"path":"env-lean/EnvLean/GeometricKernelContracts.lean","sha256":"a6d3c1f740990be72fd734397e879ba5cc436ec9eb507bc8d37e18f81ba9b70b"},{"path":"experiments/exp94_audit4_contracts.py","sha256":"8b3ff870eebfb3a3834529d932ba9dc32aaa1a83ebd57c38803186498998bc04"},{"path":"work-79.md","sha256":"d3f2128e451fe700e194428f565c3c0904d4b49e70dfa6e554f40ee807951b2b"},{"path":"audit-4.md","sha256":"b851826b80380658d2fbffed14778ffc40223e4a802b5d644791c8a4bed5fbae"},{"path":"audit-4-coverage.md","sha256":"978cc87ee0e79d29228b0b35348c436164191cbc4f3a2796da6a43f702b64c3e"},{"path":"theorem-ledger.json","sha256":"68eb26570f1613ee975cf9e0e4bca83a054f683d3fa7d28fe795b0731195512f"}],"attacks":[{"control":"forge a broad-ledger promotion","description":"Reconstructed reconstruct quantifiers and locality; the registered mathematical control 'forge a broad-ledger promotion' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true}],"bundle_sha256":"f7a40dafae89342c425a26841cfd481faf05e551b1fccba0d6fc13be7bea201d","findings":["The exact definition disposition, ordered stable-ID statuses, and Work-79 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"d3f2128e451fe700e194428f565c3c0904d4b49e70dfa6e554f40ee807951b2b","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":97,"gate":"audit4.exp94","passed":true,"stdout":"Experiment 94 complete: 97 PASS, 0 FAIL\n","stdout_sha256":"e8661f8906aa2767c8801677b7f36cfdd4d4dcde1c2aea64bb3ae2ba88c51ef4"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:00Z","reviewer":"/root","schema":"audit4-review-v1","work":79}
-->
