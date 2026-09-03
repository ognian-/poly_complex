# Work 958 — the common carrier acquires a residual Segal base

Status: complete. Date: 2026-09-03.

The construction is
[apoly/residual_segal_base.py](apoly/residual_segal_base.py), with frozen
evidence in
[evidence/residual-segal-base-v1.json](evidence/residual-segal-base-v1.json).

## Result

The associahedral rotation graph now carries a three-truncated path-Segal
object.  A `k`-simplex is a composable string of `k` actual generators, and
the Segal map records its consecutive edges.  Concatenating those edges is
the exact inverse through degree three.

This structural Segal property does **not** create semantic comparison
cells.  On the five-leaf carrier the 14 presentations and 21 undirected
rotation generators have three declared square and six declared pentagon
fillers.  They kill graph `H1` and retain the associahedral boundary `H2`
class, but parallel paths outside a declared boundary remain unfilled.
Likewise, all presentations can share one observed value while most ordered
pairs have no direct actual arrow.

The residual fibre has nine independent fields: value, proof, phase, metric,
factorization, descent, curvature, guards, and provenance.  Rotation,
crossing, semantic-observer, and descent arrows transport different subsets;
no transport is inferred from the existence of another.

The typed computad spans relative dimensions zero through three and keeps
squares, pentagons, Yang--Baxter cells, two hexagons, and coherence among
fillers as different boundary signatures.  It is therefore a base on which
the next Works can attempt native sections without filling absent horns by
definition.

> **Freeze evidence, not ontology.**
