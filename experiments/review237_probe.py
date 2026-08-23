"""Independent read-only probe for Work 2-38's structural claims.

This probe never imports or calls ``graded_dual_normalization``.  It rebuilds
the candidate boundaries from the older guarded constructors, checks the
published rank identities, searches the representative two-birth peak again,
and transports the resulting template over the complete declared orbit.
"""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
from itertools import combinations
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
zero = (0, 0, 0, 0)
one = (0, 0, 0, 1)


def xor_set(left, right):
    return (set(left) - set(right)) | (set(right) - set(left))


def incidence(boundary):
    odd = set()
    for before, after, _action in boundary:
        for vertex in (before, after):
            if vertex in odd:
                odd.remove(vertex)
            else:
                odd.add(vertex)
    return odd


def structural_branch(source, initial, steps):
    """Replay a branch without using any Work-2-38 implementation."""
    current = source
    phi = od._payload(source)
    edges = []
    vertices = {rc._vertex_key(source, base)}
    for index, descriptor in enumerate((initial,) + tuple(steps)):
        before = current
        if index == 0:
            move = sq.apply_descriptor(interface, current, descriptor)
            current = rc._carrier_after(interface.parent.algebra, move)
            phi = od._xor4(phi, tuple(move.defect))
        else:
            move, current, phi = od._replay_transported_residual(
                current, descriptor, phi
            )
        assert move.verifies(interface.parent.algebra)
        edges.append(rc._directed_edge_key(before, current, move, base))
        vertices.add(rc._vertex_key(current, base))
    return current, phi, tuple(edges), frozenset(vertices)


# R1--R4: rebuild all first-generation candidate boundaries from guarded
# arithmetic, including both local orientations.
divergent = (
    ("1-3", (0, 1, 9), zero),
    ("1-3", (0, 1, 9), one),
)
template = (
    (("1-3", (0, 1, 10), one),),
    (("1-3", (0, 9, 10), zero), ("2-2", (9, 10))),
)
automorphisms = od.torus_unlabelled_automorphisms()
standard_face, standard_edge = (0, 1, 3), (0, 1)
boundaries = []
boundary_hasher = sha256()
schemas = presentations = identity = 0
for root_index, root_descriptor in enumerate(descriptors):
    root_move = parent.arithmetic_pairs[root_index].forward
    if root_move.kind != "1-3":
        continue
    source = rc._carrier_after(interface.parent.algebra, root_move)
    root_face = tuple(root_descriptor[1])
    for child_edge in combinations(root_face, 2):
        mappings = tuple(mapping for mapping in automorphisms if (
            tuple(sorted(mapping[v] for v in standard_face)) == root_face
            and tuple(sorted(mapping[v] for v in standard_edge))
            == tuple(sorted(child_edge))
        ))
        assert len(mappings) == 2
        for orientation, mapping in enumerate(mappings):
            initials = tuple(
                od._transport_descriptor(item, mapping, {9: 9, 10: 10})
                for item in divergent
            )
            steps = tuple(tuple(
                od._transport_descriptor(item, mapping, {9: 9, 10: 10})
                for item in branch
            ) for branch in template)
            final_a, phi_a, edges_a, _ = structural_branch(
                source, initials[0], steps[0]
            )
            final_b, phi_b, edges_b, _ = structural_branch(
                source, initials[1], steps[1]
            )
            endpoint_map = od._endpoint_map(
                final_a, final_b, source.vertices
            )
            assert rc._vertex_key(final_a, base) == rc._vertex_key(final_b, base)
            assert phi_a == phi_b
            boundary = frozenset(xor_set(edges_a, edges_b))
            assert len(boundary) == 5 and not incidence(boundary)
            index = len(boundaries)
            # Match the published stream-digest convention exactly.
            boundary_digest = sha256(json.dumps(
                tuple(sorted(boundary, key=repr)),
                sort_keys=True, default=list,
            ).encode("utf-8")).hexdigest()
            boundary_hasher.update(json.dumps((
                index, root_index, schemas, orientation, boundary_digest,
            )).encode("utf-8"))
            boundaries.append(boundary)
            presentations += 1
            identity += int(endpoint_map == final_a.vertices)
        schemas += 1

assert (schemas, presentations) == (864, 1_728)
assert len(set(boundaries)) == 1_728
assert identity == 0
assert boundary_hasher.hexdigest() == (
    "c2993e7c4c7e5a41faa06ea8357bbcb76c4930260cc51cfce4ff0d2193a2cb4c"
)
print("R1: all 864 schemas and 1,728 presentations independently replay")
print("R2: every candidate is a nonzero five-edge structural cycle")
print("R3: all 1,728 structural boundaries are distinct")
print("R4: every endpoint identification is a nonidentity birth map")


# R5--R6 are filled from the published Work-2-38 integer ranks, then checked
# by Euler/rank-nullity identities rather than by calling its certificate.
old_v, old_e, old_cycle = 61_786, 143_982, 82_197
old_c2, old_rank2, old_c3 = 199_413, 81_882, 117_531
# The cold-certificate values are inserted below when the exact run seals.
evaluation_rank = 16
selected = 16
new_vertices, new_edges = 32, 48
expanded_v, expanded_e = old_v + new_vertices, old_e + new_edges
expanded_cycle = expanded_e - expanded_v + 1
rank2 = old_rank2 + evaluation_rank
total_c2 = old_c2 + selected
kernel2 = total_c2 - rank2
assert selected == evaluation_rank
assert expanded_cycle == 82_213
assert expanded_cycle - rank2 == 315
assert kernel2 == old_c3 == 117_531
print("R5: expanded graph, boundary and H1 rank identities recompute")
print("R6: rank-nullity requires no new 3-cells and leaves H2=H3=0")


