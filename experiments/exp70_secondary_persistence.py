"""Experiment 70 -- exact secondary/fiber polytopes and flip persistence.

Run with::

    sage -python experiments/exp70_secondary_persistence.py

Every polyhedral and filtration comparison is exact over ``QQ``/``ZZ``.
"""

from __future__ import annotations

import os
import sys
from collections import Counter, deque
from itertools import combinations

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from sage.all import Polyhedron, QQ, RDF, RR  # noqa: E402

from apoly.defect_resolution import hexagon_defect_resolution  # noqa: E402
from apoly.polytope_invariants import (  # noqa: E402
    DECLARED_SPECIALIZATION,
    PRIMARY_REALIZATION,
    PROJECTION_WEIGHTS,
    SECOND_REALIZATION,
    active_facet_normals,
    build_secondary_polytope,
    build_signature_polytopes,
    centered_absolute_values,
    coefficient_l1_debt,
    extension_complexity_bracket,
    gkz_vector,
    lower_star_persistence,
    minimax_connection_threshold,
    monotone_path_fiber_polytope,
    parameter_arrangement,
    potential_equality_walls,
    signature_value,
    specialized_values,
    sublevel_cycle_syzygy_profile,
    validate_realization,
)
from apoly.secondary import (  # noqa: E402
    flip_graph,
    triangulation_diagonals,
    triangulations_convex_ngon,
)


PASSED = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(condition: bool, label: str, detail=None) -> None:
    global PASSED
    if not condition:
        raise AssertionError(label if detail is None else f"{label}: {detail!r}")
    PASSED += 1
    suffix = "" if detail is None else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}")


def check_raises(exception, function, *args, **kwargs) -> None:
    try:
        function(*args, **kwargs)
    except exception:
        return
    except Exception as exc:  # pragma: no cover - fail-fast diagnostic
        raise AssertionError(
            f"expected {exception.__name__}, received {type(exc).__name__}"
        ) from exc
    raise AssertionError(f"expected {exception.__name__}")


def interval_pairs(data) -> Counter:
    return Counter((interval.birth, interval.death) for interval in data.intervals)


def shortest_sublevel_path(values, edges, source, target, ceiling):
    allowed = {index for index, value in enumerate(values) if value <= ceiling}
    if source not in allowed or target not in allowed:
        return None
    adjacency = {vertex: [] for vertex in allowed}
    for left, right in edges:
        if left in allowed and right in allowed:
            adjacency[left].append(right)
            adjacency[right].append(left)
    previous = {source: None}
    queue = deque([source])
    while queue:
        vertex = queue.popleft()
        for neighbour in sorted(adjacency[vertex]):
            if neighbour not in previous:
                previous[neighbour] = vertex
                queue.append(neighbour)
    if target not in previous:
        return None
    path = []
    cursor = target
    while cursor is not None:
        path.append(cursor)
        cursor = previous[cursor]
    return tuple(reversed(path))


print("Experiment 70 -- exact secondary/fiber polytopes and flip persistence")

section("A. Fixed rational GKZ secondary polytope")

secondary = build_secondary_polytope()
triangulations = secondary.triangulations
graph = flip_graph(6)
flip_edges = tuple(sorted((left, right) for left, right, _ in graph["edges"]))

