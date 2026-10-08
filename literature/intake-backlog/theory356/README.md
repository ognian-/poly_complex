# Theory356 original-slot backlog

This records-based completion preserves every recorded statement and proof move
from the 1,298 September canonical receipts first published after phase IK and
all 1,833 October receipts. It includes both assistant waves and the 722 OpenAI
manuscripts, with October's 279 adopted receipts retained explicitly.

The frozen view has **3,131 library-keyed receipts, 2,861 distinct exact IDs,
9,995 main-result slots and 12,140 proof-map slots**. Of these, 2,852 exact IDs
are new after IK. Adopted receipts, companions and shared source families are
not independent mathematical witnesses.

`manifest.json` pins `receipts.jsonl`, `slots.jsonl`, `source-pins.jsonl`, the
original canonical-library manifests, the phase-IK boundary, and the exporter.
Every slot has a stable library/reading-hash/kind/index identity, the original
payload and its hash, and a reference to the original reading limits, unread
parts, disposition, source anchors and reopening condition. Every receipt also
retains its assignment/source-file pins and source-level mechanism references.
Those references are **not** semantic slot-to-card mappings.

Only `original_slot_accounting_complete` is true. Manual semantic mapping,
required proof reading, receiver-local adjudication and source-theorem
verification remain separate and incomplete. Every exported slot is an advisory
source question with `automatic_promotions=0` and `composable=false`.
Root-reviewed receiver outcomes belong to separate campaign deltas; closing a
receiver question does not delete the original-slot inventory.

Run these recipes from the repository root:

```sh
python apoly/theory356_intake_backlog.py coverage
python apoly/theory356_intake_backlog.py validate
python apoly/theory356_intake_backlog.py validate --source-bytes
python apoly/theory356_intake_backlog.py query 'filtration' --paper-id 2609.38002 --kind proof_map --limit 1
python apoly/theory356_intake_backlog.py query 'Ricci flow' --limit 5
```

`resolve SLOT_ID` checks the physical shard, row digest and original slot before
returning it. `query` uses deterministic case-folded literal substring matching:
all whitespace-separated terms must occur, quoted phrases stay together, and
results are ordered by occurrence count then stable library/paper/kind/index.
It searches original slot payloads and titles. It returns the full original
reading context and source/card references; it executes no native constructor.
An empty result is a lexical retrieval outcome, with no mathematical no-path
claim. Queries support `--kind`, `--paper-id`, `--library` and `--limit` (1–100).

`validate` independently resolves the frozen manifest chronology, canonical
heads and physical shard rows; checks assignments and mechanism references; and
checks the exact original-slot union, adoption labels and authority boundaries.
`--source-bytes` additionally hashes the selected source files. Hashing files
does not add source-reading or proof-verification credit. The source mirrors
remain read-only. Later canonical publications do not invalidate this frozen
manifest prefix; changed pinned bytes do.

Archive-member addresses retain their member hash, containing archive's
`raw_sha256`, encoding and decoded-text pins. The initial draft verifier's
comparison of member hashes against whole tar files was a verifier error; its
failed attempt and correction are retained separately. Original source pins and
mirror bytes were preserved. Query responses explicitly state that they return
frozen original assignment pins and do not rehash source bytes themselves.
The final all-source validation passes for all 10,996 selected source addresses,
including the five member addresses. This attests byte identity at the recorded
check, with zero new source-proof reading credit.

`source-reader/` preserves the original 2,852-new-target audit and its staged
questions, the four actual bounded source-reader packets, and the independent
skeptical review as exact bytes. The original packets retain their original
wording; root corrections are separate adjudications. Its manifest maps the
durable paths. Original `/tmp` paths inside copied historical receipts remain
historical references. The redundant 22 MB coverage-row JSON was omitted; its
metadata is retained by the full canonical join.

The two original zero-card September abstentions retain their actual reading
contexts: `2609.21524v1` has the stationary printed update and related failures;
`2609.24779v1` has essential unread EPS diagrams. Neither receives a blanket
source-level positive or negative verdict from this export.
