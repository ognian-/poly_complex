# Work 879 — Composition discrepancy is a gauge-invariant 2-cell

Status: complete. Date: 2026-09-03.

The executable obstruction census is
[apoly/witness_composition_obstruction.py](apoly/witness_composition_obstruction.py),
with evidence in
[evidence/witness-composition-obstruction-v1.json](evidence/witness-composition-obstruction-v1.json).

## Triangle curvature

Give the three oriented routes of a presentation triangle labels
`c01,c12,c02` in `Z/n`.  Direct minus pasted transport is

\[
\delta=c_{01}+c_{12}-c_{02}.
\]

Changing vertex trivializations by `b0,b1,b2` sends
`cij` to `cij+bj-bi` and leaves `delta` fixed.  Exhaustive censuses for
`2<=n<=7` cover 783 edge assignments and every vertex gauge.  They prove:

- strict composition holds exactly when `delta=0`;
- every obstruction value occurs `n^2` times;
- `delta` completely classifies triangle edge data up to vertex gauge; and
- a nonzero `delta` can be retained by a labelled lax 2-cell.

The last point is deliberately not called semantic coherence.  It becomes a
Work2, categorical, or branch witness only after the corresponding carrier
constructs that 2-cell.

This is the first genuinely cohomological output of the campaign: failure of
strict transport is not arbitrary noise but a gauge-invariant curvature
class with an oriented boundary formula.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m witness_composition_obstruction
```

All 15 checks pass across 184,819 gauge comparisons. Archive SHA-256:
`82c4875c576649782bfb929c97b9bb6c10a055a6b1b7c2ad6d8d489bcbe0ff16`.
Report digest:
`79a4baa968a5e5fef72a43165e1ecffea8d539c50b392c7463fd57a2f44fc542`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