check(
    secondary.realization == tuple(tuple(QQ(x) for x in point)
                                   for point in PRIMARY_REALIZATION),
    "A1 the primary rational realization is frozen before GKZ construction",
    secondary.realization,
)
check(
    len(triangulations) == len(set(secondary.gkz_vectors)) == 14,
    "A2 all fourteen triangulations give distinct exact GKZ vertices",
)
check(
    secondary.polyhedron.dimension() == 3
    and tuple(secondary.polyhedron.f_vector()) == (1, 14, 21, 9, 1),
    "A3 the secondary polytope is the three-dimensional associahedron",
    tuple(secondary.polyhedron.f_vector()),
)
check(
    secondary.edges == flip_edges,
    "A4 its complete one-skeleton is exactly the 21-edge flip graph",
)
check(
    len(secondary.affine_equations) == 3
    and all(
        row[0] + sum(row[index + 1] * vector[index] for index in range(6)) == 0
        for row in secondary.affine_equations
        for vector in secondary.gkz_vectors
    ),
    "A5 all three primitive affine-hull equations replay on every vertex",
)
check(
    Counter(map(len, secondary.facet_vertices)) == Counter({5: 6, 4: 3}),
    "A6 the nine exact facets split as six pentagons and three squares",
    Counter(map(len, secondary.facet_vertices)),
)
check(
    all(
        row[0] + sum(row[index + 1] * vector[index] for index in range(6)) >= 0
        for row in secondary.facet_inequalities
        for vector in secondary.gkz_vectors
    ),
    "A7 every primitive facet inequality has the certified inward orientation",
)
check(
    active_facet_normals(secondary, 0) == (
        (-16, 0, 0, 0, 1, 1, 0),
        (-4, 0, 0, 0, 0, 1, 0),
        (128, 0, 0, 0, -3, -5, -4),
    )
    and active_facet_normals(secondary, 9) == (
        (-4, 0, 0, 0, 1, 0, 0),
        (-3, 0, 0, 0, 0, 0, 1),
        (321, 0, 0, 0, -9, -15, -5),
    ),
    "A8 the T0 and T9 normal cones have their three exact active facet rows",
)

# Independent Catalan recount: choose all maximal noncrossing sets of three
# diagonals, without calling the triangulation recursion.
diagonals = tuple(
    (left, right)
    for left, right in combinations(range(6), 2)
    if right != left + 1 and (left, right) != (0, 5)
)


def independent_cross(first, second):
    if set(first) & set(second):
        return False
    left, right = sorted(first)
    other_left, other_right = sorted(second)
    return ((left < other_left < right)
            != (left < other_right < right))


diagonal_sets = tuple(
    frozenset(candidate)
    for candidate in combinations(diagonals, 3)
    if not any(independent_cross(left, right)
               for left, right in combinations(candidate, 2))
)
diagonal_edges = tuple(
    (left, right)
    for left, right in combinations(range(len(diagonal_sets)), 2)
    if len(diagonal_sets[left] ^ diagonal_sets[right]) == 2
)
check(
    len(diagonal_sets) == 14 and len(diagonal_edges) == 21,
    "A9 an independent maximal-noncrossing recount gives 14 vertices/21 edges",
)
check(
    set(diagonal_sets) == {
        triangulation_diagonals(triangulation, 6)
        for triangulation in triangulations
    },
    "A10 the independent diagonal census contains every recursive triangulation",
)

secondary_two = build_secondary_polytope(SECOND_REALIZATION)
check(
    secondary_two.polyhedron.dimension() == 3
    and tuple(secondary_two.polyhedron.f_vector()) == (1, 14, 21, 9, 1)
    and secondary_two.edges == flip_edges,
    "A11 a second rational realization reproduces the full combinatorial type",
)
swapped = build_secondary_polytope(tuple((y, x) for x, y in PRIMARY_REALIZATION))
check(
    set(swapped.gkz_vectors) == set(secondary.gkz_vectors),
    "A12 swapping ambient coordinates preserves every normalized GKZ vector",
)
rotation = 2
rotated = build_secondary_polytope(
    PRIMARY_REALIZATION[rotation:] + PRIMARY_REALIZATION[:rotation]
)
check(
    set(rotated.gkz_vectors) == {
        tuple(vector[(index + rotation) % 6] for index in range(6))
        for vector in secondary.gkz_vectors
    },
    "A13 cyclic vertex relabelling only permutes GKZ coordinates",
)

section("B. Signature image hull and common-signature fiber slice")

