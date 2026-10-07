# September source readers: operational instructions

The current intake target is searchable, source-scoped mathematical records.
Read enough pinned source to identify its principal objects, claims,
hypotheses and one or a few useful proof moves. Deep proof review, error
correction and receiver integration belong to ordinary work campaigns and
do not gate intake. Reuse existing records; do not repeat source review or
build separate benchmark, audit or capture machinery for indexing.

Treat the `../poly-assist` mirror as read-only: no downloads, rewrites,
extraction into the mirror, TeX execution or corpus management. Research
campaigns that later promote a source claim follow the repository campaign
protocol; these searchable intake records confer no such authority.

Read only your frozen `assignments/batch-####.json` sources. Each assignment
pins inventory bytes, paper/version IDs and source file hashes. Write one
reading row per assigned source to `readings/batch-####.jsonl`, and zero or
more independently anchored mechanism rows to `mechanisms/batch-####.jsonl`.
The mechanisms file exists even when empty. Never overwrite a validated shard;
corrections use new files and explicitly reference the earlier canonical row
SHA-256 with `supersedes_sha256` and a `correction_reason`.

Pilot assignments use `pilot-39991` or `pilot-00258` (and matching shard names)
instead of `batch-####`. The assignment builder's repeated `--pilot-paper`
options reserve exact frozen source IDs before disjoint batch allocation.
Assignments pin both the original inventory and any append-only corrections;
`tex_readable` describes decoding, not source completeness. A truncated archive
with visible early TeX still requires `incomplete` depth. An embedded NUL stays
in exact source bytes and must be disclosed, not stripped or silently repaired.

For bounded extraction, use `incomplete` depth, actual selected source spans,
specific section and result/hypothesis summaries, and an explicit description
of material not read. Summarize selected proof moves as source claims; do not
reconstruct or verify the proof. A `cheap_test` is a future check, not an
intake execution requirement. A paper may have zero mechanism cards; its
reading and catalogue metadata still provide a search lead.

Only readers claiming complete structural depth must read all substantive
source members, includes and appendices and provide full source-line coverage
with `structural-traversal` anchors. A declared full span is an attestation,
not mathematical proof that reading occurred. The validator checks pins,
ranges and completeness fields; it does not certify comprehension or the
paper's theorem. Preserve historical depth declarations. Unread/truncated
sources remain `incomplete`; unavailable sources remain `unavailable`.

For every anchor use the inventory's exact `path`, `sha256`, and, when present,
`archive_member`; one-based inclusive `start_line`/`end_line`; and an honest
`purpose`. Line numbering is from `read_source_text(ref).splitlines()` in
`apoly/september_inventory.py`, not a PDF viewer's visual line wrapping.
Use `statement`, `hypotheses`, `proof`, `definition` or `counterexample` for
local mathematical anchors. Abstract/title/metadata anchors are not proof
anchors. Keep literal source labels in your summaries where possible.

## Reading row

Required keys (strings are nonempty unless expressly allowed):

```json
{
  "schema": "SeptemberSourceRead-v1",
  "paper_id": "2609.EXAMPLEv1",
  "reader_id": "reader-role-and-run",
  "assignment_id": "batch-0001",
  "reading_depth": "structural-read",
  "source_anchors": [],
  "section_map": [{"section": "Section label", "summary": "Specific content and dependencies"}],
  "main_results": [{"statement": "Source-scoped statement", "hypotheses": ["Exact premise"], "anchor": {}}],
  "proof_map": [{"mechanism": "Specific proof transition", "steps": ["Actual step"], "anchor": {}}],
  "unread_parts": [],
  "limitations": ["Structural read is not full proof verification"],
  "mechanism_ids": [],
  "disposition": "source-structurally-read; selected mechanisms are advisory",
  "reopening_condition": "New target obligation or source version warrants deeper proof reconstruction"
}
```

An anchor has this shape:

```json
{"path":"EXACT_INVENTORY_PATH","sha256":"FULL_INVENTORY_HASH","start_line":1,"end_line":20,"purpose":"proof"}
```

Include `archive_member` only for the exact inventory member. Allowed depths
are `structural-read`, `selected-deep-read`, `incomplete`, `unavailable`.
The first two require substantive source coverage, nonempty section/result/
proof maps and no unread parts. `selected-deep-read` means selected proof
steps were reconstructed, not that the paper was verified in full. A paper
with no theorem/proof structure should use explicit source-specific notes;
do not fabricate results or proof maps to satisfy validation. Ask the main
integrator to review that exceptional receipt. Incomplete/unavailable rows
must name unread parts or limitations, plus a reopening condition.

