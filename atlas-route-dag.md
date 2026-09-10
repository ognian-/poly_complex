# Shared route-prefix DAG

Status: lossless derived representation. Date: 2026-09-10.

Each nonroot node stores exactly one parent-node identifier and one operation.
A route terminal points to its final node. Walking parents and reversing the
labels reconstructs the original operation sequence. Empty routes point to
the root.

For the Theory 109 atlas, 2,283 explicit sequences contain 11,091 stored
operation occurrences. The shared structure requires 2,280 transitions, a
79.44% reduction in repeated step storage before byte compression. Every
route reconstructs exactly.

Only the sequence is interned. Route status, authority, endpoint, first
failure, evidence, and proof history remain in the canonical route payload.
Consequently two routes with the same steps but different authority may share
a terminal node without becoming the same atlas route.

> **Freeze evidence, not ontology.**
