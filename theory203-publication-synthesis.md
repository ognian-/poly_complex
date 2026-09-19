# Theory 203 publication synthesis

Theory 203 is closed by an authority-safe publication rather than by a count
of generated files. The closure binds together:

- Works 19361--19616 and their eight green phase panels;
- fifteen Lean modules in one default-build barrel;
- a Lean environment export of fully qualified declarations, types, owning
  modules, and axiom dependencies;
- three independent mathematical reviews;
- exact or explicitly mapped reconstruction of the shared Theory-202 finite
  witnesses;
- an append-only grammar and global-atlas delta;
- twelve manually authored, authority-aware search candidates with zero
  automatic promotion;
- a comprehensive, curated repository-bounded catalog of 23 successor themes.

## Authority gate

The publication review exposed a crucial difference between clean source and
kernel authority. A regex can notice the word `theorem`; it cannot determine
the declaration's elaborated identity, namespace, type, imports, or axiom
closure. The final gate therefore runs the pinned Lean build and imports
`EnvLean.Theory203Kernel`. `Theory203Export.lean` then reads Lean's environment
and emits the owned declarations.

This catches cases that a prefix parser would miss. For example, the cyclic
module introduces a theorem in the `Polynomial` namespace, and the annular
Gram module introduces an extension theorem under an action namespace. Their
owning modules come from Lean's declaration table, not from their printed
prefixes.

Only the foundational set

```text
propext, Classical.choice, Quot.sound
```

is accepted. `sorry`, `admit`, `native_decide`, project-local axioms, unsafe
declarations, and `Prop := True` shadows are independent fail-closed gates.

## Reconstruction gate

The cross-language record validates both the internal digest and file hash of
every external artifact, resolves every cited Lean declaration, extracts the
actual external values, and assigns one of three comparison statuses:

| Witness | Formal value | External value | Status |
|---|---:|---:|---|
| two trace separators | `(2,0)`, `(8,0)` | `(2,0)`, `(8,0)` | exact |
| conditional K7/TL6 cone | `(120,266,0)` | `(120,266,0)` | conditional conclusion-schema match |
| oriented cyclic determinant | `-7` | `+7` | mapped by absolute value |
| TL4/TL6 dimensions | not formalized | `2`, `5` | external-only, scoped |

Thus “independent agreement” never hides an orientation map or a missing
formal client.

## Append-only and transactional gate

The Theory-202 grammar and atlas parents are pinned by manifest hash and
semantic digest in a separate sealed record. All proposed Theory-203 bytes are
constructed in memory, checked for ID collisions, dangling edges/incidences,
missing evidence, counts, ordinals, and executor overclaims, and then rebuilt
through the existing recursive adapters in a temporary staging directory.
Only after every check passes are the final files installed through atomic
same-directory renames.

An existing identical publication is accepted as an idempotent no-op. A
differing tracked publication can never be overwritten. The one-time
`--replace-draft` path applies only to untracked pre-review drafts.

The earlier phase receipts are intentionally not rewritten to add fields.
Their exact bytes, the corresponding claim documents, and all Work records
are frozen in a sealed 256-entry SHA-256 completeness index, together with
the panel digest and phase address for each receipt. This preserves append-only
history while supplying the missing integrity boundary.

## Hostile suite

The final test suite exercises 22 positive and hostile cases, including:

- broken source and a custom axiom;
- changed parent pins;
- an external `-7` versus `8` mismatch;
- dangling higher-cell incidence;
- a grammar production marked executable without an executor;
- attempted replacement of differing tracked publication bytes;
- absent or mismatched Work, receipt, panel, and evidence addresses.

It also independently reconstructs the full grammar and atlas through their
recursive adapters and checks that the common-spine higher cell includes the
previously omitted two-term mapping-cone module.

## Semantic checkpoints

The campaign uses eight commits, one for each independently meaningful and
validated state:

1. authority and pinned toolchain;
2. trace separation;
3. graph chains;
4. common-spine cones;
5. cyclic representation and covers;
6. resultant orientation;
7. annular matching and Gram kernels;
8. publication, reviews, atlas integration, and successor synthesis.

The 256 Work records and their evidence retain fine recovery granularity
without turning version history into 256 nearly simultaneous commits.

## Closure verdict

Theory 203 succeeds at selective formal recovery. It does not close the
analytic Fuglede--Kadison limit, the `K_7` two-cell lift, the canonical
annular surgery law, full Temperley--Lieb relations, matrix positivity,
perfectoid comparison, superrigidity, Langlands, or classic Hodge. It does
make their finite algebraic prerequisites, authority boundaries, and missing
adapters substantially easier to state and search.

The full ranked frontier is in
`theory203-agent-frontier-cartography.md`; its machine-readable form is
`theory203-successor-catalog.json`.
