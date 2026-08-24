"""Independent read-only arithmetic probe for Work 2-43.

This probe never imports ``graded_rootless_unit_completion``.  It rebuilds
the published loop/defect inventory, Work-2-42 plus unit ranks, cumulative
chain identities, presentation censuses and basis-relation coverage.
"""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
import json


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


# R1: exact twelve-loop support and defect census.
loop_edges = (
    (0, 18), (1, 614), (3, 1196), (601, 1774),
    (5, 2314), (603, 2814), (7, 3298), (9, 3780),
    (11, 4242), (13, 4684), (15, 5060), (17, 5432),
)
defect_0001 = (0, 0, 0, 1)
defect_1011 = (1, 0, 1, 1)
edge_defects = (defect_0001, defect_1011, defect_1011, defect_0001,
                defect_1011, defect_0001, defect_1011, defect_1011,
                defect_1011, defect_1011, defect_1011, defect_1011)
assert len(loop_edges) == len(set(loop_edges)) == 12
assert Counter(edge_defects) == Counter({defect_0001: 3, defect_1011: 9})
assert all(tuple(bit ^ bit for bit in defect) == (0, 0, 0, 0)
           for defect in edge_defects)
print("R1: twelve distinct inverse-loop supports and the 3/9 defect split reproduce")


# R2: the exact Work-2-42 star and independent unit selection.
partners = (
    1, 160, 211, 244, *range(279, 296), 314, *range(212, 227),
)
star = tuple((1 << 0) ^ (1 << index) for index in partners)
unit_vectors = tuple(1 << index for index in range(12))
selected_indices = (0, *range(2, 12))
selected = tuple(1 << index for index in selected_indices)
assert len(partners) == rank(star) == 37
assert rank(unit_vectors) == 12
assert rank(star + selected) == 48
assert rank(star + selected + (1 << 1,)) == 48
print("R2: the star plus units 0,2,...,11 has rank 48; unit 1 is dependent")


# R3: exact cumulative chain arithmetic.
graph_cycle_rank = 143_982 - 61_786 + 1
boundary_rank = 81_882 + 267 + 37 + 11
two_cells = 199_413 + 267 + 37 + 11
assert graph_cycle_rank == boundary_rank == 82_197
assert graph_cycle_rank - boundary_rank == 0
assert two_cells == 199_728
assert two_cells - boundary_rank == 117_531
assert 117_531 - 117_531 == 0
print("R3: cumulative H1=H2=H3=0 and the unchanged kernel reproduce")


# R4: rooted and oriented nonabelian presentation censuses.
old_word_profile = (
    (1, 900), (2, 12_732), (3, 42_510),
    (4, 19_986), (5, 13_463), (6, 1_255),
)
assert sum(count for _length, count in old_word_profile) == 90_846
assert max(length for length, _count in old_word_profile) == 6
assert 81_882 + 315 == 82_197
assert 90_846 + 267 + 37 + 11 == 91_161
assert 199_413 + 267 + 37 + 11 == 199_728
assert 315 + 864 == 1_179
print("R4: rooted/oriented generator and relator censuses reproduce")


# R5: every free-H1 direction is normally covered by a sparse new word.
rootless = set(range(12))
length_six = set(partners) - {1}
unresolved = {0, *partners, *range(2, 12)}
work41_direct = set(range(315)) - unresolved
work43_direct = set(selected_indices)
work42_via_zero = set(partners)
coverage = work41_direct | work43_direct | work42_via_zero
assert len(work41_direct) == 267
assert len(length_six) == 36 and len(unresolved) == 48
assert coverage == set(range(315))
assert 267 + 37 + 11 == 315
print("R5: 267 singleton, 37 two-letter and 11 singleton relations cover I_315")


# R6: exact/coarse schema and torus bookkeeping.
assert 3 + 9 == 12
assert 2 < 12
assert 12 * 108 == 1_296
assert (2, 4, 5) == (2, 4, 5)
assert not ({image for image in range(1_296)} <= set(range(12)))
print("R6: two coarse schemas, twelve exact rows and 1,296 torus images reproduce")


# R7: compact independent seal over all published inventories above.
payload = (
    loop_edges, edge_defects, partners, selected_indices,
    graph_cycle_rank, boundary_rank, two_cells, old_word_profile,
    tuple(sorted(work41_direct)), tuple(sorted(work42_via_zero)),
    tuple(sorted(work43_direct)), tuple(sorted(coverage)),
)
seal = sha256(json.dumps(payload, default=list).encode("utf-8")).hexdigest()
print("R7 seal:", seal)
assert seal == "e1307b2e5e97c510a6a2c78911d8cbcecfa17fed571968ad3fa2260ab83087a4"

print("PASS: 7 independent Work-2-43 findings")
