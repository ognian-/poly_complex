# Theory 305 — bounded independent publication/protocol review

Status: pre-publication design and read-only execution review. The publisher,
campaign builder, contact builder and auxiliary builder were **not** run by
this reviewer. Main-agent publication and final validation remain separate.
Repository HEAD during review: `d06dbed85fcc9667b8f393b184ca024e501006c0`;
the campaign baseline remains `8feaa4480de8d777be641dea8927a838a231c082`.
The already-frozen blind/corpus packets were left unchanged.

## Findings

No blocker was found in the planned ID ranges, inherited node addresses,
append-only collection arithmetic, actual interface census, or resolved source
contact dispositions. One small coefficient-tag ambiguity should be corrected
before publication:

**PR-1 — integer invariant profiles tagged F2.** In the inspected campaign
specification, `two-torsion=[123,12,111]` and
`Arf=[0,2080,2016,4096]` carry `coefficient: F2`. The quadratic form is over F2,
but ranks and cardinalities are integer-valued invariants, not F2 coordinates.
There is no incorrect numerical value and no reduction modulo two occurs in
the inspected publisher; nevertheless the tag is unsafe for later typed
coordinate consumers. Use integer coefficients for the displayed profile and
retain the underlying F2 form/Arf convention in its scope, or distinguish those
two fields explicitly. This was sent to the main agent before publication.
This review records the inspected version, not an unobserved future fix.

**PR-2 — future holdout grouping, no current training violation.** The eight
curated policy groups are not eight independent samples. In particular the
integral-form and quadratic-quotient groups share the same input lattice and
proof ancestry and must not be separated by a future whole-lineage holdout.
The current policy correctly leaves effective independent sample size unknown,
disables training and learned gains, and marks its paths post-outcome authored.
Thus this is a retained future leakage guard, not a claim that training has
already leaked.

**PR-3 — staged publication is not final verification.** The main agent was
creating the integration/specification/configuration during review. This packet
does not certify the subsequently emitted Theory 305 atlas, grammar, coordinates,
formal receipt or final validation. The main agent must inspect actual emitted
counts/prefixes and run the final configured CLI before declaring closure.

## Executed read-only checks

The audited Python interpreter and `glibc-local-run` wrapper were used with
absolute paths and bytecode writes disabled. Imports and query-free checks
were allowed; no `build()` or `install()` was called.

| Item | Verified result |
| --- | --- |
| Components / schemas / coordinates | 12 / 17 / 10 |
| Work addresses | 35, numbered 40019 through 40053 |
| Parent work endpoint | 40018; no overlap or gap |
| Coordinate arithmetic | 882 inherited + 10 new = 892 |
| Grammar arithmetic | 44934 inherited + 17 new = 44951 |
| New grammar IDs | P44935 through P44951 |
| Actual registered native engine | 151 rules, 157 interfaces |
| Actual literal catalogue | 54 objects |
| New literal implementations | Four rules and four matching interfaces |
| Source-contact resolution | Six questions, 36 occurrences, 35 distinct record IDs |
| Post-proof sketch execution | Twelve cases; six complete conditional supplied-premise plans |

All component, schema and coordinate slugs are distinct. All 11 planned
inherited-edge source IDs occur literally in the pinned Theory 304 nodes
delta, and every new endpoint is a declared component:

    lattice->lattice, geometry->family, metric->metric, native->native,
    quotient->refinement, massey->massey, Fujita->discrepancy,
    Fourier->Prym, search->search, halo->halo, AC->AC.

Here the left side denotes the suffix of an actual `t304-` node; it is not
being inferred from a file name or campaign prose. In particular both
`t304-Fujita` and `t304-Fourier` exist with the exact capitalization used.

The publisher's structural plan gives the following counts; final emitted
counts still require the main validation:

| Collection | Parent | Planned delta | Planned target |
| --- | ---: | ---: | ---: |
| nodes | 28091 | 23 | 28114 |
| edges | 30324 | 40 | 30364 |
| higher_cells | 5859 | 3 | 5862 |
| proof_routes | 169689 | 12 | 169701 |
| residual_signatures | 5632 | 12 | 5644 |

The 23 nodes consist of the campaign center, 12 components and 10 coordinate
addresses. Coordinate addresses and work records are recovery/observer records,
not extra mathematical theorems. The 40 edges consist of 12 component edges,
11 inherited edges, seven guarded relationships and 10 coordinate edges.
Higher-cell incidence references the actual component-edge IDs. The publisher
also checks endpoint membership and collection ID uniqueness before writing.

For every one of the 36 retrieved occurrences, the check reran only source
address resolution: the source file hash, line/JSON-pointer handling and literal
record were checked. Its status/reason and complete row were equal to the
saved `theory305-search-reviewed.json` row. The set of observed IDs equals the
35-entry manual judgment dictionary. Repeated IDs and several same-origin
different IDs retain duplicate/wrong-receiver wording; they are not counted
as independent discoveries. `record_to_port_binding` and automatic promotion
remain false/zero. The 279845 historical registry count is not a count of
new Theory 305 constructions.

