# Work 980 — Theory 63 enters the global relation complex without flattening

Status: complete. Date: 2026-09-03.

The incremental importer is
[apoly/theory63_relation_ingestion.py](apoly/theory63_relation_ingestion.py).
Its append-only delta is frozen in
[evidence/theory63-relation-delta-v1.json](evidence/theory63-relation-delta-v1.json).

## Result

All 105 Theory 63 records enter one typed relation delta with their exact
statements, scopes, statuses, artifacts, guards, dependencies, and thematic
facets. The importer retains positive results, guard walls, and open horns;
it does not infer equivalence from a shared facet.

The 95 scoped/closed records and 10 explicitly open records remain visibly
different. Counterexamples and separations are first-class relation cells,
not discarded search failures. External Theory 62 dependencies are explicit
boundary nodes, so the delta can attach incrementally without rewriting its
predecessor.

Authority is derived conservatively from the frozen ledger. No record is
called a source theorem, and the delta contains neither a search score nor a
promotion field. Thus the global complex is richer while the source of truth
remains the rigorous ledger.
