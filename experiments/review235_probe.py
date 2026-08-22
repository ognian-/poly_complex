"""Independent read-only probe of Work 2-36's descendant census."""

from __future__ import annotations

from collections import Counter
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import graded_rooted_coherence as rc


interface = gr.graded_interface()
parent = cr.certify_combined_rewrite()
base = cr.combined_base_carrier(interface.parent)
base_key = cr.carrier_key(base)
descriptors = sq.arithmetic_descriptors(parent)

move_kinds = Counter()
inverse_kinds = Counter()
mixed_kinds = Counter()
schema_keys = set()
move_count = inverse_count = mixed_count = replay_count = 0
first_escape = None

for root_index, root_descriptor in enumerate(descriptors):
    root = parent.arithmetic_pairs[root_index].forward
    descendant = rc._carrier_after(interface.parent.algebra, root)
    menu = rc._all_moves(interface, descendant)
    move_count += len(menu)
    move_kinds.update(move.kind for _, move, _ in menu)
    inverses = tuple(row for row in menu if cr.carrier_key(row[2]) == base_key)
    assert len(inverses) == 1
    inverse_descriptor, inverse_move, restored = inverses[0]
    inverse_count += 1
    inverse_kinds[inverse_move.kind] += 1
    restored_root = sq.apply_descriptor(interface, restored, root_descriptor)
    restored_descendant = rc._carrier_after(interface.parent.algebra, restored_root)
    assert cr.carrier_key(restored_descendant) == cr.carrier_key(descendant)
    for descriptor, move, endpoint in menu:
        if (descriptor, move, endpoint) in inverses:
            continue
        mixed_count += 1
        mixed_kinds[(inverse_move.kind, move.kind)] += 1
        schema_keys.add(rc._local_schema_key(
            descendant, root_index, inverse_descriptor, descriptor
        ))
        replay = (
            rc.pm.vertex_remove(restored_descendant, descriptor[1])
            if descriptor[0] == "3-1" else
            sq.apply_descriptor(interface, restored_descendant, descriptor)
        )
        replay_endpoint = rc._carrier_after(interface.parent.algebra, replay)
        assert cr.carrier_key(replay_endpoint) == cr.carrier_key(endpoint)
        assert tuple(replay.defect) == tuple(move.defect)
        replay_count += 1
    if first_escape is None and root.kind == "1-3":
        candidates = tuple(
            row for row in menu
            if row[1].kind == "1-3" and 9 in row[0][1]
        )
        first_escape = root_index, candidates[0][0], candidates[1][0]

assert len(descriptors) == 315
assert move_count == 108_567
assert move_kinds == Counter({"1-3": 99_936, "2-2": 8_343, "3-1": 288})
assert inverse_count == 315
assert inverse_kinds == Counter({"3-1": 288, "2-2": 27})
assert mixed_count == replay_count == 108_252
assert len(schema_keys) == 108_252
assert mixed_kinds == Counter({
    ("3-1", "1-3"): 92_160,
    ("3-1", "2-2"): 7_776,
    ("2-2", "1-3"): 7_776,
    ("2-2", "2-2"): 540,
})
assert first_escape == (
    0,
    ("1-3", (0, 1, 9), (0, 0, 0, 0)),
    ("1-3", (0, 1, 9), (0, 0, 0, 1)),
)

print("R1: all 315 immediate descendants independently rebuilt")
print("R2: 108,567 oriented moves and kind profile reproduced")
print("R3: exactly one root inverse on each descendant reproduced")
print("R4: all 108,252 inverse/other schemas replay through backtracks")
print("R5: all 108,252 labelled local schema keys are distinct")
print("R6: mixed-kind profile reproduced")
print("R7: the first birth-supported forward/forward escape reproduced")
print("PASS: 7 independent findings")