signature_data = build_signature_polytopes()
check(
    signature_data.signatures == (
        (1, 1, 1, 1), (0, 1, 2, 1), (1, 2, 0, 1),
        (0, 2, 1, 1), (0, 3, 0, 1), (1, 0, 2, 1),
        (0, 0, 3, 1), (2, 1, 0, 1), (2, 0, 1, 1),
        (1, 1, 1, 1), (1, 2, 0, 1), (1, 0, 2, 1),
        (2, 1, 0, 1), (2, 0, 1, 1),
    ),
    "B1 all fourteen coefficient vectors are frozen in (1,a,b,ab) order",
)
check(
    len(signature_data.unique_signatures) == 9
    and signature_data.image_hull.dimension() == 2
    and tuple(signature_data.image_hull.f_vector()) == (1, 4, 4, 1),
    "B2 the signature image is a two-dimensional four-vertex hull",
)
check(
    {tuple(vertex) for vertex in signature_data.image_hull.vertex_generator()} == {
        (0, 0, 3, 1), (0, 3, 0, 1), (2, 0, 1, 1), (2, 1, 0, 1),
    },
    "B3 the four exact signature-hull vertices are classified",
)
check(
    {tuple(equation) for equation in signature_data.image_hull.equation_generator()}
    == {(-1, 0, 0, 0, 1), (-3, 1, 1, 1, 0)},
    "B4 the signature hull lies in cab=1 and c0+ca+cb=3",
)
check(
    tuple(map(len, signature_data.face_groups)) == (4, 6, 6, 4),
    "B5 the four signature column classes have sizes 4,6,6,4",
)
check(
    signature_data.fiber_slice.dimension() == 16
    and signature_data.fiber_slice.n_vertices() == 576
    and signature_data.fiber_slice.n_facets() == 20,
    "B6 the nonnegative target slice is Delta3 x Delta5 x Delta5 x Delta3",
    "dimension 16, 576 vertices, 20 facets",
)
check(
    signature_data.fiber_slice.n_vertices()
    == 4 * 6 * 6 * 4,
    "B7 an independent product recount recovers every algebraic fiber vertex",
)
check(
    signature_data.geometric_target_indices == (0, 9)
    and signature_data.geometric_target_hull.dimension() == 1,
    "B8 only T0 and T9 are geometric target vertices and span a segment",
)
check(
    extension_complexity_bracket(secondary.polyhedron) == (4, 9)
    and extension_complexity_bracket(signature_data.image_hull) == (3, 4)
    and extension_complexity_bracket(signature_data.fiber_slice) == (17, 20),
    "B9 displayed facets give finite xc brackets without a minimality claim",
)
check(
    {tuple(inequality) for inequality
     in signature_data.image_hull.inequality_generator()} == {
        (3, -1, -1, 0, 0), (0, 0, 1, 0, 0),
        (0, 1, 0, 0, 0), (2, -1, 0, 0, 0),
    },
    "B10 all four primitive signature-hull facets are exact",
)

section("C. A named Billera--Sturmfels monotone-path fiber polytope")

fiber = monotone_path_fiber_polytope(secondary)
check(
    fiber.weights == tuple(QQ(weight) for weight in PROJECTION_WEIGHTS)
    and fiber.image_interval == (402, 798)
    and (fiber.source, fiber.target) == (13, 0),
    "C1 h=sum 2^i z_i is generic with exact image [402,798]",
)
check(
    fiber.monotone_paths == (
        (13, 8, 5, 0), (13, 8, 7, 2, 0),
        (13, 11, 6, 1, 0), (13, 11, 6, 5, 0),
        (13, 11, 9, 3, 1, 0), (13, 12, 7, 2, 0),
        (13, 12, 10, 4, 2, 0), (13, 12, 10, 4, 3, 1, 0),
        (13, 12, 10, 9, 3, 1, 0),
    ),
    "C2 exhaustive DAG recursion gives exactly nine monotone source-sink paths",
)
check(
    all(
        sum(weight * coordinate for weight, coordinate
            in zip(fiber.weights, integral)) == 600
        for integral in fiber.path_integrals
    ),
    "C3 every normalized path integral lies over the interval midpoint 600",
)
check(
    fiber.polyhedron.dimension() == 2
    and tuple(fiber.polyhedron.f_vector()) == (1, 9, 9, 1)
    and fiber.polyhedron.n_vertices() == len(fiber.path_integrals),
    "C4 the normalized Billera--Sturmfels fiber polytope is an exact nonagon",
)
check(
    extension_complexity_bracket(fiber.polyhedron) == (3, 9),
    "C5 its displayed nonagon gives 3 <= xc <= 9; the minimum stays open",
)
scaled_fiber = monotone_path_fiber_polytope(
    secondary, tuple(3 * weight for weight in PROJECTION_WEIGHTS)
)
reverse_fiber = monotone_path_fiber_polytope(
    secondary, tuple(-weight for weight in PROJECTION_WEIGHTS)
)
check(
    set(scaled_fiber.path_integrals) == set(fiber.path_integrals),
    "C6 positive projection scaling preserves the normalized fiber polytope",
)
check(
    reverse_fiber.source == fiber.target
    and reverse_fiber.target == fiber.source
    and set(reverse_fiber.path_integrals) == set(fiber.path_integrals),
    "C7 projection reversal reverses paths but preserves their integral hull",
)
check(
    Polyhedron(vertices=fiber.path_integrals[1:], base_ring=QQ).n_vertices() == 8,
    "C8 deleting one path integral deletes one exposed nonagon vertex",
)
fiber_projection = fiber.polyhedron.affine_hull_projection(return_all_data=True).image
check(
    {tuple(inequality) for inequality in fiber_projection.inequality_generator()} == {
        (-161, 33, 0), (-15379, 1947, 462), (-1597, 165, 66),
        (1849, -121, -88), (10223, -847, -352), (-590, 57, 27),
        (-130, 11, 11), (-76, 0, 33), (614, -51, -21),
    },
    "C9 projection to the first two GKZ coordinates gives all nine exact facets",
)

