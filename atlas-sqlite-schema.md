# Derived SQLite atlas schema

Status: executable schema. Date: 2026-09-10.

The schema normalizes nodes, edges, higher cells, arbitrary ordered
incidence, routes, route steps, residual signatures, guards, evidence links,
and global frontiers. Every primary collection also stores the untouched
canonical payload as JSON text and its absolute ordinal.

Incidence deliberately names a general target identifier rather than forcing
every historic attachment to be an edge. Its `resolved` flag makes dangling
or external incidence queryable without deleting it. Route operations are
normalized by position, while route identity, authority, and all uncommon
fields survive in the payload.

SQLite foreign keys protect relations whose types are uniform. The database
is created in a temporary or ignored build location and may always be deleted
and reconstructed from the canonical manifest. Schema migrations must be
paired with query-parity tests; database page layout has no evidentiary role.

> **Freeze evidence, not ontology.**
