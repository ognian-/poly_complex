"""Independent read-only probe for Work 2-40.

This probe never imports ``graded_path_reuse_completion``.  It checks the
published post-240 arithmetic, rebuilds the symbolic polynomial/endpoint
identity, materializes every representative all-label path bundle from the
older guarded constructors, and replays the complete all-ancestor-label
audit.
"""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
from itertools import combinations, permutations, product
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import graded_dual_normalization as dn
from apoly import graded_oriented_completion as oc
from apoly import graded_overlap_diamonds as od
from apoly import graded_rooted_coherence as rc
from apoly import phi_m as pm


def digest(value):
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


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


def child_faces(source, parent_face, birth):
    return tuple(sorted(
        face for face in source.face_tuple
        if birth in face and set(face) <= set(parent_face) | {birth}
    ))


interface = gr.graded_interface()
parent = cr.certify_combined_rewrite()
base = cr.combined_base_carrier(interface.parent)
descriptors = sq.arithmetic_descriptors(parent)
algebra = interface.parent.algebra
labels = tuple(algebra.payload(item) for item in algebra.all_elements())
label_pairs = tuple(combinations(labels, 2))


# R1--R2: independent arithmetic on the published pivot/free inventories.
pivots = (
    13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 29,
    30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 46, 47,
    48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 62, 63, 64,
    65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 78, 79, 80, 81,
    82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 96, 97, 98, 99, 100,
    101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 112, 113, 114,
    115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 129,
    130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142,
    143, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156,
    157, 158, 159, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171,
    172, 173, 174, 175, 176, 178, 179, 180, 181, 182, 183, 184, 185,
    186, 187, 188, 189, 190, 191, 192, 195, 196, 197, 198, 199, 200,
    201, 202, 203, 204, 205, 206, 207, 208, 209, 212, 213, 214, 215,
    216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 229, 230,
    231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243,
    247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259,
    260, 261, 263, 264, 265, 266, 267, 268, 269, 270, 271, 272, 273,
    274, 275, 276, 277,
)
free = tuple(index for index in range(315) if index not in pivots)
assert len(pivots) == 240 and len(free) == 75
assert free == (
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 28, 44, 45, 61, 77,
    93, 94, 95, 111, 127, 128, 144, 160, 161, 177, 193, 194, 210,
    211, 227, 228, 244, 245, 246, 262, 278, 279, 280, 281, 282, 283,
    284, 285, 286, 287, 288, 289, 290, 291, 292, 293, 294, 295, 296,
    297, 298, 299, 300, 301, 302, 303, 304, 305, 306, 307, 308, 309,
    310, 311, 312, 313, 314,
)
print("R1: the published 240 pivots and 75 free coordinates partition F_2^315")
assert 59 + 16 == 12 + 42 + 21 == 12 + 63 == 15 + 12 + 48 == 75
assert 12 + 3 + 29 + 31 == 75
print("R2: residual support, sector and automorphism profiles all exhaust 75")


# R3: independent radial-family arithmetic.
stellar_radial = 288 * 3 * 2 * 2 * len(label_pairs)
flip_radial = 27 * 2 * 2 * 2 * len(label_pairs)
assert (stellar_radial, flip_radial, stellar_radial + flip_radial) == (
    414_720, 25_920, 440_640,
)
print("R3: the two all-label radial extensions total 440,640 presentations")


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


# R4--R5: independent symbolic face, label and polynomial calculation.
x, y, z, n, m = "x", "y", "z", "n", "m"
start = {frozenset((x, y, z))}
final_a = stellar_faces(
    stellar_faces(start, (x, y, z), n), (x, y, n), m
)
final_b = flip_faces(
    stellar_faces(stellar_faces(start, (x, y, z), n), (x, z, n), m),
    (z, n),
)
birth_swap = {n: m, m: n}
assert final_a == rename_faces(final_b, birth_swap)
labels_a = {x: "X", y: "Y", z: "Z", n: "A", m: "B"}
labels_b = {x: "X", y: "Y", z: "Z", n: "B", m: "A"}
assert labels_a == {
    birth_swap.get(vertex, vertex): label for vertex, label in labels_b.items()
}
defect_a = xor_polynomials(
    theta_polynomial("A", "X", "Y", "Z"),
    theta_polynomial("B", "X", "Y", "A"),
)
defect_b = xor_polynomials(
    theta_polynomial("B", "X", "Y", "Z"),
    theta_polynomial("A", "X", "Z", "B"),
    theta_polynomial("Z", "B", "Y", "A"),
)
assert defect_a == defect_b and len(defect_a) == 6
print("R4: symbolic endpoints agree after the two-birth transposition")
print("R5: both branch defects reduce independently to the same six monomials")

