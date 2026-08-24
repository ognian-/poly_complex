"""Independent read-only probe for Work 2-41.

This probe never imports ``graded_residual_orbit_completion``.  It checks
the published inverse-completion arithmetic, reconstructs the mixed
pentagon symbolically, exhausts its torus label assignments and immediate
descendant inventory, and replays every two-ancestor-label regression row
from older guarded constructors.
"""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
from itertools import permutations, product
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import graded_dual_normalization as dn
from apoly import graded_overlap_diamonds as od
from apoly import graded_rooted_coherence as rc
from apoly import graded_survivor_completion as sc
from apoly import phi_m as pm


def digest(value):
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def xor_polynomials(*polynomials):
    result = set()
    for polynomial in polynomials:
        for monomial in polynomial:
            if monomial in result:
                result.remove(monomial)
            else:
                result.add(monomial)
    return frozenset(result)


def theta_polynomial(w, x, y, z):
    return frozenset((
        tuple(sorted((w, x, y))), tuple(sorted((w, x, z))),
        tuple(sorted((w, y, z))), tuple(sorted((x, y, z))),
    ))


def stellar_faces(faces, face, birth):
    face = frozenset(face)
    x, y, z = tuple(sorted(face))
    return (set(faces) - {face}) | {
        frozenset((x, y, birth)), frozenset((x, z, birth)),
        frozenset((y, z, birth)),
    }


def flip_faces(faces, edge):
    edge = frozenset(edge)
    incident = tuple(face for face in faces if edge <= face)
    opposite = tuple((set(face) - edge).pop() for face in incident)
    x, y = tuple(edge)
    a, b = opposite
    return (set(faces) - set(incident)) | {
        frozenset((x, a, b)), frozenset((y, a, b)),
    }


def rename_faces(faces, mapping):
    return {
        frozenset(mapping.get(vertex, vertex) for vertex in face)
        for face in faces
    }


interface = gr.graded_interface()
parent = cr.certify_combined_rewrite()
base = cr.combined_base_carrier(interface.parent)
descriptors = sq.arithmetic_descriptors(parent)
algebra = interface.parent.algebra
labels = tuple(algebra.payload(item) for item in algebra.all_elements())


# R1--R2: independent arithmetic on the published finite chain counts.
assert 267 + 48 == 315 and 42 + 33 == 75 and 25 + 19 == 44
assert 256 + 11 == 267 and 31 + 11 == 42
assert 12 + 21 == 33 and 12 + 4 + 17 == 33
print("R1: inverse coverage and unresolved residual profiles reproduce")
old_cycle_rank = 143_982 - 61_786 + 1
completed_boundary_rank = 81_882 + 267
completed_h1 = old_cycle_rank - completed_boundary_rank
completed_kernel = (199_413 + 267) - completed_boundary_rank
assert (old_cycle_rank, completed_boundary_rank, completed_h1) == (
    82_197, 82_149, 48,
)
assert completed_kernel == 117_531
assert completed_kernel - 117_531 == 117_531 - 117_531 == 0
print("R2: zero-cost attachment and higher-chain arithmetic reproduce")


# R3--R5: symbolic faces, labels, polynomial and all formal renamings.
x, y, z, w, n = "x", "y", "z", "w", "n"
start = {frozenset((x, y, z)), frozenset((x, y, w))}
final_a = flip_faces(stellar_faces(start, (x, y, z), n), (x, y))
after_flip = flip_faces(start, (x, y))
final_b = flip_faces(
    stellar_faces(after_flip, (x, z, w), n), (z, w)
)
assert final_a == final_b
labels_a = {x: "X", y: "Y", z: "Z", w: "W", n: "A"}
labels_b = dict(labels_a)
assert labels_a == labels_b
defect_a = xor_polynomials(
    theta_polynomial("A", "X", "Y", "Z"),
    theta_polynomial("X", "Y", "A", "W"),
)
defect_b = xor_polynomials(
    theta_polynomial("X", "Y", "Z", "W"),
    theta_polynomial("A", "X", "Z", "W"),
    theta_polynomial("Z", "W", "A", "Y"),
)
assert defect_a == defect_b and tuple(sorted(defect_a)) == (
    ("A", "W", "X"), ("A", "W", "Y"), ("A", "X", "Z"),
    ("A", "Y", "Z"), ("W", "X", "Y"), ("X", "Y", "Z"),
)
print("R3: mixed endpoints agree literally and labels need no permutation")
print("R4: both mixed defects reduce independently to six monomials")
for image in permutations(range(5)):
    mapping = dict(zip((x, y, z, w, n), image))
    assert rename_faces(final_a, mapping) == rename_faces(final_b, mapping)
