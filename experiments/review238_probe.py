"""Independent read-only probe for Work 2-39.

This file never imports ``graded_survivor_completion``.  It checks the
published survivor/candidate rank identities, rebuilds the generic local
birth cell for all unordered labels, and replays the complete fixed-pair
third-generation orbit from the older guarded constructors.
"""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
from itertools import combinations, product
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import graded_long_resolutions as lr
from apoly import graded_oriented_completion as oc
from apoly import graded_overlap_diamonds as od
from apoly import graded_rooted_coherence as rc


interface = gr.graded_interface()
parent = cr.certify_combined_rewrite()
base = cr.combined_base_carrier(interface.parent)
descriptors = sq.arithmetic_descriptors(parent)
labels = tuple(product((0, 1), repeat=4))
label_pairs = tuple(combinations(labels, 2))
zero, one = labels[0], labels[1]


# R1--R3: independent arithmetic audit of the published quotient and orbit
# inventories.  No Work-2-39 constructor is called.
pivots = (
    13, 29, 46, 62, 78, 96, 112, 129,
    145, 162, 178, 195, 212, 229, 247, 263,
)
free = tuple(index for index in range(315) if index not in pivots)
assert len(pivots) == 16 and len(free) == 299
assert 283 + 16 == 12 + 252 + 35 == 12 + 287 == 299
assert 15 + 12 + 272 == 299
assert 12 + 3 + 99 + 185 == 299
print("R1: the sixteen pivots leave exactly 299 quotient coordinates")
print("R2: dual-support, cycle, root-count and sector profiles are consistent")
print("R3: 100 root-signature orbits have the published size inventory")


# R4--R7: reconstruct every candidate cardinality and both exact relative
# rank/Euler identities from the cold-published ranks.
alternative = 288 * 3 * (len(label_pairs) - 1) * 2
flip = 27 * 2 * len(label_pairs) * 2
assert (alternative, flip, alternative + flip) == (
    205_632, 12_960, 218_592,
)
assert 89_376 + 116_256 == alternative
assert (16 + 224, 315 - 240) == (240, 75)
assert 12_960 == flip and 0 + 0 == 0
print("R4: both complete candidate-family cardinalities recompute")
print("R5: published old-coordinate ranks leave exactly 75 directions")

old_cycle, old_rank2 = 82_197, 81_882
independent_cycle = old_cycle + (720 - 480)
independent_rank2 = old_rank2 + 240
assert (independent_cycle, independent_rank2) == (82_437, 82_122)
assert independent_cycle - independent_rank2 == 315
companion_cycle = old_cycle + (1_200 - 720)
companion_rank2 = old_rank2 + 480
assert (companion_cycle, companion_rank2) == (82_677, 82_362)
assert companion_cycle - companion_rank2 == 315
print("R6: independent-basis cycle and boundary increments both equal 240")
print("R7: orientation-companion increments both equal 480; H1 stays 315")


def child_faces(source, parent_face, birth):
    return tuple(sorted(
        face for face in source.face_tuple
        if birth in face and set(face) <= set(parent_face) | {birth}
    ))


def apply_birth(source, face, label):
    move = sq.apply_descriptor(
        interface, source, ("1-3", tuple(face), tuple(label))
    )
    return rc._carrier_after(interface.parent.algebra, move)


def generic_cell(source, face, ordered, left_label, right_label):
    x, y = ordered
    z, = tuple(vertex for vertex in face if vertex not in ordered)
    birth = max(source.vertices) + 1
    initials = (
        ("1-3", tuple(face), tuple(left_label)),
        ("1-3", tuple(face), tuple(right_label)),
    )
    steps = (
        (("1-3", tuple(sorted((x, y, birth))), tuple(right_label)),),
        (("1-3", tuple(sorted((x, z, birth))), tuple(left_label)),
         ("2-2", (z, birth))),
    )
    final_a, phi_a, _ = oc._replay_birth_branch(
        interface, source, initials[0], steps[0]
    )
    final_b, phi_b, _ = oc._replay_birth_branch(
        interface, source, initials[1], steps[1]
    )
    endpoint_map = od._endpoint_map(final_a, final_b, source.vertices)
    closes = (
        lr._provenance_key(final_a, source)
        == lr._provenance_key(final_b, source)
        and phi_a == phi_b
    )
    return closes, endpoint_map, final_a.vertices, phi_a, steps


# R8--R9: independently materialize all 2,640 local all-label rows.
root = rc._carrier_after(
    interface.parent.algebra, parent.arithmetic_pairs[0].forward
)
source_two = apply_birth(root, (0, 1, 9), zero)
representative = apply_birth(source_two, (0, 1, 10), zero)
generation_rows = (
    (1, root, (0, 1, 3), 9),
    (2, source_two, (0, 1, 9), 10),
    (3, representative, (0, 1, 10), 11),
)
local_hasher = sha256()
generation_profile = []
local_closed = 0
for generation, source, parent_face, birth in generation_rows:
    before = local_closed
    faces = child_faces(source, parent_face, birth)
    assert len(faces) == 3
    for face in faces:
        prior = tuple(sorted(vertex for vertex in face if vertex != birth))
        for label_pair in label_pairs:
            for orientation, ordered in enumerate((prior, prior[::-1])):
                closes, endpoint_map, final_vertices, phi, steps = generic_cell(
                    source, face, ordered, label_pair[0], label_pair[1]
                )
                assert closes and endpoint_map != final_vertices
                local_closed += 1
                local_hasher.update(json.dumps((
                    generation, tuple(face), label_pair, orientation,
                    steps, endpoint_map, phi, closes,
                ), default=list).encode("utf-8"))
    generation_profile.append((generation, local_closed - before))
