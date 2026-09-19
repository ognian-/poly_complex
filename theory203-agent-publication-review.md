# Theory 203 publication integration review

## Verdict

**The append-only delta construction is a good skeleton, but the publication
pipeline is not yet safe to use as the final authority gate.** Four structural
issues should be fixed before the Theory 203 publication is sealed:

1. “kernel-checked” authority is inferred from source text, not from a verified
   Lean build and axiom report;
2. the regex declaration parser loses namespaces, Unicode identifiers, and
   attributed/private declarations;
3. the cross-language “reconstruction” checks file existence rather than
   values, conventions, or artifact digests;
4. `--write` overwrites/stages publication artifacts before all checks pass and
   does not protect an already published delta from replacement.

These are integration bugs, not criticisms of the Lean mathematics. The
currently unfinished annular/integration phase, missing
`Theory203Kernel.lean`, missing final receipts, and absent Theory-203 atlas
manifests are expected pre-final conditions and are not counted as bugs.

## What was checked

- Both Python files compile with `py_compile`.
- The tests were run through their intended direct-module path:
  `PYTHONPATH=apoly python apoly/test_theory203.py`.
- The publication dry run was invoked without `--write`.
- Parent grammar and atlas manifests were reconstructed through the existing
  recursive adapters.
- A read-only in-memory atlas audit checked new-ID uniqueness, parent-ID
  collisions, edge endpoints, higher-cell incidences, and residual carriers.
- Source parsing was compared with the actual Lean spelling in the campaign
  modules.

At review time, the test suite failed only because final products were not yet
present: the annular/integration panels, final work range, barrel, formal
manifest, dependency complex, grammar/atlas delta, and search publication.
The already available finite trace, K7/TL6, resultant-orientation, and annular
client checks ran as expected. The dry publication stops at the missing barrel,
also as expected.

## Findings

### P0 — Source cleanliness is not proof authority

`source_record` assigns `kernel-checked-source` whenever five regex scans are
clean (`theory203_publication.py:87-118`). No Lean command is run and no build
receipt is consumed. Nevertheless, the manifest says its rule includes a
“successful default build” (`:121-133`), declaration nodes are unconditionally
marked kernel checked (`:151-162`), atlas theorem nodes are unconditionally
marked kernel checked (`:463-476`), and formal-module edges claim
`kernel-checked-build` (`:451-461`).

This admits several false-positive states:

- syntactically invalid or non-elaborating source with no forbidden token;
- a theorem using an imported project-local axiom;
- a source file not actually reachable from the default build;
- a stale `.olean` or manifest relative to the source digest.

It is especially unsafe that declaration authority remains
`kernel-checked-source` even when its containing module is `audit-failed`.
Because files are written before the failed panel is returned, those nodes can
be left on disk after an unsuccessful run.

**Required fix:** obtain the declaration inventory from a successful pinned
Lean invocation importing `EnvLean.Theory203Kernel`; store the exact Lean and
Mathlib revisions, root/barrel/source digests, fully qualified declarations,
and per-public theorem axiom dependencies. Only that build receipt should
authorize `kernel-checked` nodes. Propagate a failed module authority to every
contained declaration and suppress publication entirely on failure.

### P0 — The Lean declaration parser corrupts the proof atlas

The declaration regex (`:92-95`) accepts ASCII identifiers only and does not
track namespaces. Concrete current failures include:

- `coneD₂` and `coneD₁` are both recorded as `coneD`;
- `ConeH₂`, `ConeH₁`, and `ConeH₀` are all recorded as `ConeH`;
- many `inducedH₁`/`coneH₁` names are truncated at the Unicode subscript;
- `KernelClaim.holds` and `ReflectedClaim.holds` both become the route
  `[ClaimAuthority, holds]`;
- declarations beginning with `@[simp]`, `private`, `protected`, or another
  modifier are omitted;
- theorem-like lines in comments are not excluded.

Ordinal-based node IDs happen to remain unique, but labels, features, and
proof routes are incomplete or ambiguous. The output also does not contain
the theorem statements, explicit hypotheses, or true theorem-level dependency
edges promised by the integration phase; it contains source positions,
declaration kinds, and module imports.

**Required fix:** export declarations from the Lean environment rather than
parsing source with Python regex. Use fully qualified names and include type
expressions, source positions, module, declaration kind, and axiom report. If a
temporary source parser must remain, it cannot be authoritative and should be
labelled an approximate navigation index.

### P0 — “Cross-language reconstruction” currently means existence only

`cross_language_reconstruction` hardcodes expected dictionaries, then records
only `Path.exists()` (`:192-233`). It never loads the external JSON, validates
its internal digest, extracts a value, resolves the Lean declaration, or
compares the two routes. Consequently:

- changing every external value leaves the reconstruction digest unchanged;
- `all_external_artifacts_present` can be true with corrupt or unrelated JSON;
- every witness receives “independent finite agreement” without an actual
  comparison.

The cyclic hostile makes the issue visible. The Theory-202 artifact stores
`determinant: 7` and `resultant: 7`, while the exact oriented Lean theorem is
`-7`. The intended relationship is absolute-value agreement plus an orientation
correction, not exact agreement. `test_resultant_orientation_control` confirms
the two source literals but does not encode a typed comparison or verify an
artifact field explicitly declared to be absolute-valued.

The annular witness also points only to the TL4 artifact while expecting both
TL4 and TL6 dimensions.

**Required fix:** give each witness an extractor and a comparison map. Validate
the external artifact's self-digest, record its file digest, extract actual
values, and report `exact`, `mapped` (for example `abs(-7)=7`), or `mismatch`.
Use both annular artifacts. A Lean build receipt should resolve the theorem
names; source-string presence is not a theorem check.

