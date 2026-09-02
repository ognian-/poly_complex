# Work 782 — Bounded parallel-route enumeration

Status: complete. Date: 2026-09-02.

[apoly/parallel_route_enumerator.py](apoly/parallel_route_enumerator.py)
provides the first actual route generator over the observer meta-grammar.
Evidence is frozen in
[evidence/parallel-route-enumerator-v1.json](evidence/parallel-route-enumerator-v1.json).

## Complete within the declared bound

Two independent algorithms—a recursive simple-path traversal and a
subset-state dynamic program—agree on all 106 typed routes of length at most
eight in the frozen atlas. Every route retains its guards, edge provenance,
residual packet, and lineage support.

Grouping by typed endpoints finds four parallel-route lenses. They are the
ETP-cell, typed-relation, cycle-space, and holonomy routes into the common
chain shadow. Each has one direct-versus-topological alternative, and the
engine locates its first divergent production and the residual data unique to
each side.

The four-object coherence cycle is independently recovered. Repeated nodes
are excluded from simple routes rather than silently unrolled; its existence
is retained as higher chart structure from Work 781.

## What enumeration means

A parallel pair is a question, not a commuting square. The two ETP-to-chain
routes, for example, respectively retain a direct geometric-realization
residual and the plot/topology route's smooth-realization residual. Their
common endpoints justify comparison, but only an observer-level semantic
model can decide whether they agree.

Four attacks reject repeated or incomposable routes, empty guards,
nonparallel comparisons, and routes outside the declared bound.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import parallel_route_enumerator as m; print(m.self_check())'
```

All 16 checks pass. The atlas yields 106 routes, one simple cycle, four
parallel groups, and four route pairs. Archive SHA-256:
`08e69e78bc2ad30554ecac5324fa8b08771767a7dd099c76e6571056d51d7b73`.
Report digest:
`47be179113b62a21a74b825ae9a806229fa8e1d80db096b330caa8dab29c7a3b`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