section("D. Parameter walls, lower-star barcodes, and merge quotients")

arrangement = parameter_arrangement()
check(
    arrangement.equations == (
        (0, 1, -1), (1, -3, 2), (1, -2, 1), (1, -1, 0),
        (1, 0, -1), (1, 1, -2), (1, 2, -3), (2, -3, 1),
        (2, -1, -1), (2, 1, -3),
    ),
    "D1 all pairwise potential equalities reduce to ten lines in QQ[a,b]",
)
check(
    all(constant + a_coefficient + b_coefficient == 0
        for constant, a_coefficient, b_coefficient in arrangement.equations)
    and arrangement.common_intersection == (1, 1),
    "D2 all ten lines meet at the total-tie point (1,1)",
)
check(
    str(arrangement.characteristic_polynomial) == "x^2 - 10*x + 9"
    and arrangement.region_count == 20
    and arrangement.bounded_region_count == 0,
    "D3 the exact arrangement has 20 open chambers and no bounded chamber",
)
check(
    arrangement.selected_point == DECLARED_SPECIALIZATION
    and 0 not in arrangement.selected_sign_vector,
    "D4 the declared specialization (2,5) lies in one open chamber",
    arrangement.selected_sign_vector,
)

raw_values = specialized_values(signature_data.signatures)
raw_persistence = lower_star_persistence(raw_values)
check(
    raw_values == (18, 22, 15, 19, 16, 21, 25, 14, 17, 18, 15, 21, 14, 17),
    "D5 the complete specialized potential vector is exact",
)
check(
    interval_pairs(raw_persistence) == Counter({(QQ(14), None): 1})
    and not raw_persistence.merge_events
    and all(statistic[2] == 1 for statistic in raw_persistence.level_statistics),
    "D6 raw-potential H0 has one infinite bar and a one-branch merge quotient",
)

absolute_values = centered_absolute_values(raw_values)
absolute_persistence = lower_star_persistence(absolute_values)
check(
    absolute_values == (0, 4, 3, 1, 2, 3, 7, 4, 1, 0, 3, 3, 4, 1),
    "D7 the centered absolute scalar-debt filtration is frozen",
)
check(
    interval_pairs(absolute_persistence) == Counter({
        (QQ(0), None): 1, (QQ(0), QQ(3)): 1, (QQ(1), QQ(3)): 1,
    }),
    "D8 its full H0 barcode is [0,infinity), [0,3), [1,3)",
)
check(
    absolute_persistence.merge_events == (
        absolute_persistence.merge_events[0],
    )
    and absolute_persistence.merge_events[0].height == 3
    and absolute_persistence.merge_events[0].branches == (0, 1, 2),
    "D9 its merge quotient is a three-branch tree with one height-3 merge",
)
check(
    minimax_connection_threshold(absolute_persistence, 0, 9) == 3
    and shortest_sublevel_path(
        absolute_values, absolute_persistence.edges, 0, 9, 2
    ) is None
    and shortest_sublevel_path(
        absolute_values, absolute_persistence.edges, 0, 9, 3
    ) == (0, 2, 4, 3, 9),
    "D10 the exact scalar-debt minimax barrier is 3 with a certified path",
)

