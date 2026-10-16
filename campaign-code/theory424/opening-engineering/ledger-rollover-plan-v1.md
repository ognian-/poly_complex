# Append-only commitment ledger rollover proposal

This is an administrative proposal, not a migration or research result. No ledger,
checker, historical evidence, or global pointer has been modified.

The actual clean Theory423 ledger is 99,763,283 bytes and 4,510 newline-terminated
events, SHA256 cf3cb18deeb52b2eed6bfb33b48af1c6a56202c9cc0df0b1fa7eb3ae2f8f3a49.
The strict decimal 100MB budget leaves 236,717 bytes (the final file must be smaller
than the limit). Theory423 added 171,837 bytes including its opening. A comparable
Theory424 may fit; a second comparable campaign cannot. This is a planning bound,
not permission to append a forecast. Inspect the actual staged suffix before every
write. Implement and independently review the rollover during424, before the next
physical write would cross the strict cap; preferably seal after424 closure.

The safe layout is an immutable legacy first segment at its **existing path**
`discovery-frontier/commitments-v1.jsonl`, then new files under
`discovery-frontier/commitment-segments/`. Do not move, truncate, recompress,
renumber, or replace the legacy file, including with a symlink or manifest.
Every historical path + byte-prefix + SHA256 address therefore still resolves
literally. Historical prefix byte offsets retain their original meaning.

Introduce an explicit versioned segment manifest with ordered exact segment pins,
first/last global sequence, event count, byte count, global byte start, and logical
concatenation SHA256. New writes create a new immutable segment and then atomically
install the manifest alias under a root-held lock. Preserve each versioned manifest.
Sequences remain global; canonical event bytes are unchanged, including the existing
lossless compact encoding. Define the logical stream as the exact concatenation,
with no separators added. New scopes pin that manifest and the logical opening
prefix (event count, global bytes, SHA256); address type must distinguish a logical
stream prefix from a physical file pin. Do not emit a >100MB physical combined file.

The current canonical checker `apoly/research_commitments.py` is pinned by the397v2
cache wrapper to SHA256 fe05137e6f61d31505265acea0aba96967fb264745ff674d6bf63a1a6cb41fbb.
**Do not edit either historical implementation.** Add a new versioned operational
entry point that imports the preserved canonical mathematical functions and adds
only explicit segment loading/logical-prefix validation, together with a separately
reviewed invocation-local cache wrapper if needed. Unmodified old entry points
remain capable of checking frozen legacy scopes. The default/current manual must
then route current scopes to the reviewed segment-aware entry point. A successful
old-ledger check does not validate post-rollover events.

Required current writer/read adapters are: opening capture/verification/apply;
publication `publication_io_v1.py` (raw/read/pin/stage/install); campaign context
prefix checks; `finalize_continuity_v3.py`; `run_publication_v8.py`; compact suffix
validation (cap each physical segment, not the logical stream); closure/readiness
and public current manual. Their current copies hardcode the legacy physical path.
Adapt only new campaign implementations, preserving historical ones and their pins.
The new loader should stream prefixes and event records, avoid copying the whole
repository, reject aliases escaping the repository, and explicitly pin the selected
manifest throughout one checker invocation.

The independent migration review must compare exact logical bytes/events and every
projected commitment before/after; verify all existing prefix refs, sequence order,
new-scope opening prefixes, pending/completed partition and closure results; prove
that old scope checks retain the old behavior and new checks include the suffix.
Required hostile tests: missing/reordered/duplicated segment, wrong length/digest,
sequence gap or duplicate, truncated final newline, changed legacy prefix, ambiguous
physical/logical address, symlink escape, >cap segment, manifest change during a
run, interrupted append/install, and repeat install. Test both a prefix ending inside
the legacy segment and one crossing a segment boundary. Do not count this work toward
paper-to-execution or mathematical novelty. Root must admit the exact implementation
and switch current operational routes only after independent review passes.
