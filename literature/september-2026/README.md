# September source-reading ledger and mechanism backlog

Theory346 indexes the 3,140 canonical September-ID papers already present in
the assistant mirror as searchable, source-scoped mathematical records. It
does not claim that all September submissions were acquired or that every
paper has been reviewed in full. The mirror is read-only.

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
python apoly/september_intake.py --root literature/september-2026 query "finite orbit configuration free action" --limit 8
```

The SQLite index is disposable and ignored by Git; its committed source is
the published JSONL and manifests. Lexical results expose source mechanisms,
not executable atlas paths. No automatic theorem, adapter, grammar or
benchmark promotion occurs. Source-reading validation checks pinned bytes,
anchors and attested coverage; mathematical source claims remain source-scoped.

Current coverage is computed from published records, not this prose. Intake
is complete when every frozen target has an honest source record or an
explicit unavailable-source exception and those records can be found through
the current search backend. Bounded extractions remain `incomplete` readings;
their publication completes intake coverage without claiming full review.