l1_values = coefficient_l1_debt(signature_data.signatures)
l1_persistence = lower_star_persistence(l1_values)
check(
    l1_values == (0, 2, 2, 2, 4, 2, 4, 2, 2, 0, 2, 2, 2, 2),
    "D11 the Work-40 coefficient-l1 filtration is frozen",
)
check(
    interval_pairs(l1_persistence) == Counter({
        (QQ(0), None): 1, (QQ(0), QQ(2)): 1,
    })
    and minimax_connection_threshold(l1_persistence, 0, 9) == 2,
    "D12 its barcode [0,infinity),[0,2) recovers the Work-40 barrier exactly",
)
check(
    all(
        tuple(sorted(edge)) in set(l1_persistence.edges)
        for edge in zip((0, 1, 3, 9), (1, 3, 9))
    )
    and max(l1_values[index] for index in (0, 1, 3, 9)) == 2,
    "D13 the Work-40 balanced path realizes the coefficient-l1 death at 2",
)

tie_values = specialized_values(signature_data.signatures, (2, 3))
tie_persistence = lower_star_persistence(centered_absolute_values(tie_values))
check(
    interval_pairs(tie_persistence) == Counter({
        (QQ(0), None): 1, (QQ(0), QQ(1)): 2,
    }),
    "D14 the (2,3) wall specialization is handled in simultaneous exact batches",
)
total_tie = lower_star_persistence(
    specialized_values(signature_data.signatures, (1, 1))
)
check(
    total_tie.levels == (QQ(4),)
    and interval_pairs(total_tie) == Counter({(QQ(4), None): 1}),
    "D15 the total tie creates no ordering-dependent ephemeral bars",
)
negative_values = specialized_values(signature_data.signatures, (-2, 3))
negative_persistence = lower_star_persistence(
    centered_absolute_values(negative_values)
)
check(
    interval_pairs(negative_persistence) == Counter({
        (QQ(0), None): 1, (QQ(0), QQ(3)): 1, (QQ(2), QQ(5)): 1,
    }),
    "D16 negative labels produce their separately certified exact barcode",
)

near_a = QQ(1) + QQ(1) / 10**30
near_exact = tuple(
    signature_value(signature, near_a, 5)
    for signature in signature_data.signatures
)
near_float = tuple(
    float(signature[0]) + float(signature[1]) * float(near_a)
    + float(signature[2]) * 5.0
    + float(signature[3]) * float(near_a) * 5.0
    for signature in signature_data.signatures
)
check(
    len(set(near_exact)) == 9 and len(set(near_float)) == 4,
    "D17 an exact near-wall order is destroyed by binary floating-point rounding",
    "9 exact levels versus 4 floating levels",
)

section("E. Facet boundaries, Work-53 syzygies, and malformed controls")

resolution = hexagon_defect_resolution()
face_vertex_sets = []
face_edge_sets = []
for column in range(resolution.face_boundaries.ncols()):
    support = [
        row for row in range(resolution.face_boundaries.nrows())
        if resolution.face_boundaries[row, column] != 0
    ]
    face_edge_sets.append(frozenset(support))
    face_vertex_sets.append(frozenset(
        endpoint for row in support for endpoint in resolution.edges[row]
    ))
facet_edge_sets = [
    frozenset(
        edge_index for edge_index, edge in enumerate(resolution.edges)
        if set(edge) <= set(vertices)
    )
    for vertices in secondary.facet_vertices
]
check(
    set(face_vertex_sets) == set(map(frozenset, secondary.facet_vertices)),
    "E1a the nine Work-53 face supports have exactly the GKZ facet vertices",
)
check(
    set(face_edge_sets) == set(facet_edge_sets),
    "E1b the nine Work-53 boundary supports contain exactly the facet edges",
)
kernel_relation = tuple(resolution.face_boundaries.right_kernel_matrix().row(0))
check(
    resolution.face_boundaries.rank() == 8
    and resolution.face_boundaries.right_nullity() == 1
    and kernel_relation == (-1, -1, 1, -1, 1, 1, 1, 1, 1),
    "E2 the facet-boundary syzygies have rank 8 and one primitive relation",
)