## Authority and operational boundaries

The 17 new mathematical schemas are not 17 executable services. Exactly four
carry executable names, matching the four actual supplied implementations:
noisy enclosure, Laurent-C words, K7 metric refinement and ordered Heisenberg
evaluation. The remaining 13 require explicit premises and have no native
record binding. The current manual's 151/157/54 census agrees with an actual
initialized engine/catalogue, not just the declaration.

The sketch constructor uses authored sort tokens and a common conditional
receiver placeholder. Its six complete cases mean that supplied premise sorts
connect under these declared rules at depth five; they do not establish a
native mathematical instance, literal guard checks, discovery provenance or
cross-receiver object identification. The saved origin/no-path scope and main
prose correctly preserve that boundary. Missing-eliminated-pencil,
missing-cup-square-primitive, missing-radical-value and Prym-to-octic controls
stay incomplete.

The main adjudication separates source premises, written mathematics, exact
computations and four selective Lean kernels. Those kernels concern inverse
commutator, finite first/second moment inequality, ordered cocycle and scaling
correction. Neither the inspected Lean file nor the auxiliary formal-receipt
design claims that geometric integrality, Prym source theorems, localization
faithfulness, noisy enclosure theory or benchmark conjectures have thereby
been formalized. This reviewer did not run Lean or validate a later build
receipt; those are final validation duties.

The auxiliary halo code preserves all 15 standing obligation cards and copies
the original residual ASTs. The source-scoped solid exchange discharge is not
silently erased by the broad open status. The AC lane records a no-op without
a legal-move trigger. No new benchmark discharge is inferred from a source
contact, a profile coordinate, or a completed sketch.

The append-only publisher checks pre-existing output bytes before installation
and derives parent lengths/digests from the actual parent manifests. The final
validation pin is explicitly deferred to closure, avoiding a self-hash claim.
Final validation should still confirm actual reconstructed prefixes and
digests, the now-selected live configuration, immutable manual/configuration
snapshots, and the four CLI services under their independent goals.

## Inspected file pins

These are the versions reviewed; later edits require a narrow follow-up rather
than retrospective replacement of these observations.

| File | SHA-256 |
| --- | --- |
| apoly/theory305_campaign.py | 30b16cc47e558982169b4ae48a920250347f37096098dcc718ca90e839d5ec47 |
| apoly/theory305_publish.py | 7943e154e4d9939cb82cf386c4721b01f866c85d3e97ea0fe4f9eaaa56c39cee |
| apoly/theory305_contact_review.py | e14693af0ec38c49f1a40385afa92b274984c5e374499b51e48ba97d7b2eceaf |
| apoly/theory305_sketch.py | 81c9605d3ffb61c9f4931faf32f5eade8369d449ed857a895f644fa0fa287ecf |
| search-manual.md | 55bc0fff75071f040b0b9de7bdb76d4b40d7a92e3d2e82110b9016d9f08d0891 |
| apoly/theory305_interfaces.py | 4b52b07f1a5473b93de8ce3c50c8f2e1d13b9ae407b117d898788974b7b84a05 |
| apoly/theory305_live_search_current.py | 16e4a6ae8c07500886529749369972d2f3991e96ed2a0b5d15c238910c315a82 |
| apoly/theory305_auxiliary.py | d051d674eb7df293d530fe3d3b5e555948fb6557db0f226486b9925cee7d7c40 |
| theory305-source-probes.json | 905d66711f566b87519d0bcb335da5ae8a4f6a914f91f2a385dc8b0e585d050a |
| theory305-search-reviewed.json | 2f93ea9a7e8f7b7692bf9a79d823eccaf12ae884dc437269e48510a9b498474f |
| theory305-sketch.json | 012530fa05118d4ddaeefc5354571d22404e448241ee79221b9395abc5a5f6a3 |
| theory305-search.md | 2bf3d98ec9cdc8e8478d285b6373ef3df52cd720890697995ba75d3448c39da8 |
| theory305-policy.md | 3f63cf48950356e16197382b24f63f96b2e0c502e0a256c66f0f8cdc915bcd30 |
| env-lean/EnvLean/Theory305Core.lean | b83a8710bb906a0c0e6c310af5493ff4bd4a98711c25db219a7298a5725642a0 |
| theory305-main-integration.md | f5161835438e24500d24ce59b9ecef8bc0d1906df936c882567e1705f27911af |
| theory305-publication-spec.json | 4ce64572670cb9fe6033a7c5e35c766e876e89f00bfe2a7767df8ec396a8a689 |
| search-current.json | 3c09f2b84674bb244647d5af02dcc375171947fedb2b63098ae8350b37427a1f |
| atlas-deltas/theory304/atlas/manifest.json | 497502ae7d9f8ad69e31674072e1c04c54cab83935d0de51fa5c81d211d1df39 |
| atlas-deltas/theory304/atlas/nodes.jsonl | 682a967b73d056c35c964166df1077a036278ed3539e1d8da2403f980f753bf1 |
| atlas-deltas/theory304/grammar-manifest.json | 82e5006fcb237c28a2f0203cc00b1f4e800fcbba1567d82d43f4fbaafcba0af3 |
| theory304-coordinate-delta.json | c76afe55e573750d698c1b5ddf31d174838faf21b782168422b85f3324758670 |

