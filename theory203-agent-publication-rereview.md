# Theory 203 hardened publication rereview

## Verdict

**PASS.** The four original P0 findings and five original P1 findings are now
closed or explicitly, safely dispositioned. I found no remaining P0/P1 blocker
to publishing Theory 203 as one reviewed Git state.

This verdict is narrower than saying that every desirable provenance feature
has been implemented. In particular, the dependency complex intentionally
records module-level imports rather than pretending to know theorem-level proof
dependencies, and the 256 historical receipts intentionally remain legacy
objects without self-digests. Both limitations are now represented honestly
and are covered by stronger enclosing receipts.

## Checks run

- `PYTHONPATH=apoly python3 apoly/test_theory203.py -v`: **23/23 passed**.
- `PYTHONPATH=apoly python3 apoly/theory203_publication.py`: **0 failures;
  all 15 publication checks true**. This exercised a fresh default Lean build,
  environment export, cross-language reconstruction, and staged grammar/atlas
  reconstruction without writing.
- `python3 -m py_compile apoly/theory203_publication.py
  apoly/test_theory203.py`: passed.
- A separate `Theory203Export.lean` run emitted **668 declarations in 15
  modules**, with 668 unique fully qualified names. After canonical sorting,
  the result was byte-for-byte equal as JSON objects to the declaration array
  in `theory203-lean-build-receipt.json`.
- A fresh post-correction dry publication regenerated the complete boundary in
  memory, rebuilt the Lean target, and passed all staged checks. The installed
  panel and all seven sealed packets it names are digest-valid and mutually
  consistent.
- The installed grammar reconstructs to 23,927 productions with its recorded
  target digest. The installed atlas reconstructs to its recorded semantic
  digest and has unique IDs at the recorded counts: 22,309 nodes, 23,960
  edges, 5,333 higher cells, 165,926 proof routes, and 4,193 residual
  signatures.
- Independent reference checks found no dangling new edge endpoint,
  higher-cell incidence, residual carrier, Theory-203 frontier, or evidence
  path. Every delta file hash, record count, and grammar/atlas target digest
  agrees with its manifest.
- `theory203-publication-panel.json` and all seven sealed packets it names have
  valid internal digests; every named digest and both grammar/atlas target
  digests agree with the installed artifact.
- The v3 completeness packet independently rechecked all **768** content
  hashes: receipt, claim document, and Work record for each of 256 Works. All
  three address sets are unique, every Work links to the recorded document and
  receipt, and no stale hash remains after the final FiniteQuiver wording
  correction.
- The corrected authority statuses are present in both source and installed
  atlas: K7/TL6 is `conditional-schema-match` /
  `exact-conditional-client`; annular TL is `external-only-scoped` /
  `partial-kernel`; proof-aware reflection is `proposal-gated`.
- The candidate packet is explicitly a manually authored scaffold: no search
  executor, `generated_by_relaxed_engine: false`, and zero promotion. The 23
  successor themes are labelled researched proposals in a *curated,
  repository-bounded* catalog whose completeness claim explicitly denies
  mechanically proved corpus exhaustion.

## Original-finding closure matrix

