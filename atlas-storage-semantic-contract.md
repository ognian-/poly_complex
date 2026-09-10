# Atlas storage semantic contract

Status: prospectively frozen. Date: 2026-09-10.

The current Theory 109 snapshot is the reference semantic value. Its five
ordered collections contain 2,303 nodes, 3,473 edges, 3,327 higher cells,
46,417 routes, and 1,604 residual signatures.

## Canonical representation

The proposed canonical extension consists of:

1. an immutable parent identified by SHA-256;
2. one canonical JSONL delta for each collection;
3. a manifest containing schema version, parent digest, ordered record
   counts, per-delta digests, and the reconstructed semantic digest.

Records remain ordered. Reconstruction is valid only when it has structural
equality with the legacy object after parsing: record identity, order,
incidence, route steps, guards, status, authority, and residual fields must
all agree. Equal counts or an equal query answer are insufficient.

## Derived representations

A route DAG may intern repeated route prefixes and traces. A normalized
SQLite database is a derived index over the reconstructed canonical object.
It is not the source of truth and must be disposable. Its schema may add
indexes and normalized incidence tables, but may neither synthesize authority
nor omit failed routes.

The following projections require parity tests:

- objects by rank, lineage, and status;
- incoming and outgoing typed incidence;
- higher-cell boundary membership;
- routes by operation prefix, endpoint, first failure, and authority;
- residuals by carrier, observer, and zero condition;
- provenance from an atlas object to its evidence artifact.

## Promotion gate

The adapter is promoted only if a fresh process can reconstruct the legacy
snapshot, materialize SQLite, answer the frozen query suite, export the same
semantic object, and delete the database without information loss. Database
page bytes need not be reproducible; canonical deltas and query results do.

Storage operations never promote mathematical claims. They preserve an
existing authority field exactly or fail.

> **Freeze evidence, not ontology.**
