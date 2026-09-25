# Theory268 — independent publication review

Verdict: the final publication and companion code, together with the actual
generated artifacts, pass this scoped integrity review. No blocking defect
was found. This is advisory code/data review, not a new mathematical admission
or an independent reproof of the campaign's theorems. Automatic promotions
remain zero.

The exact inputs are pinned in
[the review receipt](theory268-publication-independent-review.json).
The reviewed publication script has digest
`3b56487ca90176bf31a94ee4ea0bae04b69f9a60e9438ef7e24cb4791e688b9c`;
the companion generator has digest
`f90904563d6e4eee083a95aa954d41c002b120fb9a8803d4434eafc76f9ff4ad`.

## Parent, append, and roundtrip

The parent is the corrected Theory267 atlas `manifest-v3.json`, not its
superseded first version. Its file and semantic digests agree. Reconstruction
preserves each old collection as an exact prefix. All new IDs are unique;
new edges have existing endpoints and every new higher-cell incidence names
an existing edge.

| Collection | Parent | Added | Current |
| --- | ---: | ---: | ---: |
| Nodes | 27251 | 25 | 27276 |
| Edges | 29054 | 34 | 29088 |
| Higher cells | 5739 | 4 | 5743 |
| Proof routes | 169226 | 14 | 169240 |
| Residuals | 5173 | 14 | 5187 |
| Grammar | 44457 | 4 | 44461 |
| Coordinates | 548 | 6 | 554 |

The grammar reconstructs through P44461; its four new arities, ordered input
sorts and output sorts match the actual native rules. It preserves
`semantic_executable=false` and `executor=null`: a declaration is not an
automatic record-to-operand conversion. The central-multiplicity primitive
takes a fan certificate and a character; its named user interface separately
constructs that fan from supplied raw input.

The coordinate chain reconstructs to 554 records. Its JSON and JSONL copies
agree, as do all six shapes, axis-label lengths, value hashes, typed hashes,
semantic hashes and the new metadata digest. Work addresses 38764–38794 are
31 recovery units, explicitly not 31 additional theorems.

These checks used the existing read-only `fast_materialize`,
`reconstruct_grammar` and `coordinate_chain` APIs under the audited Python
environment, with independent prefix, ID, incidence, shape and digest
assertions. No publication build was invoked by this reviewer.

## Coordinate values and authority

All six published vectors were independently compared with their actual
receipts, rather than accepted from the generator's literals:

| Coordinate | Exact ordered values |
| --- | --- |
| fan4 | 4, 7, 10, 1 |
| interior | 16, 128, 8 |
| AC-graph | 3241, 7092, 1629, 11 |
| AC-costs | 786, 632, 632, 274, 284, 284, 45374 |
| orientation | 3, 3, 2, 5, 56, 840 |
| native | 7, 1, 3, 1, 1, 15 |

The AC costs were recomputed by summing only the twelve `fresh-*` cases.
The orientation vector comes from the independently found post-freeze
hostile, not the prospective panel. The native vector counts thirteen primary
controls and fifteen callbacks; its separately retained feedback uses two
additional callbacks. Counts in Z do not erase the underlying geometric,
word, coefficient or experiment receivers.

Source foundations, receiver-local main proofs, exact finite computations,
bounded search observations and the four Lean arithmetic kernels remain
distinct in the admitted arguments and scoped component records. The
published mechanism cells explicitly are not equalities or chain
boundaries. Eight octic endpoints and support survival, unrestricted solid
exchange, and orientation-sensitive capped AC search remain residuals.
The historical source-role registry's 279845 records are not 279845 native
executors. The role-retrieval component makes no installed ranking-improvement
claim.

## Snapshots, pins, and companions

The new-publication scan checked 260 evidence-pin occurrences across 102
distinct paths, including the work evidence. None pins the maintained
`search-manual.md` or `search-current.json`. The immutable manual snapshot
equals the maintained manual at review time, and the immutable configuration's
data matches Theory268's actual `CURRENT`. Ordinary path references to
maintained entry points are not represented as immutable content evidence.
The final closure-validation reference is explicitly deferred.

The companion generator was executed with `install` replaced by an
in-memory collector and pins resolved against collected bytes. All four
outputs match the published files byte-for-byte; no companion file was
written by this reviewer. Its 18 evidence-pin occurrences (16 distinct paths),
52 implementation pins, environment digest and fourteen canonical trajectory
digests all verify.

The policy exports thirteen primary trajectories plus one feedback trajectory:
nine toric, three coefficient and two AC rows. The AC search panel and
post-freeze negative are separately pinned evidence, not additional independent
policy samples. No holdout, learned superiority, model training or effective
sample-size estimate is fabricated. All four halo clients retain their exact
inherited obligation specifications and all fifteen hard obligations remain
open.

## Nonblocking implementation caveats

The publication code installs work evidence before preflighting every later
dependency. Its append-only installer prevents changing existing contents,
but the operation is not atomic: a missing later prerequisite can leave
valid partial work receipts. Current completed publication passes; a future
preflight would improve operational staging.

The generator's own final roundtrip assertion covers only the atlas.
This review additionally reconstructed grammar and coordinates and checked
their new payloads. These checks could usefully become a maintained
publication test.

This review excludes the main agent's separate all-six-command Theory268
live CLI smoke test and final closure gate. It does not replay old proofs or
rerun the frozen native AC experiment. Only this review pair was written;
no atlas, manifest, generator, sibling source, or commit was changed.