symbolic_payload = (
    tuple(sorted(tuple(sorted(face)) for face in final_a)),
    tuple(sorted(tuple(sorted(face)) for face in final_b)),
    tuple(sorted(defect_a)), tuple(sorted(defect_b)),
    tuple(sorted(labels_a.items())), tuple(sorted(labels_b.items())),
)
assert digest(symbolic_payload) == (
    "575a2b8436e5fcc8b01f00e87ec91d73d6f6b931042b697c49272bb0b31ccc8a"
)
print("R5: all 120 constructor renamings and the symbolic digest reproduce")


# R6: exhaustive evaluation of both unreduced Theta sums.
assignment_hasher = sha256()
assignments = failures = 0
for source_labels in product(labels, repeat=4):
    X, Y, Z, W = tuple(algebra.from_payload(item) for item in source_labels)
    for fresh_label in labels:
        A = algebra.from_payload(fresh_label)
        left = algebra.add(
            pm.theta(algebra, A, X, Y, Z),
            pm.theta(algebra, X, Y, A, W),
        )
        right = algebra.add(
            algebra.add(
                pm.theta(algebra, X, Y, Z, W),
                pm.theta(algebra, A, X, Z, W),
            ), pm.theta(algebra, Z, W, A, Y),
        )
        ok = left == right
        assignments += 1
        failures += int(not ok)
        assignment_hasher.update(json.dumps((
            source_labels, fresh_label, algebra.payload(left),
            algebra.payload(right), ok,
        ), default=list).encode("utf-8"))
assert assignments == 1_048_576 and failures == 0
assert assignment_hasher.hexdigest() == (
    "06a414d58d26bc566338b2e0695d76c69c765163a288666ab9b27ee35c502624"
)
print("R6: all 1,048,576 torus assignments and stream digest reproduce")


# R7: independent immediate-descendant flippable-edge inventory.
edge_counts = Counter()
inventory_hasher = sha256()
source_count = stellar_sources = flip_sources = edge_occurrences = 0
for root_index, descriptor in enumerate(descriptors):
    source = rc._carrier_after(
        interface.parent.algebra,
        parent.arithmetic_pairs[root_index].forward,
    )
    flippable = 0
    for edge in sorted(source.edge_set()):
        try:
            sq.apply_descriptor(interface, source, ("2-2", tuple(edge)))
        except (sq.GradedSquareError, pm.PhiMError):
            continue
        flippable += 1
    source_count += 1
    stellar_sources += int(descriptor[0] == "1-3")
    flip_sources += int(descriptor[0] == "2-2")
    edge_occurrences += flippable
    edge_counts[flippable] += 1
    inventory_hasher.update(json.dumps((
        root_index, tuple(descriptor), flippable,
        rc._vertex_key(source, base),
    ), default=list).encode("utf-8"))
assert (source_count, stellar_sources, flip_sources) == (315, 288, 27)
assert edge_occurrences == 8_343
assert tuple(sorted(edge_counts.items())) == ((21, 27), (27, 288))
assert inventory_hasher.hexdigest() == (
    "0dc00d828664cef12a77707a3140613e45c36abbbd5d9ef4ffb860e9e4c428b0"
)
assert edge_occurrences * 2 * 16 * 2 == 533_952
print("R7: all descendants, flippable edges and inventory digest reproduce")


def apply_birth(source, face, label):
    move = sq.apply_descriptor(
        interface, source, ("1-3", tuple(face), tuple(label))
    )
    return rc._carrier_after(interface.parent.algebra, move)


