# Canonical Delta and Derived Index Theorem

Status: proved for atlas schema v1 and the Theory 109 fixture.
Date: 2026-09-10.

Let (P) be the sealed Theory 108 parent and (A) the Theory 109 atlas whose
five ordered collections contain (P) as exact prefixes. Let
\(operatorname{Enc}_P(A)\) be the schema-v1 manifest and ordered JSONL
suffixes. Then

\[
 \operatorname{Dec}_P(\operatorname{Enc}_P(A))=A                 \tag{SA.1}
\]

as parsed JSON objects, not merely up to record count. All collection
digests, ordinals, noncollection metadata, and the original archive seal are
preserved. Reordered, truncated, and wrong-parent controls are rejected.

For explicit route sequences, the shared-prefix DAG has an inverse decoder.
For the normalized SQLite materialization (M(A)), exporting canonical
payloads in ordinal order recovers all five arrays, and the frozen query suite
agrees with direct traversal:

\[
 E(M(A))|_{\rm collections}=A|_{\rm collections}.                \tag{SA.2}
\]

Consequently schema-v1 deltas are a canonical, nonduplicating representation
of this atlas edge, while the route DAG and SQLite database are lossless
derived views. SQLite remains disposable.

The equivalence is authority-preserving because every payload is opaque to
the encoder and retained exactly. Query results inherit their records'
authority; neither indexing nor frequency promotes a claim.

Prospective heldout H6 has a positive result in this frozen receiver. This is
not a theorem about every future schema or arbitrary database migration.
Every future delta must pin its parent and pass the same hostile gates.
Existing historical snapshots remain valid and need not be rewritten.

> **Freeze evidence, not ontology.**