### P0 — Writes are neither transactional nor immutable after publication

Grammar and atlas delta files are written in `publish_grammar` and
`publish_atlas` (`:323-351`, `:540-595`) before the full checks are assembled.
Formal manifests are then written before reconstruction is verified
(`:598-632`). If reconstruction or a later check fails, a partial/failed
publication remains. Re-running `--write` silently overwrites the same
Theory-203 delta and manifests; a changed source can therefore rewrite a
previously published campaign rather than append a new version.

`parent_immutable` (`:617-618`) compares a digest captured moments earlier with
the same current file, so it is tautological. It does not compare with a pinned
campaign-contract digest.

**Required fix:** compute everything read-only first, require all validation to
pass, write into a temporary staging directory, reconstruct from staging, and
atomically install. Refuse to replace an existing publication unless every byte
is identical; otherwise require a new versioned delta. Pin parent manifest and
semantic digests in the campaign contract rather than learning both at run
time.

### P1 — Phase/receipt completeness is not a publication check

`expected` returns an empty string for a missing work/evidence link (`:74-79`),
yet grammar and atlas rows are still generated. `build` does not validate all
eight phase panels, all 256 work files, receipt existence, receipt self-digests,
work/phase correspondence, or the evidence path chosen by `expected`.
`test_256_receipts` checks a few receipt fields but not `valid_digest`, panel
digest agreement, uniqueness, or the same last-link convention used by
`expected`.

**Required fix:** make complete, digest-valid panels and receipts a pre-write
gate; require every evidence address to be nonempty and existing; use one
shared evidence-link parser; and verify each receipt's panel digest and phase
bounds.

### P1 — Barrel/default-build membership check is inconsistent

`all_modules_in_default_root` is a substring search for direct imports in
`EnvLean.lean`, and `Theory203Kernel` is accepted unconditionally
(`:605-611`). This can be fooled by comments, does not prove a successful
import, and conflicts with the campaign's declared “one explicit barrel”
architecture: modules reached transitively through the barrel fail unless they
also remain direct root imports, while the barrel itself passes even if it is
not imported.

**Required fix:** make the successful `lake build EnvLean`/Lean environment
inventory authoritative. At a minimum, parse anchored imports, require the
root to import the barrel, require the barrel to import every campaign module,
and digest both files.

### P1 — Reconstruction checks are hardcoded true in dry mode

`grammar_reconstructs` and `atlas_reconstructs` begin as `True` and are only
calculated after writing (`:605-632`). A dry-run panel can therefore report
successful reconstruction without reconstructing the proposed bytes.

**Required fix:** reconstruct proposed deltas from in-memory/staged data in
both dry and write modes. Dry mode must exercise exactly the same validation as
publication mode.

### P1 — Referential integrity is currently incidental, not enforced

An independent in-memory audit found no present/predicted duplicate new IDs,
no collision with Theory 202, and no dangling new edge, higher-cell, or
residual reference. Grammar production names and predicted production IDs are
also collision-free. This is a positive result.

Neither script nor tests enforce those properties, however. Tests do not check
edge IDs, endpoints, higher-cell incidence, residual carriers, global counts,
evidence paths, or uniqueness across parent plus delta. The dependency test
does not validate edge counts/references. One semantic omission was found:
the `common-spine-cone` higher cell names a cone relation but omits the
`TwoTermMappingCone` module from its incidence (`:489-495`).

**Required fix:** add a shared atlas validator over the fully materialized
target and include `t203-formal-twotermmappingcone` in that cell (raising its
incidence/rank accordingly).

### P1 — Grammar executability is overstated

All formal schemas except the one whose name contains `Search` are labelled
`semantic_executable: true` (`:306-319`), but the publication file supplies no
executor registry or callable semantics for these productions. In particular,
manual adjudication is marked executable merely because its name lacks
`Search`.

**Required fix:** default these rows to non-executable until an executor address
and a tested implementation are registered. Treat “kernel-gated schema” and
“semantically executable operation” as distinct fields.

## Digest and append-only strengths worth retaining

The following parts are sound and should be preserved:

- parent grammar and atlas manifests are recursively reconstructed before use;
- parent manifest and parent semantic digests are embedded in each new
  manifest;
- delta bytes, lengths, ordinals, target collection digests, and target
  semantic digests are deterministic and checked by the existing adapters;
- canonical JSON encoding is stable;
- the generated target is genuinely `parent + delta`, not a mutation of parent
  collections;
- search candidates are explicitly proposal-only with zero automatic
  promotion;
- current atlas node/edge/cell/residual addresses are referentially coherent,
  conditional on completion of the missing barrel and final receipts.

## Test-suite gaps

Before closure, `test_theory203.py` should additionally verify:

1. the publication panel itself is digest-valid and has zero failures;
2. every receipt is digest-valid and agrees with its panel digest;
3. every manifest source hash equals the current source and the recorded build
   receipt covers that exact hash;
4. fully qualified declaration names are unique and resolve in Lean;
5. external reconstruction values/digests and comparison maps, including the
   signed-versus-absolute cyclic control;
6. parent/delta IDs, atlas references, counts, evidence paths, and global
   frontier references;
7. grammar production IDs/ordinals and evidence addresses;
8. a second publication attempt is byte-identical or rejected;
9. deliberate hostile fixtures (broken source, imported custom axiom, missing
   evidence, dangling incidence, changed parent, and mismatched external
   value) all make publication fail before any durable write.

## Recommended disposition

Do not run the current script with `--write` as the final publication step.
First replace the regex/kernel authority bridge, implement actual
cross-language comparisons, make validation transactional and immutable, and
add the completeness/referential tests above. After those changes, the core
delta/digest machinery is suitable for Theory 203 closure.