Automatic promotions remain zero. This review has no authority to mutate or
promote the atlas and made no such changes.

## Follow-up: v2 profile correction and precise inherited native receiver

PR-1 is resolved in `theory305-publication-spec-v2.json`: both profiles now
have coefficient Z, and their scopes explicitly retain the underlying F2
quadratic form and the Arf value convention. An exact JSON comparison verified
that these two coefficient/scope records are the only changes from the retained
v1 specification. Every component, schema, work address, numerical value and
count is unchanged. The publisher and validator both select the v2 path.
The auxiliary trajectory export still reads v1 only for work titles; that list
was checked identical, so this does not reintroduce the coordinate ambiguity.

The inherited native edge now reads `t304-solid -> t305-native`, correctly
selecting the actual polynomial coefficient receiver rather than the generic
native-services record. `t304-solid` was independently checked to exist in
the pinned parent delta. This change does not alter any count.

The main integration now records the resolved coefficient issue and a failed
nested-Sage launch as an environment-only event before mathematical tests.
This reviewer has not independently certified the later test receipt.

Follow-up inspected pins:

| File | SHA-256 |
| --- | --- |
| apoly/theory305_campaign.py | a32a7b9f1c8bd29dcd9a8b70a206b3cf09255be243ba08ecb903a7a85b27a3b3 |
| apoly/theory305_publish.py | 150d5f986d9d6bff20c79f9595e621b82de753f29792873255ae9d08f1916439 |
| apoly/theory305_validate.py | 5821f7981c36f97671fb617227db1ff6975819c437d96cfbe82c508b5ca9063c |
| theory305-publication-spec-v2.json | 1ab1d0f708b45f84589c66e9a277424d2461e02f38d6e29ad3aadf0dc24896da |
| theory305-main-integration.md | 24846be2c2beb5ad604c4dde9f0cef8bd439247318778a3a2adf200fc6b1753b |

## PR-4 — baseline-scoped input hashes need baseline resolution

The newly inspected validator recursively checks every `path`/`sha256` pair
against the live working tree. Applied to the frozen blind packet's `inputs`,
this is wrong for `search-manual.md` and `search-current.json`: those two input
pins intentionally describe the pre-frontier baseline and the live paths have
since advanced. The blind packet must not be rewritten to follow the current
configuration. Resolve its `inputs` against
`git show <blind.baseline_commit>:<path>` and retain ordinary live checking for
current receipts and corpus/source pins.

A fresh read-only check verified all 13 blind-input hashes against exactly
`8feaa4480de8d777be641dea8927a838a231c082`. Thus this is a validator provenance
resolution defect, not missing evidence or a failed mathematical result. It
was sent to the main agent for correction before final validation. The main
publisher was not run by this reviewer; the initial pre-publication verdict
is subject to this required final-validator repair.

## Final pre-publication follow-up: PR-4 resolved

At math-phase commit `739840964ce119bb3fec34d596ec7bd7d65d73a5`, the
validator now checks the blind packet's 13 input hashes against its explicit
baseline commit and records that count separately. It continues live pin
checking for current corpus, probe, contact, quadratic and policy receipts.
The previously independently executed baseline-hash check establishes the
correct resolver inputs; the revised code implements precisely that distinction.
PR-4 is resolved.

The pre-fix validator is preserved byte-for-byte under
`development-evidence/theory305-pre-baseline-pin-check/theory305_validate.py`.
The successful mathematical receipt reports 63 tests and exit code zero.
A read-only check of its 27 file pins found exactly one changed path, the
validator itself; the other 26 mathematical, interface, publication and test
module pins are unchanged, and the archived validator matches the receipt's
old validator hash. The inspected diff changes only baseline/live evidence
resolution and recording of this post-test harness update. It does not alter
a mathematical implementation or test. No mathematical suite was replayed by
this reviewer.

Final additional pins:

| File | SHA-256 |
| --- | --- |
| apoly/theory305_validate.py | e395b8c518fe6306dd0a049f160c135b28d249dd3212df91e52864dfb1774cf7 |
| development-evidence/theory305-pre-baseline-pin-check/theory305_validate.py | 5821f7981c36f97671fb617227db1ff6975819c437d96cfbe82c508b5ca9063c |
| theory305-current-tests.json | 74ff61a53dac64bbd10d7209cfe818ee430064c05b919a71bce7f3ae9c8e17dc |

Final pre-publication verdict: the two concrete review issues, PR-1 and PR-4,
are resolved. No remaining blocker was found in the reviewed publication
design. PR-2 remains a future whole-lineage-training guard; PR-3 still requires
the main agent's actual append-only publication, configured CLI runs and final
validation. This verdict is not a substitute for those not-yet-observed runs.
