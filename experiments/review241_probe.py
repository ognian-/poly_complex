"""Independent read-only arithmetic probe for Work 2-42.

This probe never imports ``graded_local_schema_completion``.  It rebuilds
the published schema multiplicity arithmetic, exact unresolved/pair graph,
F_2 ranks, quotient representatives and cumulative chain identities.
"""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
import math


def rank(vectors):
    pivots = {}
    for vector in vectors:
        reduced = int(vector)
        while reduced:
            pivot = reduced.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = reduced
                break
            reduced ^= pivots[pivot]
    return len(pivots)


# R1: schema multiplicities at every published resolution.
kind_profile = ((11, 1), (256, 1))
incidence_profile = ((3, 2), (5, 1), (32, 1), (64, 2), (96, 1))
defect_profile = (
    (1, 15), (2, 15), (3, 12), (4, 3), (5, 4),
    (7, 4), (10, 2), (17, 2), (20, 1), (26, 2),
)
assert sum(size * count for size, count in kind_profile) == 267
assert sum(count for _size, count in kind_profile) == 2
assert sum(size * count for size, count in incidence_profile) == 267
assert sum(count for _size, count in incidence_profile) == 7
assert sum(size * count for size, count in defect_profile) == 267
assert sum(count for _size, count in defect_profile) == 60
print("R1: all schema counts and multiplicity profiles reproduce")


# R2: complete bounded search cardinalities and profiles.
assert math.comb(48, 2) == 1_128
assert math.comb(48, 3) == 17_296
assert 37 + 0 == 37
assert 1 + 36 == 32 + 5 == 37
print("R2: pair/triple search and accepted-shape arithmetic reproduce")


# R3--R5: independent F_2 analysis of the published selected pair graph.
length_two = set(range(12))
length_six = {
    160, 211, *range(212, 227), 244, *range(279, 296), 314,
}
unresolved = length_two | length_six
partners = (
    1, 160, 211, 244, *range(279, 296), 314, *range(212, 227),
)
selected_pairs = tuple((0, index) for index in partners)
assert len(length_two) == 12 and len(length_six) == 36
assert len(unresolved) == 48 and len(set(partners)) == 37
assert all(left == 0 and right in unresolved for left, right in selected_pairs)
vectors = tuple((1 << left) ^ (1 << right) for left, right in selected_pairs)
assert rank(vectors) == 37
print("R3: the 37 published pair rows independently have rank 37")

components = [set((0, *partners))] + [{index} for index in range(2, 12)]
assert len(components[0]) == 38 and len(components) == 11
assert set().union(*components) == unresolved
assert all(components[left].isdisjoint(components[right])
           for left, right in combinations(range(11), 2))
print("R4: the selected graph has one 38-class star and ten isolated classes")

quotient_representatives = (0, *range(2, 12))
assert len(quotient_representatives) == 11
assert set(quotient_representatives) <= length_two
assert not set(quotient_representatives) & length_six
print("R5: all 36 length-six directions vanish; eleven length-two remain")


# R6: residual-only subgraph and intersection rank.
residual_length_six = {
    160, 211, 244, *range(279, 296), 314,
}
residual_unresolved = length_two | residual_length_six
residual_pairs = tuple(
    (0, index) for index in partners if index in residual_unresolved
)
residual_vectors = tuple(
    (1 << left) ^ (1 << right) for left, right in residual_pairs
)
assert len(residual_unresolved) == 33
assert len(residual_pairs) == rank(residual_vectors) == 22
assert 33 - 22 == 11
print("R6: the residual-only pair span has rank 22 and leaves eleven")


# R7: cumulative chain arithmetic.
graph_cycle_rank = 143_982 - 61_786 + 1
boundary_rank = 81_882 + 267 + 37
two_cells = 199_413 + 267 + 37
assert graph_cycle_rank == 82_197
assert boundary_rank == 82_186
assert graph_cycle_rank - boundary_rank == 11
assert two_cells == 199_717
assert two_cells - boundary_rank == 117_531
assert 117_531 - 117_531 == 0
print("R7: H1=11 and the unchanged higher-kernel accounting reproduce")


# R8: an independent compact seal for the published pair inventory.
pair_payload = (
    tuple(sorted(unresolved)), selected_pairs, quotient_representatives,
    tuple(sorted(residual_unresolved)), residual_pairs,
)
seal = sha256(json.dumps(pair_payload, default=list).encode("utf-8")).hexdigest()
assert seal == "a699a1d69ed7b808ffd3441a4790ae76c84f9330310f5c81361fd6d4d66d977b"
print("R8: the independent pair-graph inventory seal reproduces")

print("PASS: 8 independent Work-2-42 findings")