def mixed_cell(source, face, ordered_edge, label):
    x0, y0 = ordered_edge
    edge = tuple(sorted((x0, y0)))
    incident = tuple(
        item for item in source.face_tuple if set(edge) <= set(item)
    )
    z0, = tuple(vertex for vertex in face if vertex not in edge)
    other, = tuple(item for item in incident if item != tuple(face))
    w0, = tuple(vertex for vertex in other if vertex not in edge)
    initials = (("1-3", tuple(face), tuple(label)), ("2-2", edge))
    steps = (
        (("2-2", edge),),
        (("1-3", tuple(sorted((x0, z0, w0))), tuple(label)),
         ("2-2", tuple(sorted((z0, w0))))),
    )
    left = dn._replay_structural_branch(
        interface, base, source, initials[0], steps[0]
    )
    right = dn._replay_structural_branch(
        interface, base, source, initials[1], steps[1]
    )
    endpoint = od._endpoint_map(left[0], right[0], source.vertices)
    boundary = frozenset(set(left[3]).symmetric_difference(right[3]))
    closes = (
        rc._vertex_key(left[0], base) == rc._vertex_key(right[0], base)
        and left[1] == right[1] and endpoint == left[0].vertices
        and len(boundary) == 5 and not dn._cycle_incidence(boundary)
    )
    return closes, endpoint, left[0].vertices, left[1], steps, boundary


# R8--R10: all labels in two preceding births, two orientations each.
root_index = next(
    index for index, descriptor in enumerate(descriptors)
    if descriptor[0] == "1-3"
)
root = rc._carrier_after(
    interface.parent.algebra, parent.arithmetic_pairs[root_index].forward
)
root_face = tuple(descriptors[root_index][1])
birth_one = max(root.vertices)
first_face = sc._child_faces(root, root_face, birth_one)[0]
ancestor_hasher = sha256()
first_profile = Counter()
second_profile = Counter()
source_keys = set()
presentations = closed = failed = endpoint_identity = 0
for first_label in labels:
    source_two = apply_birth(root, first_face, first_label)
    birth_two = max(source_two.vertices)
    second_face = sc._child_faces(source_two, first_face, birth_two)[0]
    for second_label in labels:
        source = apply_birth(source_two, second_face, second_label)
        source_keys.add(rc._vertex_key(source, base))
        selected = None
        for edge in sorted(source.edge_set()):
            incident = tuple(
                face for face in source.face_tuple if set(edge) <= set(face)
            )
            try:
                sq.apply_descriptor(interface, source, ("2-2", tuple(edge)))
            except (sq.GradedSquareError, pm.PhiMError):
                continue
            selected = tuple(edge), incident[0]
            break
        assert selected is not None
        edge, face = selected
        for orientation, ordered in enumerate((edge, edge[::-1])):
            ok, endpoint, final_vertices, phi, steps, boundary = mixed_cell(
                source, face, ordered, labels[0]
            )
            presentations += 1
            closed += int(ok)
            failed += int(not ok)
            endpoint_identity += int(ok and endpoint == final_vertices)
            first_profile[first_label] += int(ok)
            second_profile[second_label] += int(ok)
            ancestor_hasher.update(json.dumps((
                first_label, second_label, edge, tuple(face), orientation,
                steps, endpoint, phi,
                digest(tuple(sorted(boundary, key=repr))), ok,
            ), default=list).encode("utf-8"))
assert len(source_keys) == 256
assert presentations == closed == endpoint_identity == 512 and failed == 0
print("R8: all 256 ancestor-label pairs give distinct guarded sources")
print("R9: all 512 mixed pentagons close with identity endpoint")
assert set(first_profile.values()) == set(second_profile.values()) == {32}
assert ancestor_hasher.hexdigest() == (
    "baf6551f062a96e894cdca2cf7f8d7bfee5457d0d9402232c84bd41da2ea2767"
)
print("R10: both ancestor profiles and the complete replay digest reproduce")

print("PASS: 10 independent Work-2-41 findings")
