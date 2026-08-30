# Work 479 — canonical Work2 incidence archive

Status: complete. Date: 2026-08-30.

## Outcome

The missing evidence now has a deterministic certificate-to-archive
transform and a strict consumer, tested before any frozen Work2 builder is
called.

The semantic archive is canonical JSON with these fields:

~~~text
format_version,
source_commit,
certificate_digests,
stream_digests,
counts,
vertices,
edges,
residual_rows,
archive_digest.
~~~

The audit extension retains complete named payloads for all history,
transport, connector, slide, and schema rows.  No pickle or interpreter-
specific object representation is used.

## Exact joins

The transformer performs three evidence-preserving joins:

1. A strict history witness points to its lower-generation target by
   `(reduced_generation,reduced_germ_digest)`.
2. A connector joins its Work2-49 transport by `history_witness_index`.
3. That transport supplies the actual `parent_witness_index` target.

Each compatible edge retains history, transport, and connector digests plus
its connector schema key.  Rows without a connector are preserved verbatim
as the residual frontier.

## Validation

The synthetic seven-vertex certificate chain exercises:

~~~text
2 disjoint history edges,
2 compatible-choice edges,
1 residual row,
3 graph components.
~~~

Two independent transformations produce byte-equivalent semantic objects,
and a temporary canonical file write/read round trip validates exactly.
The validator checks:

- canonical archive digest;
- contiguous unique vertex and edge indices;
- no dangling source or target;
- strict generation decrease on every retained edge;
- exact edge-kind and frontier profiles;
- disjoint compatible/residual source partition;
- certificate and stream envelopes;
- audit-to-core digest joins.

It explicitly rejects a mutated row, a dangling edge, and a missing audit
payload.

The old builder call count remains zero.  Work 480 can therefore spend the
one authorized computation only after the serialization path is already
sealed.

~~~text
report  Coh_poly/work479-work2-incidence-archive/v1
digest  f26f3af7ebd63e4826606559b2112a084070808244844a5a4cc89e9cbbac7158
~~~

> **Freeze evidence, not ontology.**