for image in permutations(range(5)):
    mapping = dict(zip((x, y, z, n, m), image))
    assert rename_faces(final_a, mapping) == rename_faces(
        rename_faces(final_b, birth_swap), mapping
    )
print("R6: all 120 formal-vertex bijections preserve the endpoint identity")


# R7: independent exhaustive evaluation of the two unreduced Theta sums.
assignment_hasher = sha256()
assignments = failures = 0
for source_labels in product(labels, repeat=3):
    X, Y, Z = tuple(algebra.from_payload(row) for row in source_labels)
    for pair in label_pairs:
        A, B = tuple(algebra.from_payload(row) for row in pair)
        left = algebra.add(
            pm.theta(algebra, A, X, Y, Z),
            pm.theta(algebra, B, X, Y, A),
        )
        right = algebra.add(
            algebra.add(
                pm.theta(algebra, B, X, Y, Z),
                pm.theta(algebra, A, X, Z, B),
            ), pm.theta(algebra, Z, B, Y, A),
        )
        ok = left == right
        assignments += 1
        failures += int(not ok)
        assignment_hasher.update(json.dumps((
            source_labels, pair, algebra.payload(left),
            algebra.payload(right), ok,
        ), default=list).encode("utf-8"))
assert assignments == 491_520 and failures == 0
assert assignment_hasher.hexdigest() == (
    "2715c280ae88313871c933c5b9bd194f0ecdf46839ce7281bbc5c6339624774d"
)
print("R7: all 491,520 torus label assignments and their stream digest reproduce")


def generic_structural_cell(source, face, ordered, pair):
    x0, y0 = ordered
    z0, = tuple(vertex for vertex in face if vertex not in ordered)
    birth = max(source.vertices) + 1
    initials = (
        ("1-3", tuple(face), tuple(pair[0])),
        ("1-3", tuple(face), tuple(pair[1])),
    )
    steps = (
        (("1-3", tuple(sorted((x0, y0, birth))), tuple(pair[1])),),
        (("1-3", tuple(sorted((x0, z0, birth))), tuple(pair[0])),
         ("2-2", (z0, birth))),
    )
    left = dn._replay_structural_branch(
        interface, base, source, initials[0], steps[0]
    )
    right = dn._replay_structural_branch(
        interface, base, source, initials[1], steps[1]
    )
    endpoint = od._endpoint_map(left[0], right[0], source.vertices)
    boundary = frozenset(set(left[3]).symmetric_difference(right[3]))
    assert (rc._vertex_key(left[0], base) == rc._vertex_key(right[0], base)
            and left[1] == right[1] and endpoint != left[0].vertices
            and len(boundary) == 5 and not dn._cycle_incidence(boundary))
    return (
        frozenset(set(left[3]) | set(right[3])),
        frozenset(left[4] | right[4]), boundary,
    )