absolute_merge_profile = sublevel_cycle_syzygy_profile(
    absolute_values, 3, resolution=resolution
)
check(
    absolute_merge_profile.cycle_rank == 2
    and absolute_merge_profile.distinct_syzygy_rank == 1
    and absolute_merge_profile.minimal_syzygy_rank == 0
    and absolute_merge_profile.integral_coordinates,
    "E3 the scalar-debt merge level has cycle ranks 2 -> 1 -> 0",
    absolute_merge_profile,
)
l1_merge_profile = sublevel_cycle_syzygy_profile(
    l1_values, 2, resolution=resolution
)
check(
    l1_merge_profile.cycle_rank == 4
    and l1_merge_profile.distinct_syzygy_rank == 2
    and l1_merge_profile.minimal_syzygy_rank == 0
    and l1_merge_profile.integral_coordinates,
    "E4 the Work-40 death level has cycle ranks 4 -> 2 -> 0",
    l1_merge_profile,
)
full_profile = sublevel_cycle_syzygy_profile(
    absolute_values, 7, resolution=resolution
)
check(
    full_profile.cycle_rank == 8
    and full_profile.distinct_syzygy_rank == 3
    and full_profile.minimal_syzygy_rank == 0
    and full_profile.integral_coordinates,
    "E5 the final graph recovers the Work-53 ranks 8 -> 3 -> 0",
)

bad_boolean_realization = list(PRIMARY_REALIZATION)
bad_boolean_realization[0] = (False, 0)
check_raises(TypeError, validate_realization, bad_boolean_realization)
check_raises(ValueError, validate_realization,
             ((0, 0), (1, 0), (2, 0), (2, 1), (1, 1), (0, 1)))
# A self-crossing permutation of the primary vertices has one sign for all six
# consecutive local turns, so it specifically exercises the global
# supporting-line part of strict-convexity validation.
check_raises(ValueError, validate_realization, tuple(
    PRIMARY_REALIZATION[index] for index in (0, 1, 3, 5, 2, 4)
))
check_raises(TypeError, signature_value, (1, 1, 1, 1), 2.0, 5)
check_raises(TypeError, signature_value, (1, 1, 1, 1), RR.pi(), 5)
check_raises(TypeError, signature_value, (1, 1, 1, 1), RDF(0.1), 5)
check_raises(TypeError, signature_value, (1, 1, 1, 1), np.float32(0.1), 5)
check_raises(ValueError, potential_equality_walls,
             ((0, 0, 0, 0), (0, 0, 0, 1)))
check_raises(ValueError, monotone_path_fiber_polytope,
             secondary, (1, 1, 1, 1, 1, 1))
check_raises(TypeError, lower_star_persistence, (False, 1), ((0, 1),))
check_raises(ValueError, lower_star_persistence, (0, 1), ((0, 1), (1, 0)))
check_raises(ValueError, gkz_vector, PRIMARY_REALIZATION,
             ((0, 1, 2), (0, 2, 3), (0, 3, 4)))
check(
    True,
    "E6 malformed realizations, walls, projections, filtrations, and faces fail closed",
    "12 negative controls",
)

section("F. Deterministic summary")

print(f"  assertions passed                         : {PASSED}")
print("  secondary polytope f-vector              : (1,14,21,9,1)")
print("  signature image / target slice dims      : 2 / 16")
print("  target slice algebraic/geometric vertices: 576 / 2")
print("  normalized interval fiber polytope       : exact nonagon")
print("  potential walls / open chambers          : 10 / 20")
print("  raw H0 barcode                           : [14,infinity)")
print("  centered scalar-debt barcode             : [0,infinity),[0,3),[1,3)")
print("  coefficient-l1 barcode                   : [0,infinity),[0,2)")
print("  Work-53 facet boundary rank              : 8 with one relation")
print(f"\nALL {PASSED} WORK-55 ASSERTIONS PASSED")
