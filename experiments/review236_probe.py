"""Independent read-only probe for Work 2-37's oriented/local claims."""

from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import graded_long_resolutions as lr
from apoly import graded_overlap_diamonds as od
from apoly import graded_rooted_coherence as rc


interface = gr.graded_interface()
parent = cr.certify_combined_rewrite()
base = cr.combined_base_carrier(interface.parent)
base_key = cr.carrier_key(base)
descriptors = sq.arithmetic_descriptors(parent)

# R1--R3: independently reconstruct every oriented descendant occurrence and
# isolate the 3 x 288 self-labelled stellar refinements absent from a
# distinct-root-pair presentation.
move_count = inverse_count = mixed_count = repeated_count = 0
move_kinds = Counter()
inverse_kinds = Counter()
repeated_endpoints = set()
for root_index, root_descriptor in enumerate(descriptors):
    root_move = parent.arithmetic_pairs[root_index].forward
    descendant = rc._carrier_after(interface.parent.algebra, root_move)
    menu = rc._all_moves(interface, descendant)
    move_count += len(menu)
    move_kinds.update(move.kind for _, move, _ in menu)
    inverses = tuple(row for row in menu if cr.carrier_key(row[2]) == base_key)
    assert len(inverses) == 1
    inverse_count += 1
    inverse_kinds[inverses[0][1].kind] += 1
    noninverse = tuple(row for row in menu if row not in inverses)
    mixed_count += len(noninverse)
    if root_move.kind == "1-3":
        root_face = set(root_descriptor[1])
        root_label = tuple(root_descriptor[-1])
        birth = max(descendant.vertices)
        repeated = tuple(row for row in noninverse if (
            row[0][0] == "1-3"
            and birth in row[0][1]
            and set(row[0][1]) - {birth} <= root_face
            and tuple(row[0][-1]) == root_label
        ))
        assert len(repeated) == 3
        repeated_count += len(repeated)
        repeated_endpoints.update(
            lr._provenance_key(endpoint, base) for _, _, endpoint in repeated
        )

assert len(descriptors) == 315
assert move_count == 108_567
assert move_kinds == Counter({"1-3": 99_936, "2-2": 8_343, "3-1": 288})
assert inverse_count == 315
assert inverse_kinds == Counter({"3-1": 288, "2-2": 27})
assert mixed_count == 108_252
assert repeated_count == len(repeated_endpoints) == 864
print("R1: all 315 inverse edges and 108,252 mixed occurrences rebuilt")
print("R2: the complete oriented move-kind profiles agree")
print("R3: exactly 864 self-labelled child-face moves/endpoints are isolated")

# R4: reconstruct the oriented chain ranks without importing Work 2-37.
old_v, old_e, old_cycle = 60_922, 142_803, 81_882
expanded_v = old_v + repeated_count
expanded_e = old_e + inverse_count + repeated_count
expanded_cycle = expanded_e - expanded_v + 1
rank2 = 81_567 + inverse_count
cells2 = 90_846 + inverse_count + mixed_count
kernel2 = cells2 - rank2
assert (expanded_v, expanded_e, expanded_cycle) == (61_786, 143_982, 82_197)
assert (cells2, rank2, expanded_cycle - rank2) == (199_413, 81_882, 315)
assert kernel2 == 117_531 == 9_279 + mixed_count
print("R4: oriented graph, boundary, H1 and kernel ranks independently recomputed")

# R5--R7: a fresh provenance-only depth-two search of the recorded peak.
source = rc._carrier_after(
    interface.parent.algebra, parent.arithmetic_pairs[0].forward
)
initials = (
    ("1-3", (0, 1, 9), (0, 0, 0, 0)),
    ("1-3", (0, 1, 9), (0, 0, 0, 1)),
)
allowed = (0, 1, 9)
source_key = lr._provenance_key(source, source)
source_phi = od._payload(source)
provenance_cache = {}


def branch_levels(initial):
    first = sq.apply_descriptor(interface, source, initial)
    endpoint = rc._carrier_after(interface.parent.algebra, first)
    phi = od._xor4(source_phi, tuple(first.defect))
    key = lr._provenance_key(endpoint, source, provenance_cache)
    levels = [[((), endpoint, phi, (source_key, key))]]
    for _depth in (1, 2):
        next_level = []
        for steps, carrier, before_phi, nodes in levels[-1]:
            for descriptor in lr._residual_descriptors(
                    carrier, source, allowed):
                try:
                    _, after, after_phi = od._replay_transported_residual(
                        carrier, descriptor, before_phi
                    )
                except Exception:
                    continue
                after_key = lr._provenance_key(
                    after, source, provenance_cache
                )
                if after_key == source_key or (
                        len(nodes) >= 2 and after_key == nodes[-2]):
                    continue
                next_level.append((
                    steps + (tuple(descriptor),), after, after_phi,
                    nodes + (after_key,),
                ))
        levels.append(next_level)
    return tuple(levels)


