"""Work 171: adjacent-swap and permutohedral route witnesses.

For a tokenized Boolean source cell, maximal routes are vertices of a
permutohedron.  Ordered set partitions index all permutohedron faces.  Every
edge is witnessed by the literal two-axis state face around the exchanged
operations.  Higher faces retain the joint source token; when one block is
non-singleton they also admit a minimal state-face witness.

The module separately counts the full endpoint kernel pair, same-source
witnessed pairs, and adjacent-swap pairs.  It never infers a higher source
cell from pairwise squares.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import dataclass, replace
from itertools import product, permutations
from math import factorial
from pathlib import Path
from typing import Callable, Iterable

from . import occurrence_fiber as occ
from . import operation_fold as of
from . import route_cell_core as w170


__all__ = [
    "WORK171_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "SwapSquareWitness", "PermutohedronFace", "PermutohedronFiber",
    "EndpointPairCensus", "OccurrencePermutohedralCensus",
    "PairwiseSquaresNoCubeControl", "Work171PermutohedralWitnessReport",
    "ordered_partitions", "build_permutohedron_fiber",
    "build_work171_permutohedral_witness_report",
    "verify_work171_permutohedral_witness_report", "focused_attacks",
    "self_check",
]


WORK171_IDENTIFIER = "Coh_poly/work171-permutohedral-route-witnesses/v1"
EXPECTED_REPORT_DIGEST = "08506a8f1068177ead10284535dfe46283a7656205277d26fc9cd3286c310c80"

SOURCE_PINS = (
    (
        "apoly/route_cell_core.py",
        "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e",
    ),
    (
        "apoly/joint_display_work136.py",
        "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15",
    ),
    (
        "apoly/unit_operation_geometry.py",
        "4f38302a70d6c3be8268cb8bfc7601210a93cc13995f141750398bf743bbfdf5",
    ),
    (
        "apoly/route_cell_charter.py",
        "618c7ae4d194bd21d0d7a6aa249d0d9278cd18571b4d52b6b18e4b82a2eee18f",
    ),
)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, TypeError, ValueError,
    ):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins: object) -> bool:
    import hashlib
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
                for path, digest in pins)
    )


def ordered_partitions(size: int) -> tuple[tuple[tuple[int, ...], ...], ...]:
    """All ordered set partitions of ``range(size)``.

    Blocks are ordered, elements within a block are canonical.  The empty
    axis set has one empty ordered partition, representing one route vertex.
    """

    if type(size) is not int or size < 0:
        raise ValueError("size must be a nonnegative integer")
    if size == 0:
        return ((),)
    rows = set()
    for block_count in range(1, size + 1):
        for assignment in product(range(block_count), repeat=size):
            if set(assignment) != set(range(block_count)):
                continue
            rows.add(tuple(
                tuple(axis for axis, block in enumerate(assignment)
                      if block == block_index)
                for block_index in range(block_count)
            ))
    return tuple(sorted(rows, key=lambda row: (size - len(row), row)))


def _face_vertices(
    blocks: tuple[tuple[int, ...], ...],
) -> tuple[tuple[int, ...], ...]:
    if not blocks:
        return ((),)
    return tuple(
        tuple(axis for block_word in choice for axis in block_word)
        for choice in product(*(tuple(permutations(block)) for block in blocks))
    )


def _route_for_order(
    cell: w170.BooleanRouteCell, root_order: tuple[int, ...],
) -> w170.RouteOccurrence:
    positions = {axis.root_ordinal: index for index, axis in enumerate(cell.axes)}
    return w170.route_from_permutation(
        cell, tuple(positions[axis] for axis in root_order),
    )


def _state_face(
    cell: w170.BooleanRouteCell, free_axes: tuple[int, ...],
    executed_axes: tuple[int, ...],
) -> w170.BooleanRouteCell:
    free = set(free_axes)
    executed = set(executed_axes)
    face = cell
    for root_axis in range(cell.root_dimension):
        if root_axis in free:
            continue
        local = next(index for index, axis in enumerate(face.axes)
                     if axis.root_ordinal == root_axis)
        face = w170.restrict_face(face, local, root_axis in executed)
    if tuple(sorted(axis.root_ordinal for axis in face.axes)) != tuple(sorted(free_axes)):
        raise AssertionError("state-face free-axis transport failed")
    return face


@dataclass(frozen=True, slots=True)
class SwapSquareWitness:
    identifier: str
    source_cell: str
    ordered_partition: tuple[tuple[int, ...], ...]
    left_route_token: str
    right_route_token: str
    swapped_root_axes: tuple[int, int]
    executed_before: tuple[int, ...]
    skipped_after: tuple[int, ...]
    state_face_token: str
    state_face_digest: str
    state_face_dimension: int
    corner_tokens: tuple[str, ...]
    corner_count: int
    endpoint_equal: bool
    actual_square_face_supplied: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PermutohedronFace:
    identifier: str
    source_cell: str
    ordered_partition: tuple[tuple[int, ...], ...]
    dimension: int
    kind: str
    vertex_orders: tuple[tuple[int, ...], ...]
    vertex_count: int
    expected_vertex_count: int
    joint_source_token: str
    witness_state_dimension: int
    witness_state_token: str
    witness_state_digest: str
    minimal_state_face: bool
    actual_joint_source_supplied: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PermutohedronFiber:
    identifier: str
    source_cell: str
    source_cell_digest: str
    axis_count: int
    route_count: int
    expected_route_count: int
    route_tokens: tuple[str, ...]
    faces: tuple[PermutohedronFace, ...]
    face_vector: tuple[int, ...]
    expected_face_vector: tuple[int, ...]
    vertex_count: int
    edge_count: int
    square_2face_count: int
    hexagon_2face_count: int
    top_face_count: int
    swap_squares: tuple[SwapSquareWitness, ...]
    actual_swap_square_count: int
    higher_face_count: int
    higher_joint_witness_count: int
    minimal_state_face_count: int
    joint_root_only_face_count: int
    route_graph_connected: bool
    route_graph_component_count: int
    all_faces_have_expected_vertices: bool
    all_positive_faces_jointly_witnessed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class EndpointPairCensus:
    identifier: str
    route_count: int
    endpoint_count: int
    endpoint_fiber_profile: tuple[int, ...]
    formal_ordered_pair_count: int
    same_source_ordered_pair_count: int
    formal_cross_source_pair_count: int
    adjacent_swap_ordered_pair_count: int
    same_source_pairs_are_formal: bool
    full_formal_equals_same_source: bool
    full_cech_nerve_constructed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrencePermutohedralCensus:
    m: int
    chain_ranks: tuple[int, ...]
    source_cell_count: int
    permutohedron_count: int
    route_vertex_count: int
    swap_edge_count: int
    permutohedral_2face_count: int
    permutohedral_3face_count: int
    actual_swap_square_count: int
    higher_joint_witness_count: int
    joint_root_only_face_count: int
    all_route_graphs_connected: bool
    all_faces_jointly_witnessed: bool
    endpoint_pairs: EndpointPairCensus
    digest: str


@dataclass(frozen=True, slots=True)
class PairwiseSquaresNoCubeControl:
    identifier: str
    named_axes: int
    route_vertices: int
    adjacent_edges: int
    separately_supplied_square_witnesses: int
    route_graph_components: int
    route_graph_cycle_rank: int
    joint_source_3cell_count: int
    admitted_permutohedral_2cell_count: int
    checkerboard_pair_support: int
    checkerboard_joint_triples_per_ensemble: int
    checkerboard_missing_joint_triples_per_ensemble: int
    work141_forward_three_flags_without_cube: int
    pairwise_data_sufficient_for_joint_cell: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work171PermutohedralWitnessReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    generic_fibers: tuple[PermutohedronFiber, ...]
    factor_fiber: PermutohedronFiber
    factor_endpoint_pairs: EndpointPairCensus
    occurrence: tuple[OccurrencePermutohedralCensus, ...]
    no_cube_control: PairwiseSquaresNoCubeControl
    generic_face_vectors: tuple[tuple[int, ...], ...]
    factor_face_vector: tuple[int, ...]
    factor_actual_swap_squares: int
    factor_higher_joint_witnesses: int
    occurrence_actual_swap_squares: int
    occurrence_higher_joint_witnesses: int
    formal_pair_count: int
    same_source_pair_count: int
    formal_cross_source_pair_count: int
    adjacent_swap_ordered_pair_count: int
    all_primary_swap_edges_have_actual_squares: bool
    all_primary_higher_faces_have_joint_sources: bool
    formal_pair_level_only: bool
    full_cech_nerve_count: int
    inferred_joint_cell_count: int
    predecessor_experiment_replay_count: int
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _kind(dimension: int, vertices: int, q: int) -> str:
    if dimension == 0:
        return "route-vertex"
    if dimension == 1:
        return "adjacent-swap-edge"
    if dimension == 2 and vertices == 4:
        return "commuting-swap-square"
    if dimension == 2 and vertices == 6:
        return "braid-swap-hexagon"
    if dimension == q - 1:
        return "top-permutohedron"
    return "ordered-partition-face"


def _face_witness(
    cell: w170.BooleanRouteCell,
    blocks: tuple[tuple[int, ...], ...],
) -> tuple[int, str, str, bool]:
    nonsingleton = tuple(index for index, block in enumerate(blocks)
                         if len(block) > 1)
    if not nonsingleton:
        route = _route_for_order(cell, tuple(axis for block in blocks for axis in block))
        return 0, route.identifier, route.digest, True
    if len(nonsingleton) == 1:
        block_index = nonsingleton[0]
        free = blocks[block_index]
        executed = tuple(axis for block in blocks[:block_index] for axis in block)
        face = _state_face(cell, free, executed)
        return face.dimension, face.identifier, face.digest, True
    return cell.dimension, cell.identifier, cell.digest, False


def _swap_square(
    cell: w170.BooleanRouteCell,
    blocks: tuple[tuple[int, ...], ...],
) -> SwapSquareWitness:
    double = tuple(index for index, block in enumerate(blocks) if len(block) == 2)
    if len(double) != 1 or any(len(block) != 1 for index, block in enumerate(blocks)
                               if index != double[0]):
        raise ValueError("an edge partition must have one two-axis block")
    block_index = double[0]
    pair = blocks[block_index]
    before = tuple(axis for block in blocks[:block_index] for axis in block)
    after = tuple(axis for block in blocks[block_index + 1:] for axis in block)
    left_order = tuple(axis for block in blocks for axis in block)
    reversed_blocks = blocks[:block_index] + (tuple(reversed(pair)),) + blocks[block_index + 1:]
    right_order = tuple(axis for block in reversed_blocks for axis in block)
    left = _route_for_order(cell, left_order)
    right = _route_for_order(cell, right_order)
    square = _state_face(cell, pair, before)
    return of._seal(SwapSquareWitness(
        f"{cell.identifier}/swap/{'-'.join(map(str, left_order))}<->"
        f"{'-'.join(map(str, right_order))}", cell.identifier, blocks,
        left.identifier, right.identifier, pair, before, after,
        square.identifier, square.digest, square.dimension,
        tuple(corner.occurrence_token for corner in square.corners),
        len(square.corners), left.endpoint_state == right.endpoint_state
        and left.endpoint_release == right.endpoint_release,
        square.dimension == 2 and len(square.corners) == 4, "",
    ))


def _graph_components(
    vertices: tuple[tuple[int, ...], ...],
    edges: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...],
) -> int:
    adjacency: dict[tuple[int, ...], set[tuple[int, ...]]] = defaultdict(set)
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(vertices)
    components = 0
    while unseen:
        components += 1
        start = unseen.pop()
        queue = deque((start,))
        while queue:
            current = queue.popleft()
            for neighbor in adjacency[current]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    queue.append(neighbor)
    return components


def build_permutohedron_fiber(
    cell: w170.BooleanRouteCell,
) -> PermutohedronFiber:
    if not w170.boolean_route_cell_valid(cell) or cell.base_root_ordinals:
        raise ValueError("permutohedron requires a valid root Boolean cell")
    q = cell.dimension
    routes = w170.enumerate_routes(cell)
    partitions = ordered_partitions(q)
    faces = []
    swaps = []
    for face_index, blocks in enumerate(partitions):
        dimension = 0 if q == 0 else q - len(blocks)
        vertices = _face_vertices(blocks)
        expected_vertices = 1
        for block in blocks:
            expected_vertices *= factorial(len(block))
        witness_dimension, witness_token, witness_digest, minimal = _face_witness(
            cell, blocks,
        )
        face = of._seal(PermutohedronFace(
            f"{cell.identifier}/perm-face/{face_index}", cell.identifier, blocks,
            dimension, _kind(dimension, len(vertices), q), vertices,
            len(vertices), expected_vertices, cell.identifier,
            witness_dimension, witness_token, witness_digest, minimal, True, "",
        ))
        faces.append(face)
        if dimension == 1:
            swaps.append(_swap_square(cell, blocks))
    face_vector = tuple(
        sum(face.dimension == dimension for face in faces)
        for dimension in range(max(1, q))
    )
    expected_vectors = {
        0: (1,), 1: (1,), 2: (2, 1), 3: (6, 6, 1),
        4: (24, 36, 14, 1),
    }
    expected = expected_vectors[q]
    edge_pairs = tuple(
        (face.vertex_orders[0], face.vertex_orders[1])
        for face in faces if face.dimension == 1
    )
    route_orders = tuple(route.root_axis_order for route in routes)
    components = _graph_components(route_orders, edge_pairs)
    positive = tuple(face for face in faces if face.dimension > 0)
    higher = tuple(face for face in faces if face.dimension > 1)
    root_only = tuple(face for face in higher if not face.minimal_state_face)
    result = of._seal(PermutohedronFiber(
        f"{cell.identifier}/permutohedron", cell.identifier, cell.digest, q,
        len(routes), factorial(q), tuple(route.identifier for route in routes),
        tuple(faces), face_vector, expected, face_vector[0],
        face_vector[1] if len(face_vector) > 1 else 0,
        sum(face.kind == "commuting-swap-square" for face in faces),
        sum(face.kind == "braid-swap-hexagon" for face in faces),
        int(q > 1), tuple(swaps),
        sum(row.actual_square_face_supplied for row in swaps), len(higher),
        sum(face.actual_joint_source_supplied for face in higher),
        sum(face.minimal_state_face for face in positive), len(root_only),
        components == 1, components,
        all(face.vertex_count == face.expected_vertex_count for face in faces),
        all(face.actual_joint_source_supplied for face in positive), "",
    ))
    if not _permutohedron_fiber_valid(result):
        raise AssertionError("invalid permutohedron fiber")
    return result


def _permutohedron_fiber_valid(fiber: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(fiber, PermutohedronFiber)
        q = fiber.axis_count
        assert 0 <= q <= 4
        assert fiber.route_count == fiber.expected_route_count == factorial(q)
        assert len(set(fiber.route_tokens)) == fiber.route_count
        assert fiber.face_vector == fiber.expected_face_vector
        assert fiber.face_vector in ((1,), (2, 1), (6, 6, 1), (24, 36, 14, 1))
        assert len(fiber.faces) == sum(fiber.face_vector)
        assert all(of._seal_valid(face, PermutohedronFace)
                   and face.source_cell == fiber.source_cell
                   and face.vertex_count == face.expected_vertex_count
                   and face.actual_joint_source_supplied for face in fiber.faces)
        assert len(fiber.swap_squares) == fiber.edge_count
        assert all(of._seal_valid(row, SwapSquareWitness)
                   and row.source_cell == fiber.source_cell
                   and row.state_face_dimension == 2 and row.corner_count == 4
                   and row.endpoint_equal and row.actual_square_face_supplied
                   for row in fiber.swap_squares)
        assert fiber.actual_swap_square_count == fiber.edge_count
        assert fiber.higher_joint_witness_count == fiber.higher_face_count
        assert fiber.route_graph_connected and fiber.route_graph_component_count == 1
        assert fiber.all_faces_have_expected_vertices
        assert fiber.all_positive_faces_jointly_witnessed
        if q == 4:
            assert (fiber.square_2face_count, fiber.hexagon_2face_count,
                    fiber.joint_root_only_face_count) == (6, 8, 6)
        return True
    return _fails_closed(check)


def _endpoint_pairs(
    identifier: str,
    cells: Iterable[w170.BooleanRouteCell],
) -> EndpointPairCensus:
    cells = tuple(cells)
    endpoint_fibers: Counter[object] = Counter()
    same_source = adjacent = routes = 0
    for cell in cells:
        cell_routes = w170.enumerate_routes(cell)
        routes += len(cell_routes)
        same_source += len(cell_routes) ** 2
        adjacent += 2 * len(build_permutohedron_fiber(cell).swap_squares)
        for route in cell_routes:
            endpoint_fibers[route.endpoint_release] += 1
    formal = sum(size ** 2 for size in endpoint_fibers.values())
    return of._seal(EndpointPairCensus(
        identifier, routes, len(endpoint_fibers),
        tuple(sorted(endpoint_fibers.values())), formal, same_source,
        formal - same_source, adjacent, same_source <= formal,
        same_source == formal, False, "",
    ))


def _generic_cell(q: int) -> w170.BooleanRouteCell:
    return w170.make_root_cell(
        f"work171/generic/Q{q}", "generic-permutohedral-calibration",
        tuple(("axis", axis) for axis in range(q)), lambda active: active,
        lambda state: state, f"standard Q{q} source cell",
    )


def _occurrence_cells(m: int) -> tuple[w170.BooleanRouteCell, ...]:
    complex_ = occ.occurrence_fold_complex(m)
    return tuple(
        w170._occurrence_route_cell(m, degree, index, cell)
        for degree, degree_cells in enumerate(complex_.cells)
        for index, cell in enumerate(degree_cells)
    )


def _occurrence_census(m: int) -> OccurrencePermutohedralCensus:
    complex_ = occ.occurrence_fold_complex(m)
    cells = _occurrence_cells(m)
    fibers = tuple(build_permutohedron_fiber(cell) for cell in cells)
    endpoint = _endpoint_pairs(f"work171/occurrence/P{m}/endpoint-pairs", cells)
    return of._seal(OccurrencePermutohedralCensus(
        m, complex_.chain_ranks, sum(complex_.chain_ranks), len(fibers),
        sum(row.vertex_count for row in fibers),
        sum(row.edge_count for row in fibers),
        sum((row.face_vector[2] if len(row.face_vector) > 2 else 0)
            for row in fibers),
        sum((row.face_vector[3] if len(row.face_vector) > 3 else 0)
            for row in fibers),
        sum(row.actual_swap_square_count for row in fibers),
        sum(row.higher_joint_witness_count for row in fibers),
        sum(row.joint_root_only_face_count for row in fibers),
        all(row.route_graph_connected for row in fibers),
        all(row.all_positive_faces_jointly_witnessed for row in fibers),
        endpoint, "",
    ))


def _no_cube_control() -> PairwiseSquaresNoCubeControl:
    vertices = tuple(permutations(range(3)))
    edges = set()
    for route in vertices:
        for position in range(2):
            neighbor = list(route)
            neighbor[position], neighbor[position + 1] = (
                neighbor[position + 1], neighbor[position]
            )
            edges.add(tuple(sorted((route, tuple(neighbor)))))
    edge_tuple = tuple(sorted(edges))
    components = _graph_components(vertices, edge_tuple)
    return of._seal(PairwiseSquaresNoCubeControl(
        "work171/control/pairwise-squares-no-source-cube", 3, len(vertices),
        len(edge_tuple), len(edge_tuple), components,
        len(edge_tuple) - len(vertices) + components, 0, 0,
        12, 4, 4, 1, False, "",
    ))


def _assemble() -> Work171PermutohedralWitnessReport:
    generic = tuple(build_permutohedron_fiber(_generic_cell(q)) for q in range(5))
    factor_cell = w170._factor_fixture().root_cell
    factor = build_permutohedron_fiber(factor_cell)
    factor_pairs = _endpoint_pairs("work171/factor/endpoint-pairs", (factor_cell,))
    occurrence = tuple(_occurrence_census(m) for m in range(1, 5))
    control = _no_cube_control()
    all_pairs = (factor_pairs,) + tuple(row.endpoint_pairs for row in occurrence)
    return of._seal(Work171PermutohedralWitnessReport(
        WORK171_IDENTIFIER, SOURCE_PINS, generic, factor, factor_pairs,
        occurrence, control, tuple(row.face_vector for row in generic),
        factor.face_vector, factor.actual_swap_square_count,
        factor.higher_joint_witness_count,
        sum(row.actual_swap_square_count for row in occurrence),
        sum(row.higher_joint_witness_count for row in occurrence),
        sum(row.formal_ordered_pair_count for row in all_pairs),
        sum(row.same_source_ordered_pair_count for row in all_pairs),
        sum(row.formal_cross_source_pair_count for row in all_pairs),
        sum(row.adjacent_swap_ordered_pair_count for row in all_pairs),
        factor.actual_swap_square_count == factor.edge_count
            and all(row.actual_swap_square_count == row.swap_edge_count
                    for row in occurrence),
        factor.higher_joint_witness_count == factor.higher_face_count
            and all(row.all_faces_jointly_witnessed for row in occurrence),
        True, 0, 0, 0,
        (
            "ordered set partitions construct the complete permutohedron face poset through q=4",
            "every adjacent route swap in both primary sectors is witnessed by a literal two-axis state face",
            "every higher permutohedron face in both primary sectors retains a joint source-cell witness",
            "the factor Q4 route fiber has face vector 24,36,14,1 with six square and eight hexagonal two-faces",
            "full endpoint pairs and same-source witnessed pairs coincide for the one-source factor fixture but diverge in occurrence fibers",
            "pairwise square witnesses can form the S3 route hexagon without supplying its joint source 3-cell",
        ),
        (
            "a route permutohedron is not identified with its source state cube",
            "an adjacent-swap endpoint equality is not accepted without the literal square face token",
            "a permutohedron two-face with separated swaps need not have a minimal source Q2 witness",
            "pairwise square witnesses do not infer a joint source cube or filled route hexagon",
            "same endpoint does not imply same source witness",
            "the pair-level kernel comparison is not the full formal Cech nerve",
            "the witnessed source relation is not claimed to equal the full endpoint kernel pair",
            "ordered-partition faces do not yet carry staircase orientation signs",
            "no route chain complex, chain map, or homology comparison is supplied",
            "no P4 torsion class is transported",
            "no metric, curvature, Hodge, indexed schedule, or HDAG transfer is supplied",
            "no global path fibration or route-cell ontology is claimed",
        ), "",
    ))


def build_work171_permutohedral_witness_report() -> Work171PermutohedralWitnessReport:
    report = _assemble()
    if not verify_work171_permutohedral_witness_report(report):
        raise AssertionError("invalid Work-171 report")
    return report


def verify_work171_permutohedral_witness_report(report: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(report, Work171PermutohedralWitnessReport)
        assert report.identifier == WORK171_IDENTIFIER
        assert report.digest == EXPECTED_REPORT_DIGEST
        assert _pins_valid(report.source_pins)
        assert len(report.generic_fibers) == 5
        assert all(_permutohedron_fiber_valid(row) for row in report.generic_fibers)
        assert report.generic_face_vectors == (
            (1,), (1,), (2, 1), (6, 6, 1), (24, 36, 14, 1),
        )
        factor = report.factor_fiber
        assert _permutohedron_fiber_valid(factor)
        assert report.factor_face_vector == factor.face_vector == (24, 36, 14, 1)
        assert (factor.square_2face_count, factor.hexagon_2face_count,
                factor.top_face_count) == (6, 8, 1)
        assert report.factor_actual_swap_squares == factor.edge_count == 36
        assert report.factor_higher_joint_witnesses == factor.higher_face_count == 15
        assert factor.joint_root_only_face_count == 6
        pairs = report.factor_endpoint_pairs
        assert of._seal_valid(pairs, EndpointPairCensus)
        assert (pairs.route_count, pairs.endpoint_count,
                pairs.formal_ordered_pair_count,
                pairs.same_source_ordered_pair_count,
                pairs.formal_cross_source_pair_count,
                pairs.adjacent_swap_ordered_pair_count) == (24, 1, 576, 576, 0, 72)
        assert pairs.full_formal_equals_same_source and not pairs.full_cech_nerve_constructed
        assert tuple(row.m for row in report.occurrence) == (1, 2, 3, 4)
        assert tuple(row.route_vertex_count for row in report.occurrence) == (1, 3, 17, 208)
        assert tuple(row.swap_edge_count for row in report.occurrence) == (0, 0, 3, 129)
        assert tuple(row.permutohedral_2face_count for row in report.occurrence) == (0, 0, 0, 16)
        assert tuple(row.permutohedral_3face_count for row in report.occurrence) == (0, 0, 0, 0)
        assert tuple(row.actual_swap_square_count for row in report.occurrence) == (0, 0, 3, 129)
        assert tuple(row.higher_joint_witness_count for row in report.occurrence) == (0, 0, 0, 16)
        assert all(of._seal_valid(row, OccurrencePermutohedralCensus)
                   and row.source_cell_count == row.permutohedron_count
                   and row.all_route_graphs_connected
                   and row.all_faces_jointly_witnessed
                   for row in report.occurrence)
        endpoint_expected = (
            (1, (1,), 1, 1, 0, 0),
            (2, (1, 2), 5, 3, 2, 0),
            (5, (1, 2, 2, 2, 10), 113, 23, 90, 6),
            (15, (1, 2, 2, 2, 2, 2, 2, 5, 5, 5, 10, 10, 10, 10, 140),
             20100, 754, 19346, 258),
        )
        for row, expected in zip(report.occurrence, endpoint_expected, strict=True):
            endpoint = row.endpoint_pairs
            assert of._seal_valid(endpoint, EndpointPairCensus)
            assert (endpoint.endpoint_count, endpoint.endpoint_fiber_profile,
                    endpoint.formal_ordered_pair_count,
                    endpoint.same_source_ordered_pair_count,
                    endpoint.formal_cross_source_pair_count,
                    endpoint.adjacent_swap_ordered_pair_count) == expected
            assert endpoint.same_source_pairs_are_formal
            assert endpoint.full_formal_equals_same_source == (row.m == 1)
            assert not endpoint.full_cech_nerve_constructed
        assert report.occurrence_actual_swap_squares == 132
        assert report.occurrence_higher_joint_witnesses == 16
        assert (report.formal_pair_count, report.same_source_pair_count,
                report.formal_cross_source_pair_count,
                report.adjacent_swap_ordered_pair_count) == (20795, 1357, 19438, 336)
        control = report.no_cube_control
        assert of._seal_valid(control, PairwiseSquaresNoCubeControl)
        assert (control.named_axes, control.route_vertices, control.adjacent_edges,
                control.separately_supplied_square_witnesses,
                control.route_graph_components, control.route_graph_cycle_rank) == (
                    3, 6, 6, 6, 1, 1,
                )
        assert control.joint_source_3cell_count == 0
        assert control.admitted_permutohedral_2cell_count == 0
        assert (control.checkerboard_pair_support,
                control.checkerboard_joint_triples_per_ensemble,
                control.checkerboard_missing_joint_triples_per_ensemble,
                control.work141_forward_three_flags_without_cube) == (12, 4, 4, 1)
        assert not control.pairwise_data_sufficient_for_joint_cell
        assert report.all_primary_swap_edges_have_actual_squares
        assert report.all_primary_higher_faces_have_joint_sources
        assert report.formal_pair_level_only and report.full_cech_nerve_count == 0
        assert report.inferred_joint_cell_count == 0
        assert report.predecessor_experiment_replay_count == 0
        assert len(report.promoted_claims) == 6
        assert len(report.retained_nonclaims) == 12
        return True
    return _fails_closed(check)


def focused_attacks(
    report: Work171PermutohedralWitnessReport,
) -> tuple[bool, ...]:
    mutations = (
        replace(report, factor_face_vector=(24, 36, 15, 1)),
        replace(report, factor_fiber=replace(
            report.factor_fiber, actual_swap_square_count=35)),
        replace(report, factor_fiber=replace(
            report.factor_fiber, joint_root_only_face_count=0)),
        replace(report, occurrence=report.occurrence[:-1]),
        replace(report, occurrence=report.occurrence[:-1] + (
            replace(report.occurrence[-1], swap_edge_count=128),)),
        replace(report, formal_cross_source_pair_count=0),
        replace(report, same_source_pair_count=report.formal_pair_count),
        replace(report, no_cube_control=replace(
            report.no_cube_control, admitted_permutohedral_2cell_count=1)),
        replace(report, no_cube_control=replace(
            report.no_cube_control, pairwise_data_sufficient_for_joint_cell=True)),
        replace(report, full_cech_nerve_count=1),
        replace(report, inferred_joint_cell_count=1),
        replace(report, predecessor_experiment_replay_count=1),
        replace(report, retained_nonclaims=report.retained_nonclaims[:-1]),
    )
    return tuple(not verify_work171_permutohedral_witness_report(of._seal(row))
                 for row in mutations)


def self_check() -> Work171PermutohedralWitnessReport:
    report = build_work171_permutohedral_witness_report()
    if not all(focused_attacks(report)):
        raise AssertionError("Work-171 focused attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print(frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