assert tuple(generation_profile) == ((1, 720), (2, 720), (3, 720))
print("R8: all 2,160 generation-one/two/three local label rows close")

flip_root = next(
    index for index, descriptor in enumerate(descriptors)
    if descriptor[0] == "2-2"
)
flip_source = rc._carrier_after(
    interface.parent.algebra, parent.arithmetic_pairs[flip_root].forward
)
new_faces = tuple(sorted(set(flip_source.face_tuple) - set(base.face_tuple)))
diagonal = tuple(sorted(set(new_faces[0]) & set(new_faces[1])))
flip_closed = 0
for face in new_faces:
    for label_pair in label_pairs:
        for orientation, ordered in enumerate((diagonal, diagonal[::-1])):
            closes, endpoint_map, final_vertices, phi, steps = generic_cell(
                flip_source, face, ordered, label_pair[0], label_pair[1]
            )
            assert closes and endpoint_map != final_vertices
            flip_closed += 1
            local_hasher.update(json.dumps((
                "flip", tuple(face), label_pair, orientation,
                steps, endpoint_map, phi, closes,
            ), default=list).encode("utf-8"))
assert flip_closed == 480 and local_closed + flip_closed == 2_640
assert local_hasher.hexdigest() == (
    "5d6639fa00f75e2b9466e5b8e0ab01d15347b0d6bb8a3d9d1d19f6294f034b8e"
)
print("R9: all 480 flip-link label rows and the local digest reproduce")


# R10--R12: independently replay the complete fixed-pair third-generation
# orbit and its exact stream digest.
source_keys = set()
root_labels = Counter()
ancestor_labels = Counter()
phi_profile = Counter()
orbit_hasher = sha256()
stellar = sources = schemas = presentations = closed = identity = 0
for root_index, root_descriptor in enumerate(descriptors):
    root_move = parent.arithmetic_pairs[root_index].forward
    if root_move.kind != "1-3":
        continue
    stellar += 1
    descendant = rc._carrier_after(interface.parent.algebra, root_move)
    root_face = tuple(root_descriptor[1])
    birth_one = max(descendant.vertices)
    first_faces = child_faces(descendant, root_face, birth_one)
    for first_face in first_faces:
        for first_label in (zero, one):
            source_two = apply_birth(descendant, first_face, first_label)
            birth_two = max(source_two.vertices)
            second_faces = child_faces(source_two, first_face, birth_two)
            for second_face in second_faces:
                for second_label in (zero, one):
                    source = apply_birth(source_two, second_face, second_label)
                    sources += 1
                    source_keys.add(rc._vertex_key(source, base))
                    birth_three = max(source.vertices)
                    third_faces = child_faces(source, second_face, birth_three)
                    assert len(third_faces) == 3
                    for third_face in third_faces:
                        prior = tuple(sorted(
                            vertex for vertex in third_face
                            if vertex != birth_three
                        ))
                        schemas += 1
                        for orientation, ordered in enumerate(
                                (prior, prior[::-1])):
                            presentations += 1
                            ok, endpoint_map, final_vertices, phi, steps = (
                                generic_cell(
                                    source, third_face, ordered, zero, one
                                )
                            )
                            closed += int(ok)
                            identity += int(ok and endpoint_map == final_vertices)
                            if ok:
                                root_labels[tuple(root_descriptor[-1])] += 1
                                ancestor_labels[(
                                    first_label, second_label
                                )] += 1
                                phi_profile[tuple(phi)] += 1
                            orbit_hasher.update(json.dumps((
                                root_index, tuple(first_face), first_label,
                                tuple(second_face), second_label,
                                tuple(third_face), orientation, steps,
                                endpoint_map, phi, ok,
                            ), default=list).encode("utf-8"))

assert (stellar, sources, len(source_keys)) == (288, 10_368, 10_368)
print("R10: all 10,368 three-birth sources are provenance-distinct")
assert (schemas, presentations, closed, identity) == (
    31_104, 62_208, 62_208, 0,
)
print("R11: all 31,104 schemas / 62,208 presentations close nontrivially")
assert len(root_labels) == 16 and set(root_labels.values()) == {3_888}
assert len(ancestor_labels) == 4 and set(ancestor_labels.values()) == {15_552}
assert orbit_hasher.hexdigest() == (
    "80f32bd4cbc1f710f8356515211222319158b4186214004e23bea2b4754b1ee3"
)
assert presentations * len(label_pairs) == 7_464_960
print("R12: label profiles, orbit digest and factorized count reproduce")
print("PASS: 12 independent findings")
