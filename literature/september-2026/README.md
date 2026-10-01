# September source-reading ledger and mechanism backlog

Theory346 is an ongoing, full-denominator intake of the 3,140 canonical
September-ID papers already present in the assistant mirror. It does not claim
that all September submissions were acquired or all mirrored papers already
read. The mirror is read-only.

- [Inventory review](inventory-review.md) explains exact paths, versions,
  aliases and source exceptions. The original inventory and corrections are
  distinct, immutable evidence.
- [Reader instructions](reader-instructions.md) define source traversal,
  hypotheses, proof roadmaps, local mechanisms and separate atlas proposals.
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

Current full coverage is computed from the ledger, not this prose. New readers
may publish completed subsets while long papers remain pending. The campaign
closes only after every frozen target has an honest reading or an explicit
unusable/partial-source exception and the searchable backlog is reviewed.
