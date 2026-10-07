# September source-reading ledger and mechanism backlog

Theory346 indexes the 3,140 canonical September-ID papers already present in
the assistant mirror as searchable, source-scoped mathematical records. It
does not claim that all September submissions were acquired or that every
paper has been reviewed in full. The mirror is read-only.

Intake coverage is complete as of 2026-10-07: **3,140 published paper records**,
**16,639 source-scoped mechanism cards**, and zero pending papers. There are
3,121 papers with cards; the other 19 remain discoverable through paper
lookup and catalogue/summary search. Recorded depths are 2,539 structural,
155 selected-deep and 446 incomplete. The final 78 bounded extractions retain
`incomplete` depth and explicit unread material.

- [Inventory review](inventory-review.md) explains exact paths, versions,
  aliases and source exceptions. The original inventory and corrections are
  distinct, immutable evidence.
- [Reader instructions](reader-instructions.md) define bounded source
  extraction, hypotheses, local mechanisms and separate atlas proposals.
  Proof review and error correction are deferred to ordinary work campaigns.
- `assignments/` contains disjoint pinned reading targets. `readings/` and
  `mechanisms/` are reader shards; only byte-pinned `validated/` shards count
  in published coverage or search.
- `snapshots/` contains immutable full-denominator reading ledgers and current
  mechanism backlogs. Pending entries are not source readings.
- [Schema review](schema-review.md) freezes prospective questions and the
  hostile/authority controls before their use.

Run from the repository root:

```bash
python apoly/september_intake.py --root literature/september-2026 coverage
python apoly/september_intake.py --root literature/september-2026 index rebuild
python apoly/september_intake.py --root literature/september-2026 papers "finite orbit configuration free action" --limit 8
python apoly/september_intake.py --root literature/september-2026 paper 2609.01624v2
python apoly/september_intake.py --root literature/september-2026 query "finite orbit configuration free action" --limit 8
```

`papers` searches frozen titles, categories and published source summaries,
including papers with zero mechanism cards. `paper` resolves an exact pinned
paper or base ID and returns its reading status, source summaries and cards;
unresolved versions are retained. `query` searches typed mechanism cards with
their inputs, operations, outputs and guards.

The SQLite index is disposable and ignored by Git; its committed source is
the frozen assignments, published JSONL and manifests. Rebuild after new
publication or backend changes. Results are source-scoped leads; automatic
theorem, adapter, grammar and benchmark promotions remain zero.
Source-reading validation checks pinned bytes, anchors and attested coverage;
mathematical source claims remain source-scoped.

Current coverage is computed from published records, not this prose. Intake
is complete when every frozen target has an honest source record or an
explicit unavailable-source exception and those records can be found through
the current search backend. Bounded extractions remain `incomplete` readings;
their publication completes intake coverage without claiming full review.

Completion checks: 33 backend unit tests, exact coverage/deduplication and
live mechanism, title and ID queries, including a zero-card paper, the final
batch and an unresolved version. Source indexing ran; benchmark discovery,
proof review and trajectory training are deferred to ordinary work campaigns.