def bundle(source, faces, edge_menu, expected):
    old_edges = set()
    old_vertices = {rc._vertex_key(source, base)}
    cells = []
    boundary_hasher = sha256()
    path_hasher = sha256()
    edge_occurrences = Counter()
    vertex_occurrences = Counter()
    for face in faces:
        for edge in edge_menu(face):
            for orientation, ordered in enumerate((edge, edge[::-1])):
                for pair in label_pairs:
                    for label in pair:
                        move = sq.apply_descriptor(
                            interface, source,
                            ("1-3", tuple(face), tuple(label)),
                        )
                        after = rc._carrier_after(interface.parent.algebra, move)
                        old_edges.add(rc._directed_edge_key(
                            source, after, move, base
                        ))
                        old_vertices.add(rc._vertex_key(after, base))
                    edges, vertices, boundary = generic_structural_cell(
                        source, face, ordered, pair
                    )
                    cells.append((edges, vertices, boundary))
                    boundary_hasher.update(json.dumps((
                        tuple(face), tuple(edge), orientation, pair,
                        digest(tuple(sorted(boundary, key=repr))), (),
                    ), default=list).encode("utf-8"))
                    path_hasher.update(json.dumps((
                        tuple(face), tuple(edge), orientation, pair,
                        digest(tuple(sorted(edges, key=repr))),
                        digest(tuple(sorted(vertices, key=repr))),
                    ), default=list).encode("utf-8"))
    all_edges = set().union(*(set(row[0]) for row in cells))
    all_vertices = set().union(*(set(row[1]) for row in cells))
    new_edges = all_edges - old_edges
    new_vertices = all_vertices - old_vertices
    for edges, vertices, _boundary in cells:
        edge_occurrences.update(edges - old_edges)
        vertex_occurrences.update(vertices - old_vertices)
    boundary_edges = set().union(*(set(row[2]) for row in cells))
    edge_index = {
        edge: index for index, edge in enumerate(sorted(boundary_edges, key=repr))
    }
    boundary_rank = rank(
        sum(1 << edge_index[edge] for edge in row[2]) for row in cells
    )
    measured = (
        len(cells), len({row[2] for row in cells}), len(old_edges),
        len(new_vertices), len(new_edges),
        sum(value > 1 for value in edge_occurrences.values()),
        sum(value > 1 for value in vertex_occurrences.values()),
        tuple(sorted(Counter(edge_occurrences.values()).items())),
        tuple(sorted(Counter(vertex_occurrences.values()).items())),
        len(new_edges) - len(new_vertices), boundary_rank,
        boundary_hasher.hexdigest(), path_hasher.hexdigest(),
    )
    assert measured == expected


# R8--R9: replay all 4,800 cells and recompute literal reuse/rank profiles.
stellar_index = next(
    index for index, descriptor in enumerate(descriptors)
    if descriptor[0] == "1-3"
)
stellar_source = rc._carrier_after(
    interface.parent.algebra, parent.arithmetic_pairs[stellar_index].forward
)
root_face = tuple(descriptors[stellar_index][1])
stellar_birth = max(stellar_source.vertices)
stellar_faces = child_faces(stellar_source, root_face, stellar_birth)
inherited = lambda face: (
    tuple(vertex for vertex in face if vertex != stellar_birth),
)
all_edges = lambda face: tuple(combinations(face, 2))
bundle(stellar_source, stellar_faces, inherited, (
    720, 720, 48, 1_080, 1_800, 360, 360,
    ((1, 1_440), (2, 360)), ((1, 720), (2, 360)), 720, 720,
    "654fa889d349c49b23beb524fa476e2223694f71b4d73eeb5aca8e73fe2c9e66",
    "5fc911c9ca1bb25aebfb6a3f35fd9fb05e3c2bb1949bd23d7d23178ed8d64f85",
))
bundle(stellar_source, stellar_faces, all_edges, (
    2_160, 2_160, 48, 2_160, 4_320, 2_160, 2_160,
    ((1, 2_160), (2, 2_160)), ((2, 2_160),), 2_160, 2_160,
    "090a2d8129ea74cc337e00877b57413e95ffe960835978c123790cb8192e72c5",
    "dc5c42dbf66947450f7bc95119140e32aadaa9328b2eb52ac0b5e3932f209f83",
))
print("R8: both complete stellar bundles reproduce path reuse, raw rank and digests")