## Mechanism row

```json
{
  "schema": "SeptemberMechanismCandidate-v1",
  "mechanism_id": "sep26:2609.EXAMPLE:v1:m1",
  "paper_id": "2609.EXAMPLEv1",
  "reader_id": "reader-role-and-run",
  "authority": "advisory-source-scoped",
  "automatic_promotions": 0,
  "composable": false,
  "source_claim": "What the source claims, with local theorem/lemma label",
  "anchors": [],
  "inputs": ["Named object carrying premise, not only a keyword"],
  "operation": "Ordered proof move and the identity/estimate making it work",
  "outputs": ["Actual source-native intermediate object or result"],
  "guards": ["Coefficient/domain/branch/degree/variance/effectivity hypotheses"],
  "preserved": ["Data retained by the move"],
  "forgotten": [],
  "residual": "Target transfer or native realization remains unproved",
  "positive_instance": "Actual source instance, not an invented application",
  "cheap_test": "Smallest decisive source/target check; outcome meanings",
  "atlas_hypotheses": [],
  "reading_limitations": ["Source-asserted proof mechanism; not independently verified"],
  "reopening_condition": "Exact missing input or deeper source check"
}
```

Optional `proof_status` may only be `source-asserted` in raw intake. A card
must have at least one local `proof` anchor; an abstract/topic match is not a
mechanism. Every card ID appears in its source reading's `mechanism_ids`, and
every listed ID has a card. Do not force a nonzero count. Preserve alternative
proof paths, negative results and their exact bounds. A proposed hostile case
is labelled proposed, never falsely attributed to the paper.

Atlas hypotheses have exactly `lineage`, `possible_use`, `missing_input`,
`test`, and `status: "proposal"`. Empty atlas hypotheses are welcome for
orthogonal sources. An atlas hypothesis is not a binding, adapter, constructor
or theorem. Do not supply executor IDs, native payloads, source-to-port
bindings, theorem/proved flags, asserted equivalences or authoritative atlas
records. `automatic_promotions = 0`; `composable = false` always.

## Handoff and validation

Readers use the nonpublishing `validate_batch` function in
`apoly/september_intake.py` for their dry run, passing decoded assignment,
reading and mechanism rows and `partial=True` when the main agent owns part of
the assignment. Do not invoke the publishing CLI or write a validated manifest
from a reader role. Hand off row counts, incomplete sources, exact output
paths, byte hashes and limitations. Never claim campaign coverage from your
batch alone.

The main integrator serializes publication with
`python apoly/september_intake.py --root literature/september-2026 validate
--assignment literature/september-2026/assignments/batch-####.json` (one shell
command). The default paths are the matching reading and mechanism shards;
explicit `--readings` and `--mechanisms` support correction shards. Successful
validation records a byte-pinned manifest, not proof verification.

The main integrator may use `--partial` with separately named immutable shards
to publish already-read papers while a long source remains pending. This does
not generate placeholders: absent papers remain in the coverage ledger's
missing list. A later shard contains only newly read sources or explicit
hash-linked corrections. Default validation still requires all assignment
papers (including previously published receipts). Publication completeness
and structural reading depth are reported separately.

Operational commands, with global `--root` before the command:

```text
python apoly/september_intake.py --root literature/september-2026 assignments --size 10 --pilot-paper EXACT_PILOT_SOURCE_ID
python apoly/september_intake.py --root literature/september-2026 coverage
python apoly/september_intake.py --root literature/september-2026 index rebuild
python apoly/september_intake.py --root literature/september-2026 query "integral transfer kernel" --limit 8
```

The default index is disposable `search.sqlite` inside the literature folder,
not an authoritative atlas. Rebuilding reads only byte-pinned validated shards;
unvalidated files are invisible. Queries rehash issued source files/archives
and frozen inventory/correction bytes, but do not replay unchanged mathematics.
Results are source-asserted, advisory, noncomposable, and paper-diversity capped.

No training, RL, learned gains, benchmark discharge or automatic atlas/grammar
promotion follows from a reader packet or index result. Main-agent
receiver-local adjudication remains the mathematical authority boundary.
