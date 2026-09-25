# Theory272 — independent reading-wrapper and authority-boundary review

Baseline `a436032b688980c514780ae6f0e5e21968ab7c75`.
Reviewed the new 75-card/30-alias reader, new current wrapper, inherited
wrapper/native path, and the main publication script. Exact tested code,
library, supplied native inputs, and inherited data pins are in the JSON.
`automatic_promotions=0`. No frozen ranker or prior evidence was edited.

## Outcome: one wrapper bug reproduced and repaired

The initial T272 wrapper inherited `T271_current.source_proposals`. After
the new reader validated all selected references, the inherited method
replaced `selected_source_pins` with primary/additional card references
only. Thus selected aliases and extra passages disappeared from that
issuance receipt. Known library aliases and status files were still pinned
globally at construction, but **an extra reference on an unknown selected
card was not retained for later live verification**.

A bounded fake-index diagnostic selected an unknown card with an extra
reference to `SETUP.md` and a reviewed work alias. It confirmed both the
receipt omission and successful later verification under a simulated
SETUP hash change. No file was changed during this diagnostic. This was a
real retained-dependency gap, not evidence that a reading card could execute
or promote a theorem.

After notifying main and receiving explicit wrapper ownership, I added an
override only in `apoly/theory272_live_search_current.py`. It validates
request types and scope before source access, uses the unchanged shared
global-pool and frozen portfolio functions, retains every selected primary,
additional, extra-passage, alias and claim-evidence reference, and separately
returns scoped-status pins. All proposed pins are checked before replacing
the live mapping. Rejected selections therefore leave the old pin boundary
unchanged. The inherited native planning/execution methods remain untouched.

Reviewed wrapper SHA-256:
`232ce96491f71a8a81f68f9e990bdad56475edd44a85ccb949b1831841124ec9`.
Unchanged ranker SHA-256:
`27738231f6dc656e1ef7032eef6c5cac4bb42dc363d6ac46d5f0d2a835cd2a06`.
Unchanged library SHA-256:
`bac74f73135bba7c8014d4f80451e46c8eabaae8373a35e08ac24177a91c403e`.

## Alias identity and family-dedup scope

Construction checks each alias's literal source payload and byte digest,
its attached argument reference, and equality with the canonical card's
reviewed evidence. Source addresses supplied by the global pool must match
the fields of that pinned address. Alias IDs never appear in the unknown
audit slot. The three independently tested addresses
`work-38869`, `T271-ROUTE-solid`, and `coord-t271-solid` were retained as
matched provenance on exactly one selected `t271-solid` card. The narrow
coordinate subclaim remains explicitly attached; it is not rewritten into
a proof of the full all-solid theorem. Selected reviewed families were
distinct across the same-scope and cross-receiver slots.

This is **manual result-family curation**, not an automatic same-theorem
decision procedure. Two different claims can share one argument file;
path/hash agreement alone does not establish that an alias was assigned
to the correct claim. The actual finite mapping, claim-subset text, and
source passages require the manual review documented by the author and
main. The implementation detects wrong supplied source addresses and
digest drift; it does not claim to mechanically prove arbitrary semantic
alias correctness. Unmapped duplicate unknown records can still occur,
and the unknown channel says so.

No reading alias is inserted into the native object registry. The test
registry remained byte-for-byte unchanged after reading selection, and
`work-38869` remained an unresolved native input. Every selected card had
`executable=false`, `instance_supplied=false`, and
`automatic_promotions=0`; the result reported `bindings_verified=0` and
`aliases_are_native_bindings=false`.

## Scoped closure and source freshness

The library's current closure is addressed to the fixed
`B=Z[t,(1+t)^-1]`, `E=Rlim iota(B/t^n)` native solid receiver: its all-product
and countable outer-tower exchange is closed, while completion and the
specified perfectoid realization/descent debt remain separate. Historical
alternative proofs and formerly open routes remain readable. This is not
a closure of a different perfectoid site, a building descent problem, or
categorical Kahler response.

These are explicitly the frozen **parent Theory271** status links, not a
retrospective classification of every new Theory272 result. Theory272 now
supplies the universal native `T(LM)` defect criterion, without proving its
vanishing on every supplied input or supplying the perfectoid adapter. New
Theory272 atlas records remain globally readable, but are not silently
inserted into this prospective 75-card comparison. A future status-library
refresh should have its own source review and fresh evidence boundary.

The bounded tests returned that status only for the solid reading scope.
Using the same solid words under the higher-Chow scope returned no solid
status record or status pins. The recognized empty
`native-kahler-response` reading scope correctly had zero same-scope
library cards and no no-path/nonexistence claim. Cross-receiver cards keep
their transfer debt rather than becoming a native adapter.

All library alias and status pins remain included in the live boundary.
For the selected test portfolio, the repaired wrapper reported 16 selected
references and two status-evidence references. Simulated later changes to
an unknown extra passage, an alias's additional work record, and a scoped
status source were each rejected. A stale selected extra reference and a
wrong alias source address were rejected without partially extending pins.
An old native envelope was also rejected after the new reading reference
expanded the pin boundary; reproposal is required, as in the inherited
same-instance contract.

## Bounded tests and unchanged native laziness

One post-repair suite passed these controls:

- Eleven malformed question, limit, scope, or polarity requests rejected
  before any source-index access, including unhashable direct-API values.
- Three aliases deduplicated to one reviewed family with their narrower
  provenance retained; unknown extra and scoped-status references pinned.
- Three simulated late drifts rejected; two rejected selections left live
  pins unchanged.
- Exact display caps 1, 2, 3, 8, and 16 respected; reserved-channel reporting
  matched the cap.
- Scoped closures did not leak into another or an empty reading scope.
- Source aliases remained unavailable as native object bindings.
- The supplied one-dimensional degree-zero rational chain executed against
  the independently read homology goal with one primitive checker call,
  zero source-property accesses, and `source_materialized=false`.

The native envelope reported source retrieval `not-requested`; it was not
described as empty retrieval or a mathematical refusal. The same inherited
engine, input registry, explicit goal, reviewer/evidence requirement, and
checker budget remain in force. Selection never invokes that engine.

The suite used the explicit pinned **Theory271 data configuration**, because
Theory272 publication manifests were still pending, while exercising the
new T272 wrapper and reader. Fake metadata/role indices isolated wrapper
guards; this was not a new full-atlas retrieval or recall experiment. The
actual native computation used the unchanged real engine and supplied
manual example, not a mocked checker. Runtime was approximately 9.8565
seconds on the shared host. The standalone checker source and exact receipt
are retained in the JSON.

Accounting: one pre-repair diagnostic and one post-repair suite; one native
primitive checker call in total; zero actual global text-index builds;
zero source/evidence filesystem mutations in drift tests; no failed or
unrecorded test invocation. The frozen prospective ranker experiment was
not rerun or retuned by this review. Post-publication default-config smoke
tests and main's final live-manifest validation remain separate receipts.

## Publication-script advisory

I statically inspected the evolving main publication script without running
or pinning it. Its parent/delta digests, semantic target digests, ID
uniqueness and edge-target checks, explicit non-executable grammar schemas,
and identical-existing-output guard are consistent with append-only
publication. Reading/status schemas retain `semantic_executable=false`,
`executor=None`, and no constructed native binding. This is an advisory
code reading, not validation of not-yet-produced manifests; main owns the
post-build reconstruction and ID/pin checks.

No unresolved blocker remains in the exact tested wrapper boundary. The
remaining limits are the finite manually reviewed library, possible
unmapped source duplicates, and the difference between reading proposals
and supplied receiver instances. None authorizes automatic promotion.
