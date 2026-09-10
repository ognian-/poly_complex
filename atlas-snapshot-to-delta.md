# Theory 109 snapshot-to-delta conversion

Status: exact canonical conversion. Date: 2026-09-10.

The Theory 109 child snapshot is represented by its immutable Theory 108
parent, five ordered JSONL suffixes, and one manifest. The suffix contains
exactly 93 nodes, 92 edges, 72 higher cells, 2,084 routes, and 26 residual
signatures. Absolute ordinals begin at the corresponding parent lengths.

The manifest retains every noncollection field of the child as an exact
top-level overlay, including its archive seal, global frontier list, counts,
and authority statement. Combining the parent arrays, consecutive suffix
records, and overlay reconstructs the parsed child object exactly.

This is the first nonduplicating canonical atlas edge. It does not yet change
the historical snapshot or declare deltas globally sufficient; the next Work
reconstructs it in an isolated fresh process.

> **Freeze evidence, not ontology.**
