# Proof-fibre metric search guide

Status: complete at Work 2044.

For every nontrivial `S4` reduced-word fibre, normalize total-variation
distance to a goal profile by the largest variation across one rewrite edge.
The triangle inequality makes the resulting heuristic consistent and
admissible for unit-cost search.

Across all 346 ordered source/target tasks, deterministic A* expands

| observer | expanded vertices |
|---|---:|
| zero heuristic | 2,504 |
| scalar length profile | 2,296 |
| addressed proof profile | 2,146 |

Scalar response strictly improves 154 tasks over the zero baseline.  The
addressed response improves a further 103 tasks over scalar response, while
returning exactly the same shortest distances and retaining the complete
proof graph.

This is evidence of practical search value, not theorem authority or an
asymptotic bound.

Evidence: [complete benchmark](evidence/proof-fibre-metric-search-guide-v1.json).
