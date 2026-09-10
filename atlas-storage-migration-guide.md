# Atlas storage migration guide

Status: operational, non-destructive. Date: 2026-09-10.

Canonical history is immutable. No historical snapshot is deleted, rewritten,
or demoted. A v1 manifest names one immutable JSON parent plus ordered JSONL
suffixes. A v2 manifest names a parent manifest recursively and verifies both
its file hash and reconstructed semantic digest. Reconstruction must verify
ordinals, file hashes, collection hashes, and final semantic hash.

SQLite remains derived: create it from a reconstructed atlas, query it, and
discard it. Never treat row order, query frequency, or an index as proof
authority. Grammar deltas follow the same parent-digest/ordered-suffix rule.

For future campaigns:

1. append records only after their native receipt passes;
2. write and hash one JSONL suffix per collection;
3. pin the parent manifest and semantic digest;
4. reconstruct in a fresh process and compare every collection;
5. test the previous v1/v2 chain unchanged;
6. build SQLite only after canonical validation.

Rollback means selecting the parent manifest; it never requires deleting
descendants.

> **Freeze evidence, not ontology.**