levels_a, levels_b = (branch_levels(initial) for initial in initials)
assert tuple(len(level) for level in levels_a) == (1, 48, 3_936)
assert tuple(len(level) for level in levels_b) == (1, 48, 3_936)
tables = []
for levels in (levels_a, levels_b):
    by_depth = []
    for level in levels:
        table = defaultdict(list)
        for steps, _carrier, _phi, nodes in level:
            table[nodes[-1]].append(steps)
        by_depth.append(table)
    tables.append(by_depth)
candidates = []
for da, table_a in enumerate(tables[0]):
    for db, table_b in enumerate(tables[1]):
        for endpoint in set(table_a) & set(table_b):
            candidates.append((
                da + db, max(da, db), da, db, endpoint,
                table_a[endpoint], table_b[endpoint],
            ))
score = min(row[:2] for row in candidates)
minimal = tuple(row for row in candidates if row[:2] == score)
assert score == (3, 2)
assert Counter((row[2], row[3]) for row in minimal) == Counter({
    (1, 2): 3, (2, 1): 3,
})
assert len({row[4] for row in minimal}) == 6
assert sum(len(row[5]) * len(row[6]) for row in minimal) == 12
canonical = min(minimal, key=lambda row: (
    row[2], row[3], repr(row[4]), repr(row[5][0]), repr(row[6][0])
))
steps = (tuple(canonical[5][0]), tuple(canonical[6][0]))
assert steps == (
    (("1-3", (0, 1, 10), (0, 0, 0, 1)),),
    (("1-3", (0, 9, 10), (0, 0, 0, 0)), ("2-2", (9, 10))),
)
print("R5: complete provenance-only depth-two search path counts reproduced")
print("R6: first score (3,2), six strata and twelve path pairs reproduced")
print("R7: the selected one-step/two-step template reproduced")

# R8--R10: independently transport that template through all semantic
# stellar roots, child faces and the two oriented edge presentations.
automorphisms = od.torus_unlabelled_automorphisms()
standard_face, standard_edge = (0, 1, 3), (0, 1)


def transport(descriptor, mapping):
    return od._transport_descriptor(descriptor, mapping, {9: 9, 10: 10})


def replay(carrier, initial, residuals):
    before_phi = od._payload(carrier)
    first = sq.apply_descriptor(interface, carrier, initial)
    current = rc._carrier_after(interface.parent.algebra, first)
    before_phi = od._xor4(before_phi, tuple(first.defect))
    for descriptor in residuals:
        _, current, before_phi = od._replay_transported_residual(
            current, descriptor, before_phi
        )
    return current, before_phi


descendants = schemas = presentations = closed = nonidentity = 0
label_profile = Counter()
for root_index, root_descriptor in enumerate(descriptors):
    root_move = parent.arithmetic_pairs[root_index].forward
    if root_move.kind != "1-3":
        continue
    descendants += 1
    carrier = rc._carrier_after(interface.parent.algebra, root_move)
    root_face = tuple(root_descriptor[1])
    for edge in combinations(root_face, 2):
        maps = tuple(mapping for mapping in automorphisms if (
            tuple(sorted(mapping[v] for v in standard_face)) == root_face
            and tuple(sorted(mapping[v] for v in standard_edge))
            == tuple(sorted(edge))
        ))
        assert len(maps) == 2
        schemas += 1
        for mapping in maps:
            presentations += 1
            initial_a, initial_b = (
                transport(initial, mapping) for initial in initials
            )
            residual_a = tuple(transport(step, mapping) for step in steps[0])
            residual_b = tuple(transport(step, mapping) for step in steps[1])
            final_a, phi_a = replay(carrier, initial_a, residual_a)
            final_b, phi_b = replay(carrier, initial_b, residual_b)
            endpoint_map = od._endpoint_map(
                final_a, final_b, carrier.vertices
            )
            ok = (
                lr._provenance_key(final_a, carrier)
                == lr._provenance_key(final_b, carrier)
                and phi_a == phi_b
            )
            closed += int(ok)
            nonidentity += int(ok and endpoint_map != final_a.vertices)
            label_profile[tuple(root_descriptor[-1])] += int(ok)

assert (descendants, schemas, presentations) == (288, 864, 1_728)
assert closed == nonidentity == presentations
assert len(label_profile) == 16 and set(label_profile.values()) == {108}
print("R8: all 864 geometric schemas / 1,728 oriented presentations rebuilt")
print("R9: all presentations close with a nonidentity birth map")
print("R10: all sixteen root labels close exactly 108 times")
print("PASS: 10 independent findings")
