from fractions import Fraction
from itertools import combinations
from math import comb
import json

# Bounded source-local diagnostics, not a general extremal theorem checker.
empty_layer = [
    {"k": k, "alpha": 0, "printed_normalized_bound": str(Fraction(2 * k, k - 2)),
     "direct_square_sum_ratio": str(Fraction(comb(2*k, k+2), comb(2*k-1, k+2)))}
    for k in (3, 4, 5)
]
base = frozenset(range(4))
universe = [frozenset(c) for k in (2, 3, 4) for c in combinations(base, k)]
max_size, maximizers = 0, []
for mask in range(1 << len(universe)):
    family = [s for i, s in enumerate(universe) if mask & (1 << i)]
    if any(not (s & t) for s in family for t in family):
        continue
    if any(sum(t < s for t in family) > len(s) for s in family):
        continue
    if len(family) > max_size:
        max_size, maximizers = len(family), []
    if len(family) == max_size:
        middle = [s for s in family if len(s) == 2]
        common = set.intersection(*(set(s) for s in middle)) if middle else set()
        maximizers.append({"middle": [sorted(s) for s in middle], "star": bool(common)})
print(json.dumps({
    "schema": "SeptemberSourceLocalFiniteDiagnostic-v1",
    "paper_id": "2609.24747v1",
    "scope": "Printed alpha-zero quadratic and exhaustive k=2 universe only",
    "empty_middle_layer": empty_layer,
    "k2": {"enumerated_families": 1 << len(universe), "maximum_size": max_size,
           "maximizer_count": len(maximizers), "star_count": sum(x['star'] for x in maximizers),
           "maximizers": maximizers},
    "general_extremal_theorem_verified": False,
    "automatic_promotions": 0,
}, indent=2))