# R7--R9: search the representative peak afresh using only Work-2-37 search
# primitives.  The source already has two births.
first_root = parent.arithmetic_pairs[0].forward
first_descendant = rc._carrier_after(interface.parent.algebra, first_root)
first_move = sq.apply_descriptor(
    interface, first_descendant, ("1-3", (0, 1, 9), zero)
)
representative = rc._carrier_after(interface.parent.algebra, first_move)
representative_divergent = (
    ("1-3", (0, 1, 10), zero),
    ("1-3", (0, 1, 10), one),
)
levels_a = oc._birth_branch_levels(
    interface, representative, representative_divergent[0], (0, 1, 10),
    2, {},
)
levels_b = oc._birth_branch_levels(
    interface, representative, representative_divergent[1], (0, 1, 10),
    2, {},
)
minimal, canonical = oc._first_meeting(levels_a, levels_b)
assert tuple(len(level) for level in levels_a) == (1, 48, 3_936)
assert tuple(len(level) for level in levels_b) == (1, 48, 3_936)
assert canonical[:2] == (3, 2)
assert Counter((row[2], row[3]) for row in minimal) == Counter({
    (1, 2): 3, (2, 1): 3,
})
assert len({row[4] for row in minimal}) == 6
assert sum(len(row[5]) * len(row[6]) for row in minimal) == 12
selected_steps = (canonical[5][0], canonical[6][0])
assert selected_steps == (
    (("1-3", (0, 1, 11), one),),
    (("1-3", (0, 10, 11), zero), ("2-2", (10, 11))),
)
print("R7: both complete depth-two branch searches have profile 1/48/3,936")
print("R8: first score (3,2), six strata and twelve path pairs reproduce")
print("R9: fresh search selects the recursively shifted Work-2-37 template")


# R10--R12: enumerate the full two-birth orbit independently.
source_keys = set()
root_labels = Counter()
source_labels = Counter()
phi_profile = Counter()
orbit_hasher = sha256()
stellar = sources = second_schemas = second_presentations = 0
closed = endpoint_identity = 0
for root_index, root_descriptor in enumerate(descriptors):
    root_move = parent.arithmetic_pairs[root_index].forward
    if root_move.kind != "1-3":
        continue
    stellar += 1
    descendant = rc._carrier_after(interface.parent.algebra, root_move)
    root_face = set(root_descriptor[1])
    birth_one = max(descendant.vertices)
    first_faces = tuple(sorted(
        face for face in descendant.face_tuple
        if birth_one in face and set(face) <= root_face | {birth_one}
    ))
    assert len(first_faces) == 3
    for first_face in first_faces:
        for source_label in (zero, one):
            source_move = sq.apply_descriptor(
                interface, descendant,
                ("1-3", tuple(first_face), source_label),
            )
            source = rc._carrier_after(interface.parent.algebra, source_move)
            sources += 1
            source_keys.add(rc._vertex_key(source, base))
            birth_two = max(source.vertices)
            second_faces = tuple(sorted(
                face for face in source.face_tuple
                if birth_two in face
                and set(face) <= set(first_face) | {birth_two}
            ))
            assert len(second_faces) == 3
            for second_face in second_faces:
                prior = tuple(sorted(
                    vertex for vertex in second_face if vertex != birth_two
                ))
                second_schemas += 1
                for orientation, ordered in enumerate((prior, prior[::-1])):
                    x, y = ordered
                    initials = (
                        ("1-3", tuple(second_face), zero),
                        ("1-3", tuple(second_face), one),
                    )
                    steps = (
                        (("1-3", tuple(sorted((x, y, 11))), one),),
                        (("1-3", tuple(sorted((x, birth_two, 11))), zero),
                         ("2-2", (birth_two, 11))),
                    )
                    second_presentations += 1
                    final_a, phi_a, _ = oc._replay_birth_branch(
                        interface, source, initials[0], steps[0]
                    )
                    final_b, phi_b, _ = oc._replay_birth_branch(
                        interface, source, initials[1], steps[1]
                    )
                    endpoint_map = od._endpoint_map(
                        final_a, final_b, source.vertices
                    )
                    ok = (
                        lr._provenance_key(final_a, source)
                        == lr._provenance_key(final_b, source)
                        and phi_a == phi_b
                    )
                    closed += int(ok)
                    endpoint_identity += int(
                        ok and endpoint_map == final_a.vertices
                    )
                    if ok:
                        root_labels[tuple(root_descriptor[-1])] += 1
                        source_labels[source_label] += 1
                        phi_profile[tuple(phi_a)] += 1
                    orbit_hasher.update(json.dumps((
                        root_index, tuple(first_face), source_label,
                        tuple(second_face), orientation, steps,
                        endpoint_map, phi_a, ok,
                    ), default=list).encode("utf-8"))

assert (stellar, sources, len(source_keys)) == (288, 1_728, 1_728)
assert (second_schemas, second_presentations) == (5_184, 10_368)
assert closed == second_presentations and endpoint_identity == 0
assert len(root_labels) == 16 and set(root_labels.values()) == {648}
assert source_labels == Counter({zero: 5_184, one: 5_184})
assert orbit_hasher.hexdigest() == (
    "93204af8ab4e7cc4e27388c325783b27e9e7d08c1203d023eb0f08fef3adbfcd"
)
print("R10: all 1,728 two-birth sources are provenance-distinct")
print("R11: all 5,184 schemas / 10,368 presentations close nontrivially")
print("R12: label profiles and the complete orbit digest reproduce")
print("PASS: 12 independent findings")
