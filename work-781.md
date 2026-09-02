# Work 781 — Lazy geometric chart packing

Status: complete. Date: 2026-09-02.

[apoly/lazy_geometric_chart.py](apoly/lazy_geometric_chart.py) implements
bounded chart packing for alternative derivations, independent rewrites,
cyclic observer closure, and virtual indexed supports. Evidence is frozen in
[evidence/lazy-geometric-chart-v1.json](evidence/lazy-geometric-chart-v1.json).

## Packing retains multiplicity and geometry

A chain of twenty binary semantic alternatives has `2^20 = 1,048,576`
explicit derivations. The chart retains their exact count and sample
provenance in 21 level entries. For `n` independent rewrites, subset dynamic
programming retains all `n!` terminal orders while the cubical carrier records

\[
\binom n2 2^{n-2}
\]

commuting squares and the corresponding three-cubes. At rank nine, 362,880
rewrite orders are represented without listing them.

This is not merely term deduplication: the higher cells say which choices
commute and therefore why the order explosion is redundant.

## Cycles and virtual supports stay finite

The four-node ETP–relation–cycle–holonomy component reaches the same packed
fixed point at depth bounds 4, 8, 16, and 64. Further laps become witnessed
cycle closures rather than new chart states.

A symbolic family with one billion operation instances services four finite
tile requests by materializing only 1, 8, 16, and 4 instances. This realizes
the intended lazy EML/polyhedral refinement discipline: the virtual complex
is primary; concrete nodes are local observations.

Eight items with the same boundary but different sorts, guards, observers,
coefficients, representations, residuals, or realization levels remain eight
keys. Boundary-only packing would collapse all of them and is rejected.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import lazy_geometric_chart as m; print(m.self_check())'
```

All 15 checks pass. Archive SHA-256:
`9bb62a26416759eec5b6472284d4a9d45c0572ad7d1b2de8e5b3f868154da314`.
Report digest:
`7a777ee497c36f08d8374e9df89f1cdad2241926cf749b1350bcad066e6d1757`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