| Original finding | Result | Evidence and disposition |
|---|---|---|
| P0: source cleanliness was treated as proof authority | **PASS** | `lean_build_receipt` now runs the default `EnvLean` build and the Lean exporter before assigning authority. The exporter derives declarations from the elaborated environment and calls `Lean.collectAxioms`. All 668 exported declarations have axiom closure contained in `Classical.choice`, `propext`, and `Quot.sound`; no project axiom occurs. The receipt binds root, barrel, exporter, and all 15 campaign source hashes. Static scanning is now only an additional fail-closed hostile gate. |
| P0: regex declaration parser corrupted names and scope | **PASS** | Python source parsing is no longer the declaration inventory. The exporter supplies owning module, fully qualified Unicode name, declaration kind, elaborated type, signature, and axiom closure. Current output includes names with Unicode subscripts and correctly distinguishes namespace-qualified declarations. Internal/private implementation details and source positions are not exported; that is safe because no claim is made that the atlas is a source-navigation database. |
| P0: cross-language reconstruction checked existence only | **PASS** | All five external JSON inputs are loaded, self-digest checked, file-hashed, and field-extracted. The trace witness compares exactly. K7/TL6 is correctly weaker: the external value matches the conclusion of a conditional Lean theorem but does not discharge its native graph-certificate premises, so it is `conditional-schema-match`, not exact agreement. The cyclic witness records the typed orientation map `abs(-7) = 7`; both TL4 and TL6 artifacts are present. The annular client is deliberately `external-only-scoped` and the atlas stack is `partial-kernel`, because native enumeration/full affine relations are not formalized. All named Lean declarations resolve in the environment export. |
| P0: writes occurred before validation and allowed publication replacement | **PASS under the repository publication model** | All outputs are constructed and checked first; proposed grammar and atlas bytes reconstruct from a temporary stage even in dry mode; every destination is preflighted before the first write; each changed file is installed by same-directory atomic rename. A differing tracked target is always rejected, and `--replace-draft` applies only to untracked draft output. The post-correction dry build, sealed-packet checks, and installed grammar/atlas reconstructions all agree. A process crash can still leave a subset of *untracked draft* files because POSIX cannot atomically rename files across these directories; the reviewed Git commit remains the atomic publication event. Installing the final panel last would be useful defense in depth, but this is no longer the former validation/authority bug. |
| P1: phase/receipt completeness was not gated | **PASS, with explicit legacy policy** | The v3 completeness gate requires eight digest-valid, green phase panels and exactly 256 uniquely addressed Work receipts over 19361--19616. It checks work/phase scope, zero failures, zero promotions, panel filename/digest, document existence, and the Work-to-document/evidence links. Its sealed index binds all 256 receipts, 256 claim documents, and 256 Work records by SHA-256; all 768 hashes rechecked successfully after the last documentation correction. The legacy receipts themselves remain byte-for-byte unchanged and lack self-digests, exactly as the policy states. This enclosing triple-hash index is a safe append-only disposition of the self-digest requirement. |
| P1: barrel/default-build check was inconsistent | **PASS** | Anchored imports require the default root to import `EnvLean.Theory203Kernel`; the barrel must import exactly all fourteen non-barrel campaign modules; the fresh default build succeeds. Root and barrel hashes/import lists are in the build receipt. |
| P1: dry reconstruction flags were hardcoded true | **PASS** | `staged_adapter_validation` writes proposed bytes only to a temporary directory and invokes the real recursive grammar and atlas adapters in both dry and write modes. The fresh dry run returned both staged checks true. |
| P1: referential integrity was incidental | **PASS** | `validate_atlas` checks parent collisions, new and target uniqueness, edge endpoints, higher-cell incidence, residual carriers, Theory-203 frontiers, evidence paths, and global counts before publication. The `common-spine-cone` incidence now includes `t203-formal-twotermmappingcone`. The independent full-target audit also passed. |
| P1: grammar executability was overstated | **PASS** | Every one of the 284 new productions has `semantic_executable: false` and `executor: null`. Kernel-gated schema/status is kept separate from callable execution, and validation rejects any executable row without an executor. |

## Test-gap disposition

The strengthened tests cover the green/digest-valid final panel, source/build
hash agreement, unique environment declarations, exact and mapped external
comparisons, parent pins, installed recursive reconstruction, evidence
addresses, the mapping-cone incidence, proposal-only search, and hostile cases
for source placeholders, external mismatch, changed parent pins, dangling
incidence, unbacked executability, and immutable-install decisions.

Two earlier requested hostile scenarios are established primarily by the
implementation rather than by constructing a temporary Lean project in the
unit suite: an imported custom axiom is rejected by the exported
`collectAxioms` closure, and a missing Work/evidence target makes `expected`
raise before outputs are assembled. The live corpus exercises the corresponding
positive paths, and the fresh dry publisher proves they currently pass. This is
adequate for publication; isolated fixture tests would still be useful future
regression coverage.

The added twenty-third test also prevents two subtler authority regressions:
the dependency packet must continue to say theorem-level dependencies are not
exported, and the candidate packet must remain manual, non-executable, and not
mislabelled as output from the relaxed engine. The successor-catalog test now
requires wording that distinguishes comprehensive thematic cartography from a
proof of exhaustive coverage.

## Non-blocking hardening opportunities

1. Install collection data first, manifests second, and the publication panel
   strictly last, or use a versioned bundle plus one final pointer. That would
   make crash recovery clearer even before the atomic Git commit.
2. If theorem-level dependency search becomes important, add a separately
   typed declaration-reference export. The present graph correctly labels its
   arrows as module imports and explicitly warns that theorem-level use may be
   finer; it should not be silently reinterpreted as a proof-term dependency
   graph.

The earlier detached-toolchain recommendation is now closed: the build receipt
binds `lake-manifest.json`, `lakefile.toml`, `lean-toolchain`, and `lean-env.sh`
and records the resolved Mathlib revision
`db584cd6d46c92f209a44c0f1c829460d327499d`.

## Final disposition

The hardened v2 boundary fixes the former authority inflation, name loss,
existence-only reconstruction, pre-validation writing, completeness gap,
barrel ambiguity, dry-run fiction, dangling-incidence risk, and executability
overclaim. The preserved legacy receipts are safely enclosed rather than
silently rewritten; conditional and partial clients stay visibly conditional
and partial; manual candidates and curated future themes are not presented as
engine discoveries or exhaustive results. **No remaining blocker was found
for Theory 203 closure.**
