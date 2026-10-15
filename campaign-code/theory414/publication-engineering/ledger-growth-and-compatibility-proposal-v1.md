# Ledger growth and compatibility proposal for Theory414–417

Advisory only. No ledger, official checker, configuration, protocol or historical
artifact was changed by this investigation. Engineering effort earns no paper
or mathematical execution credit.

The exact clean baseline ledger at commit
`9056be6c15796728de44d4b54763416ec1ea1f48` contains 3,859 events and
98,052,278 bytes. Its SHA256 is
`0c2e2809a0688ab2f6a8441d5769819054087459306a8a83f26e970ea3a44ebf`.
The strict decimal 100MB headroom is 1,947,722 bytes. Campaigns410–413 added
1,329,882; 1,329,936; 1,329,848; and 1,329,486 bytes respectively. Repeating
that layout crosses the cap during415 and reaches about103.37MB at417.

## Recommended bounded change: compact only new events

The existing publication pipeline already freezes the complete, fully expanded
per-parent events in `root/ledger-append-proposal-v1.json` immediately before
serializing the suffix. Keep that file exactly as today, retaining every original
question, completion test, evidence reference, row occurrence, next action,
watch list and current producer. Do not copy historical evidence.

For each new attempt event only:

1. Keep its schema, sequence, exact question, completion predicate, outcome,
   result, atlas disposition, changes and authority fields directly in the ledger.
2. Keep every distinct original ordinary evidence predicate directly in its
   `evidence` list. Only repeated identical `{path,bytes,sha256}` references
   distinguished by documentary row pointers are deduplicated. Add the exact
   full-proposal pin as another ordinary evidence reference.
3. Represent `next_action` and `revisit_triggers` by exact semantic references
   into that pinned full proposal. Retain the original full event reference and
   its canonical expanded digest. These are references to actual complete text,
   not summaries or postponed obligations.
4. Before append, a strict expansion checker must reconstruct each full event
   and compare every field with the root-reviewed full proposal. It must verify
   the proposal bytes/hash, exact occurrence index, parent/sequence identity,
   coverage row references, and original evidence-predicate conservation. The
   existing receiver-local commitment and facet checks remain mandatory.
5. Preserve the entire old ledger byte prefix. Keep original event numbering,
   original JSONL path, existing official checker/cache/sealed-wrapper code,
   and all historical prefix pins unchanged. Check the actual resulting file is
   strictly below100,000,000 bytes; forecasts never authorize an oversize append.

The original ordinary `check_ref` checks contained path and SHA256; it does not
validate ordinary `bytes`, `json_pointer` or other documentary metadata. The
reviewed cache explicitly records this limitation. The compact layout preserves
all original predicates and adds the proposal-pin predicate; the extra expansion
checker preserves the full metadata and receiver rows. It must not claim the
old checker itself began checking row pointers.

The v2 experiment used actual frozen413 events only. Its 64-event closure suffix
fell from1,325,901 to167,847 bytes. Every event reconstructed exactly, the original
projection's status/scheduling fields agreed, the original coverage-only closure
predicate agreed with `root=None`, and all3 unique resulting ordinary evidence
predicates were actually checked against current files. Ten hostile alterations
were rejected. This is a serialization experiment, not a new official campaign
closure. Four equally sized future suffixes plus opening events project to
98,738,006 bytes, leaving1,261,994 bytes. The prior row-list-only experiment still
exceeded the cap by417, so its narrower compression is insufficient.

Operational impact: the existing `list` command returns the exact semantic
`next_action` reference instead of expanding the large body. This is compatible
with its existing JSON value contract but should be documented. A separate
read-only resolver may expand that one field for human inspection; it must not
change scope, scheduling or authority. Existing authoritative work/coverage/
proposal artifacts remain the full recovery layer.

Required independent review before activation: reproduce exact expansion,
compare original predicate sets, exercise real new campaign append preview,
inspect every publication helper that asserts proposal events equal literal
ledger events, and run the existing sealed official opening/closure/successor
checks on actual outputs. Merely storing these proposed tests is not validation.

## Segmented stream fallback, if actual future growth requires it

Freeze the existing JSONL at an exact newline boundary, retaining its original
path and bytes. New suffix files would be immutable segments with consecutive
sequence ranges; a versioned manifest would pin the ordered segment list,
individual byte/hash/event bounds and complete logical concatenation digest.
A current manifest alias may advance atomically only after all immutable suffix
and manifest files have been installed and independently checked. Every segment
must remain below100MB. The logical byte stream is exact concatenation, so every
old opening prefix remains an identical prefix and every old physical address
still resolves.

This fallback is a larger change: `apoly/research_commitments.py` currently reads
the physical JSONL in `main`, `read_events`, and the successor branch of
`closure_check`; its immutable cache/wrapper pin the implementation bytes.
Publication opening, context, IO, continuity, activation and closure helpers
also read/hash the physical ledger. Do not silently swap a shortened ledger
or make a historical address point to a manifest. Do not monkeypatch global
`Path.read_bytes` or pretend a virtual concatenation is the original file.

An explicit new checker/adapter version would need to change only ledger input
selection while retaining and testing the original mathematical/scheduling
predicates; historical versions remain immutable. The current operational
command must then select the new adapter, with new documented pins and fresh
sealed control inputs for every segment and manifest. Old published receipts
keep their original checker and ledger prefix. The current campaign helpers
need an explicit logical-stream reference separate from historical physical
file references. This is why future-event compaction is preferable while it
suffices: it changes neither ledger addressing nor official checker code.

Segment hostile controls must include missing/reordered/duplicated/truncated
segments; sequence gap/overlap; wrong segment hash/count/size; bad final newline;
absolute, escaping, symlink or duplicate paths; stale manifest alias; changed
historical prefix; interrupted exact suffix installation; concurrent append;
mutation during sealed verification; and positive historical/current scope
checks with exactly the same concatenated bytes. The logical stream must never
be materialized as an oversize committed file. Comparison with the original
checker must include valid, unattempted, reopened, dropped-parent and false-
closure examples and every original evidence-address qualification path.

Root chooses the implementation and timing. No migration was activated here.
