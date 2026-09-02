# Work 748 — Coherence cells derived from the packed chart

## Result

Square and pentagon proof cells now arise from one incidence construction,
without being inserted by name.  For every full triangulation, remove two
diagonals and group the results by their common partial-triangulation core.
The completion fiber has exactly one of two forms:

* four completions joined in a flip square, when the removed flips are
  independent;
* five completions joined in a flip pentagon, when they interact in one
  pentagonal region.

The induced flip graph is checked to be the corresponding cycle, and its
oriented cellular boundary closes.  A square exposes two boundary paths of
length `2` and `2`; a pentagon exposes paths of length `2` and `3`.  These are
precisely the local higher coherences needed by the ETP side of the chart.

## Bounded census

The construction is exhausted for rooted polygons from the pentagon through
the decagon.  At the decagon it starts with 1,430 triangulations and 5,005 flip
edges, and derives:

* 5,005 square 2-cells;
* 2,002 pentagon 2-cells.

Every derived two-face is a closed induced cycle.  The common core and a digest
of the complete face data are retained, so higher cells remember which
ambiguity family they fill rather than merely asserting endpoint equality.

## Consequence

The associahedral geometry is not decoration added after parsing.  It is the
two-dimensional stratum of packed derivational ambiguity.  This gives a
concrete bridge among the poly presentation chart, ETP proof cells, and
higher-dimensional coherence: a chart fiber over a partial object *is* the
local relation cell.

The result remains bounded to polygon triangulations.  It neither proves that
square and pentagon cells generate all global relation-space coherence nor
that every grammar ambiguity has a regular-cell realization.

## Reproducibility

```bash
PYTHONPATH="$PWD/apoly" python3 apoly/polygon_coherence_chart.py
```

Frozen evidence: [polygon-coherence-chart-v1.json](evidence/polygon-coherence-chart-v1.json).
It records 24/24 checks and five caught mutations.  Archive SHA-256:
`298a94c89797e04efd5d2bd15db54503b5013dc386cfa63bcab8b0d891ad1fa2`;
report digest:
`11cd9076f75016a33aa7c263caeca91e4766ff38f232a531392de4028d86a899`.

## Status

**Promoted through the decagon; global coherence generation remains open.**
