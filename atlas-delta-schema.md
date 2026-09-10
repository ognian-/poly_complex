# Canonical atlas delta schema

Status: schema v1. Date: 2026-09-10.

A delta record is the triple

```text
(collection, ordinal, payload).
```

The collection fixes one of the five ordered atlas arrays. The ordinal is
the absolute position in the reconstructed child array, not a database row
identifier. The payload is the original JSON object without normalization or
semantic reinterpretation. Fields such as authority, guards, rank, status,
and residual conditions therefore survive verbatim.

The manifest pins the immutable parent file, target file, semantic digest,
parent and child collection lengths, each JSONL file, and the exact nonarray
top-level overlay. Parent records are never copied into a delta. A child is
valid only if every ordinal begins at its parent length, is consecutive, and
its reconstructed object matches the target semantic digest.

This schema describes storage, not ontology. It does not require every
payload to have the same fields, because different typed collections and
historic schema generations legitimately expose different coordinates.

> **Freeze evidence, not ontology.**