flip_index = next(
    index for index, descriptor in enumerate(descriptors)
    if descriptor[0] == "2-2"
)
flip_source = rc._carrier_after(
    interface.parent.algebra, parent.arithmetic_pairs[flip_index].forward
)
flip_faces = tuple(sorted(set(flip_source.face_tuple) - set(base.face_tuple)))
diagonal_edge = tuple(sorted(set(flip_faces[0]) & set(flip_faces[1])))
diagonal = lambda _face: (diagonal_edge,)
bundle(flip_source, flip_faces, diagonal, (
    480, 480, 32, 720, 1_200, 240, 240,
    ((1, 960), (2, 240)), ((1, 480), (2, 240)), 480, 480,
    "0ba4eb4ba9e3ddab0ecf4263d7734c8ac99479526ecaf0bf39cf910b10b56dd2",
    "eff37fdf38c73580e94530fabbc2fe4bf99793a14e40db41bd7c0ef237227b27",
))
bundle(flip_source, flip_faces, all_edges, (
    1_440, 1_440, 32, 1_440, 2_880, 1_440, 1_440,
    ((1, 1_440), (2, 1_440)), ((2, 1_440),), 1_440, 1_440,
    "57a8312a2bb4afa0be451d260167e84b2ccccd9822976f4decf1f7d40a7d7743",
    "38f95f9cd0f21012b26ca26a68945b299ea226405dd54f9ea64d77812587770a",
))
print("R9: both complete flip bundles reproduce path reuse, raw rank and digests")


def apply_birth(source, face, label):
    move = sq.apply_descriptor(
        interface, source, ("1-3", tuple(face), tuple(label))
    )
    return rc._carrier_after(interface.parent.algebra, move)


def generic_cell(source, face, ordered, left_label, right_label):
    x0, y0 = ordered
    z0, = tuple(vertex for vertex in face if vertex not in ordered)
    birth = max(source.vertices) + 1
    initials = (
        ("1-3", tuple(face), tuple(left_label)),
        ("1-3", tuple(face), tuple(right_label)),
    )
    steps = (
        (("1-3", tuple(sorted((x0, y0, birth))), tuple(right_label)),),
        (("1-3", tuple(sorted((x0, z0, birth))), tuple(left_label)),
         ("2-2", (z0, birth))),
    )
    final_a, phi_a, _ = oc._replay_birth_branch(
        interface, source, initials[0], steps[0]
    )
    final_b, phi_b, _ = oc._replay_birth_branch(
        interface, source, initials[1], steps[1]
    )
    endpoint = od._endpoint_map(final_a, final_b, source.vertices)
    closes = (
        rc._vertex_key(final_a, base) == rc._vertex_key(final_b, base)
        and phi_a == phi_b
    )
    return closes, endpoint, final_a.vertices, phi_a, steps


# R10--R12: all 16^2 ancestor labels, three newest faces and orientations.
root = stellar_source
first_face = stellar_faces[0]
zero, one = labels[0], labels[1]
source_keys = set()
first_profile = Counter()
second_profile = Counter()
ancestor_hasher = sha256()
presentations = closed = identity = 0
for first_label in labels:
    source_two = apply_birth(root, first_face, first_label)
    birth_two = max(source_two.vertices)
    second_face = child_faces(source_two, first_face, birth_two)[0]
    for second_label in labels:
        source = apply_birth(source_two, second_face, second_label)
        source_keys.add(rc._vertex_key(source, base))
        birth_three = max(source.vertices)
        faces = child_faces(source, second_face, birth_three)
        for face in faces:
            inherited_edge = tuple(
                vertex for vertex in face if vertex != birth_three
            )
            for orientation, ordered in enumerate(
                    (inherited_edge, inherited_edge[::-1])):
                ok, endpoint, final_vertices, phi, steps = generic_cell(
                    source, face, ordered, zero, one
                )
                presentations += 1
                closed += int(ok)
                identity += int(ok and endpoint == final_vertices)
                first_profile[first_label] += int(ok)
                second_profile[second_label] += int(ok)
                ancestor_hasher.update(json.dumps((
                    first_label, second_label, tuple(face), orientation,
                    steps, endpoint, phi, ok,
                ), default=list).encode("utf-8"))
assert len(source_keys) == 256 and presentations == closed == 1_536
assert not identity and set(first_profile.values()) == {96}
assert set(second_profile.values()) == {96}
print("R10: all 256 ancestor-label pairs produce distinct nested sources")
print("R11: all 1,536 constructor presentations close by birth transposition")
assert ancestor_hasher.hexdigest() == (
    "4affd0bbc64713ec5663dffa8b74be74ccd556fd153b0711f13178ed253318e1"
)
print("R12: both ancestor profiles and the complete replay digest reproduce")

print("PASS: 12 independent Work-2-40 findings")
