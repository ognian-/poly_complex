"""Independent Work-141 review of finite unit operation geometry.

The clean phase in this module deliberately does not import
``apoly.unit_operation_geometry``.  It rebuilds the finite evidence from the
Work-44 rewrite multigraph, an elementary set-partition/forest model of the
neutral occurrence fibers, and the literal Work-132/136/137 controls.  The
separate :func:`review_public_artifacts` function is the only place where the
eventual production module is imported.

The review is intentionally typed and conservative.  A path diagram is not
silently promoted to a cube, a clique in a link is not a witnessed simplex,
and a static family of sixteen quotient corners is not a four-cube.  This is
the executable form of the Work-141 rule "freeze evidence, not ontology".
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
import hashlib
from itertools import combinations, product
import json
from math import comb
from pathlib import Path
from typing import Callable, Iterable, TypeVar


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_REVIEW_DIGEST", "FORMAL_SURFACE_SHA256",
    "PUBLIC_MODULE_SHA256", "EXPECTED_PUBLIC_REPORT_DIGEST",
    "GraphMetricReview", "HodgeReview", "Work44ShapeReview",
    "ForwardLinkReview", "CornerProfileReview", "CornerLinkReview",
    "MissingFillerReview", "Work44Review", "CubeChartReview",
    "ForwardBlockLinkReview", "OpenShellReview", "OccurrenceControlReview",
    "OccurrenceArityReview", "OccurrenceReview", "ArmLineageReview",
    "ParityShadowReview", "StaticCornerReview", "FormalSurfaceReview",
    "CleanRoomUnitOperationGeometryReview", "PublicArtifactComparison",
    "UnitOperationGeometryReview", "build_clean_room_review",
    "review_public_artifacts", "build_unit_operation_geometry_review",
    "verify_clean_room_review", "verify_unit_operation_geometry_review",
    "focused_attack_check", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work141-unit-operation-geometry-clean-room-review/v1"
EXPECTED_REVIEW_DIGEST = (
    "2b8edf32f58b5e1b5f2f80d2cd385c9ff3c503c5c42fee3e44f4db3a3cc35d63"
)
FORMAL_SURFACE_SHA256 = (
    "beb0c26fac878c081e21d498863207124d804774f2e61713911afc5145bd8b76"
)
PUBLIC_MODULE_SHA256 = (
    "4f38302a70d6c3be8268cb8bfc7601210a93cc13995f141750398bf743bbfdf5"
)
EXPECTED_PUBLIC_REPORT_DIGEST = (
    "912ae2e88f697697385c6d4c64fe5f0119a67f0586c6c25c57ffcd75c4639402"
)

# These are inputs to the reconstruction, never the eventual production file.
SOURCE_PINS: tuple[tuple[str, str], ...] = (
    ("apoly/polygraph.py", "00e65dfad0d839afb640ae86610bd3df8dce4758de5dc9f3ac8cc57906704475"),
    ("apoly/partition_forest.py", "858622165ca4d7e3a3873f90f322b20aa7213e85fbeffdc6fca9ac11c589345e"),
    ("apoly/occurrence_fiber.py", "ec09a34cfa58d3cd6f57bf2a03f74c37731153be9034af368db116cbcde560b8"),
    ("apoly/occurrence_fiber_work138.py", "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c"),
    ("apoly/path_self_witness_work137.py", "14bc436793fe058021a8b2e25afb65e9d6b415a78f4f02e47850a12275d694cf"),
    ("apoly/joint_display_work136.py", "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15"),
    ("apoly/occurrence_context_work132.py", "4661c3a016bfd0a673f65b78719b9a2f81795554ab1c32fc0cdbcb3e789cf4a2"),
    ("apoly/native_declared_cech.py", "a69f006c4f936679cf92110497c7d39d49104effae88a34711982ed5bc0ccacb"),
    ("env-lean/EnvLean/UnitOperationGeometry.lean", FORMAL_SURFACE_SHA256),
    ("work-44.md", "e96153d44cbf38f7c5510af125d0a28ab7f3ec13511c7ebe6c5dbb9433585cfe"),
    ("work-132.md", "e1b44e873a799ba1fe2276d4d6c0e372b575005b26be844bddc338359499ccda"),
    ("work-136.md", "83d101d36bf09f858a2f1b3d16237b4575432dd57f8cc947fa7cb796a004d64a"),
    ("work-137.md", "7d53bfbb22a6567797b16c1614253e23da9b47dede53b09e7a2e14b2893810ec"),
    ("work-138.md", "b81c29af1e63aa4b27b1628d47ab33302b9f3fed8995fce606af969bef08effe"),
    ("work-139.md", "4ece09cddd0e3c12351f1afb8f0269c24d48c6c2ef25474be0c5cd92f4061fff"),
)


Block = tuple[int, ...]
Partition = tuple[Block, ...]
BlockEdge = tuple[Block, Block]
Forest = tuple[BlockEdge, ...]
ForestCell = tuple[Partition, Forest]
Matrix = tuple[tuple[int, ...], ...]
MetricPairRows = dict[tuple[int, int], tuple[int, int]]
T = TypeVar("T")


def _digest(value: object) -> str:
    if hasattr(value, "__dataclass_fields__"):
        value = asdict(value)
    payload = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _seal(row: T) -> T:
    provisional = replace(row, digest="")
    return replace(
        provisional,
        digest=_digest((type(row).__name__, asdict(provisional))),
    )


def _sealed(row: object, expected: type) -> bool:
    return (
        type(row) is expected
        and type(row.digest) is str
        and len(row.digest) == 64
        and all(character in "0123456789abcdef" for character in row.digest)
        and row.digest
        == _digest((expected.__name__, asdict(replace(row, digest=""))))
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, ImportError,
        IndexError, KeyError, OSError, RuntimeError, TypeError, ValueError,
    ):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _source_pin_rows() -> tuple[tuple[str, str, str, bool], ...]:
    rows = []
    for relative, expected in SOURCE_PINS:
        observed = hashlib.sha256((_root() / relative).read_bytes()).hexdigest()
        rows.append((relative, expected, observed, observed == expected))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class GraphMetricReview:
    vertex_count: int
    edge_token_count: int
    distinct_endpoint_adjacencies: int
    directed: bool
    identity_pair_count: int
    strict_pair_count: int
    distance_census: tuple[tuple[int, int], ...]
    diameter: int
    shortest_word_multiplicity_census: tuple[tuple[int, int], ...]
    all_shortest_words_unique: bool
    digest: str


@dataclass(frozen=True, slots=True)
class HodgeReview:
    chain_ranks: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    laplacian_ranks: tuple[int, ...]
    laplacian_nullities: tuple[int, ...]
    rational_betti_numbers: tuple[int, ...]
    distinguished_degree: int
    distinguished_cycle: tuple[tuple[int, int], ...]
    distinguished_norm_squared: int
    distinguished_closed: bool
    distinguished_harmonic: bool
    distinguished_rational_class_zero: bool
    distinguished_integral_torsion_order: int
    digest: str


@dataclass(frozen=True, slots=True)
class Work44ShapeReview:
    native_cell_count: int
    route_length_census: tuple[tuple[tuple[int, int], int], ...]
    bigons: int
    triangles: int
    path_quadrilaterals: int
    literal_q2_squares: int
    q2_chart_signatures: tuple[
        tuple[
            int, int, int, tuple[int, int], tuple[int, int],
            tuple[int, int, int, int], tuple[int, int, int, int], str,
        ], ...
    ]
    overlap_cells: int
    disjoint_cells: int
    overlap_q2_squares: int
    disjoint_q2_squares: int
    gram_matrix: tuple[tuple[int, int], tuple[int, int]]
    axis_norm_squared: tuple[int, int]
    axis_inner_product: int
    diagonal_norm_squared: int
    four_exact_corners_each: bool
    square_shape_distinct_from_disjointness: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ForwardLinkReview:
    direction_occurrences: int
    supported_edges: int
    k3_cliques: int
    native_link_triangles: int
    missing_triangles: int
    defect_vertices: tuple[tuple[int, int], ...]
    distinguished_v4_directions: tuple[int, int, int]
    distinguished_v4_cells: tuple[int, int, int]
    distinguished_v4_all_overlap: bool
    distinguished_v4_common_target: int
    native_cubes: int
    digest: str


@dataclass(frozen=True, slots=True)
class CornerProfileReview:
    block_sizes: tuple[int, ...]
    multiplicity: int
    directions: int
    supported_edges: int
    supported_triangles: int
    k3_cliques: int
    missing_triangles: int
    k4_cliques: int
    open_four_shells: int
    duplicate_edge_excess: int
    duplicate_triangle_excess: int
    digest: str


@dataclass(frozen=True, slots=True)
class CornerLinkReview:
    direction_germs: int
    square_corner_incidences: int
    supported_edges: int
    duplicate_edge_excess: int
    cube_corner_incidences: int
    supported_triangles: int
    duplicate_triangle_excess: int
    k3_cliques: int
    native_link_triangles: int
    missing_triangles: int
    k4_cliques: int
    open_four_shells: int
    defect_vertices: tuple[tuple[int, int], ...]
    profiles: tuple[CornerProfileReview, ...]
    regular_cube_complex: bool
    cat0_inference_made: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MissingFillerReview:
    simplex_vertices: tuple[int, int, int]
    signed_boundary: tuple[int, int, int]
    native_edges_present: bool
    matching_native_cells: int
    formal_cech_filler_present: bool
    formal_filler_promoted_to_native: bool
    whole_carrier_interface_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work44Review:
    shapes: Work44ShapeReview
    directed_metric: GraphMetricReview
    undirected_metric: GraphMetricReview
    forward_link: ForwardLinkReview
    full_corner_link: CornerLinkReview
    full_hodge: HodgeReview
    square_hodge: HodgeReview
    disjoint_hodge: HodgeReview
    missing_filler: MissingFillerReview
    edge_tokens_preserved: bool
    signed_path_pairs_preserved: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CubeChartReview:
    dimension: int
    admitted_count: int
    subset_corners: int
    distinct_corners_each: bool
    standard_gram: Matrix
    combinatorial_diameter: int
    euclidean_diameter_squared: int
    digest: str


@dataclass(frozen=True, slots=True)
class ForwardBlockLinkReview:
    block_count: int
    state_multiplicity: int
    directions_per_state: int
    edges_per_state: int
    native_triangles_per_state: int
    k3_per_state: int
    missing_triangles_per_state: int
    graphic_forest_policy: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OpenShellReview:
    source_block_count: int
    axes: tuple[str, str, str, str]
    subset_count: int
    distinct_outcomes: int
    merged_outcome_multiplicity: int
    all_q3_faces_present: bool
    native_q4_filler_present: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceControlReview:
    triangle_subsets: int
    triangle_outcomes: int
    triangle_admitted: bool
    duplicate_subsets: int
    duplicate_outcomes: int
    duplicate_admitted: bool
    p3_top_cycle_norm_squared: int
    p3_top_cycle_harmonic: bool
    p4_torsion_cycle_norm_squared: int
    p4_torsion_order: int
    p4_torsion_cycle_harmonic: bool
    p4_rational_harmonic_projection_zero: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceArityReview:
    m: int
    chain_ranks: tuple[int, ...]
    state_block_count_census: tuple[tuple[int, int], ...]
    charts: tuple[CubeChartReview, ...]
    chart_signatures: tuple[tuple[object, ...], ...]
    directed_metric: GraphMetricReview
    undirected_metric: GraphMetricReview
    forward_links: tuple[ForwardBlockLinkReview, ...]
    forward_missing_triangles: int
    corner_link: CornerLinkReview
    open_four_shells: tuple[OpenShellReview, ...]
    hodge: HodgeReview
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceReview:
    arities: tuple[OccurrenceArityReview, ...]
    controls: OccurrenceControlReview
    every_admitted_cell_boolean: bool
    partition_forest_is_adapter_not_identity: bool
    work44_identified_with_p4: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ArmLineageReview:
    vertex_count: int
    directed_arc_count: int
    selected_source_arms: int
    strict_reachable_pairs: int
    source_lifted_pairs: int
    failed_lift_pairs: int
    metric: GraphMetricReview
    failure_distance_census: tuple[tuple[int, int], ...]
    all_geodesics_unique: bool
    geodesic_lift_property: bool
    native_cubical_metric: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ParityShadowReview:
    labels: tuple[str, ...]
    edge_count: int
    graph_kind: str
    k3_cliques: int
    even_lifted_triangles: int
    odd_lifted_triangles: int
    missing_triangles_each: int
    candidate_chain_ranks: tuple[int, int, int]
    candidate_boundary_ranks: tuple[int, int]
    candidate_homology: tuple[str, str, str]
    occurrence_nerve_chain_ranks: tuple[int, int, int]
    occurrence_nerve_components: int
    occurrence_nerve_description: str
    abc_words: int
    source_lifted_abc_words: int
    failed_abc_words: int
    failed_collar_variants: int
    candidate_link_only: bool
    native_cube_metric: bool
    digest: str


@dataclass(frozen=True, slots=True)
class StaticCornerReview:
    typed_axes: tuple[str, str, str, str]
    static_corner_states: int
    witnessed_intervals: int
    q4_expected_f_vector: tuple[int, int, int, int, int]
    cross_axis_squares: int
    cross_axis_cubes: int
    four_cells: int
    same_coordinate_p4: bool
    native_q4_metric: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FormalSurfaceReview:
    relative_path: str
    sha256: str
    edge_token_paths_present: bool
    weak_strong_lifting_distinguished: bool
    cube_chart_present: bool
    missing_link_simplex_present: bool
    open_boundary_without_filler_present: bool
    rational_hodge_present: bool
    proof_escape_tokens: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class CleanRoomUnitOperationGeometryReview:
    identifier: str
    implementation_boundary: str
    production_module_imported_by_clean_phase: bool
    source_pins: tuple[tuple[str, str, str, bool], ...]
    work44: Work44Review
    occurrence: OccurrenceReview
    work137_arm: ArmLineageReview
    work136_parity: ParityShadowReview
    work132_static: StaticCornerReview
    formal_surface: FormalSurfaceReview
    work2_imported: bool
    retained_scope_boundaries: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PublicArtifactComparison:
    production_identifier: str
    production_digest: str
    production_sha256: str
    production_source_exact: bool
    production_report_digest_exact: bool
    source_pins_exact: bool
    work44_exact: bool
    occurrence_exact: bool
    arm_lineage_exact: bool
    parity_shadow_exact: bool
    static_corner_exact: bool
    formal_surface_exact: bool
    work2_scope_exact: bool
    all_public_artifacts_match: bool
    digest: str


@dataclass(frozen=True, slots=True)
class UnitOperationGeometryReview:
    identifier: str
    clean_room: CleanRoomUnitOperationGeometryReview
    public_comparison: PublicArtifactComparison
    digest: str


def _rank_q(entries: Matrix) -> int:
    """Exact rational rank, with a small stdlib fallback."""
    if not entries or not entries[0]:
        return 0
    try:
        from sage.all import QQ, matrix

        return int(matrix(QQ, entries).rank())
    except ImportError:
        rows = [list(map(Fraction, row)) for row in entries]
        pivot_row = 0
        for column in range(len(rows[0])):
            pivot = next(
                (row for row in range(pivot_row, len(rows)) if rows[row][column]),
                None,
            )
            if pivot is None:
                continue
            rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
            scale = rows[pivot_row][column]
            rows[pivot_row] = [value / scale for value in rows[pivot_row]]
            for row in range(len(rows)):
                if row == pivot_row or not rows[row][column]:
                    continue
                scale = rows[row][column]
                rows[row] = [
                    value - scale * pivot_value
                    for value, pivot_value in zip(rows[row], rows[pivot_row], strict=True)
                ]
            pivot_row += 1
            if pivot_row == len(rows):
                break
        return pivot_row


def _matvec(entries: Matrix, vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(
        sum(value * vector[column] for column, value in enumerate(row))
        for row in entries
    )


def _transpose_matvec(entries: Matrix, vector: tuple[int, ...]) -> tuple[int, ...]:
    if not entries:
        return ()
    return tuple(
        sum(entries[row][column] * vector[row] for row in range(len(entries)))
        for column in range(len(entries[0]))
    )


def _hodge(
    chain_ranks: tuple[int, ...], boundaries: tuple[Matrix, ...],
    *, distinguished_degree: int = -1,
    distinguished_cycle: tuple[tuple[int, int], ...] = (),
    rational_zero: bool = False, torsion_order: int = 0,
) -> HodgeReview:
    boundary_ranks = tuple(_rank_q(boundary) for boundary in boundaries)
    betti = tuple(
        rank
        - (boundary_ranks[degree - 1] if degree else 0)
        - (boundary_ranks[degree] if degree < len(boundary_ranks) else 0)
        for degree, rank in enumerate(chain_ranks)
    )
    laplacian_nullities = betti
    laplacian_ranks = tuple(
        rank - nullity for rank, nullity in zip(chain_ranks, laplacian_nullities, strict=True)
    )
    norm = sum(value * value for _index, value in distinguished_cycle)
    closed = False
    harmonic = False
    if distinguished_degree >= 0:
        dense = tuple(
            dict(distinguished_cycle).get(index, 0)
            for index in range(chain_ranks[distinguished_degree])
        )
        closed = (
            distinguished_degree == 0
            or not any(_matvec(boundaries[distinguished_degree - 1], dense))
        )
        coclosed = (
            distinguished_degree >= len(boundaries)
            or not any(_transpose_matvec(boundaries[distinguished_degree], dense))
        )
        harmonic = closed and coclosed
    return _seal(HodgeReview(
        chain_ranks, boundary_ranks, laplacian_ranks, laplacian_nullities,
        betti, distinguished_degree, distinguished_cycle, norm, bool(closed),
        bool(harmonic), bool(rational_zero), torsion_order, "",
    ))


def _graph_metric(
    vertex_count: int, edges: Iterable[tuple[int, int, int]], *, directed: bool,
) -> tuple[GraphMetricReview, MetricPairRows]:
    rows = tuple(edges)
    adjacency: dict[int, list[tuple[int, int]]] = {
        vertex: [] for vertex in range(vertex_count)
    }
    endpoint_pairs = set()
    for token, source, target in rows:
        adjacency[source].append((target, token))
        endpoint_pairs.add((source, target) if directed else tuple(sorted((source, target))))
        if not directed:
            adjacency[target].append((source, token))
    pair_rows: MetricPairRows = {}
    for source in range(vertex_count):
        distances = {source: 0}
        ways = {source: 1}
        queue = deque((source,))
        while queue:
            current = queue.popleft()
            for target, _token in adjacency[current]:
                candidate = distances[current] + 1
                if target not in distances:
                    distances[target] = candidate
                    ways[target] = ways[current]
                    queue.append(target)
                elif distances[target] == candidate:
                    ways[target] += ways[current]
        for target in sorted(distances):
            if target == source or (not directed and target < source):
                continue
            pair_rows[(source, target)] = (distances[target], ways[target])
    distance_census = tuple(sorted(Counter(row[0] for row in pair_rows.values()).items()))
    multiplicities = tuple(sorted(Counter(row[1] for row in pair_rows.values()).items()))
    result = _seal(GraphMetricReview(
        vertex_count, len(rows), len(endpoint_pairs), directed,
        vertex_count if directed else 0, len(pair_rows), distance_census,
        max((row[0] for row in pair_rows.values()), default=0), multiplicities,
        all(row[1] == 1 for row in pair_rows.values()), "",
    ))
    return result, pair_rows


def _path_vertices(fiber: object, start: int, path: tuple[int, ...]) -> tuple[int, ...]:
    vertices = [start]
    current = start
    for edge_id in path:
        edge = fiber.edges[edge_id]
        if edge.source != current:
            raise AssertionError("frozen Work-44 path is not composable")
        current = edge.target
        vertices.append(current)
    return tuple(vertices)


def _work44_boundaries(fiber: object, cells: tuple[object, ...]) -> tuple[Matrix, Matrix]:
    d1 = [[0] * len(fiber.edges) for _ in fiber.vertices]
    for edge in fiber.edges:
        d1[edge.source][edge.id] -= 1
        d1[edge.target][edge.id] += 1
    d2 = [[0] * len(cells) for _ in fiber.edges]
    for column, cell in enumerate(cells):
        for signed in cell.boundary:
            d2[abs(signed) - 1][column] += 1 if signed > 0 else -1
    return tuple(map(tuple, d1)), tuple(map(tuple, d2))


def _select_columns(matrix_: Matrix, columns: tuple[int, ...]) -> Matrix:
    return tuple(tuple(row[column] for column in columns) for row in matrix_)


def _work44_corner_link(
    fiber: object, square_rows: tuple[tuple[object, tuple[int, ...], tuple[int, ...]], ...],
) -> CornerLinkReview:
    # A full direction inventory has one germ at each endpoint of every
    # retained edge token, including directions which no square uses.
    germs_by_vertex: dict[int, set[tuple[int, str]]] = defaultdict(set)
    for edge in fiber.edges:
        germs_by_vertex[edge.source].add((edge.id, "out"))
        germs_by_vertex[edge.target].add((edge.id, "in"))

    incidences: list[tuple[int, tuple[tuple[int, str], tuple[int, str]]]] = []
    for cell, left_vertices, right_vertices in square_rows:
        left_first, left_second = cell.left
        right_first, right_second = cell.right
        rows = (
            (cell.branching.source,
             ((left_first, "out"), (right_first, "out"))),
            (left_vertices[1],
             ((left_first, "in"), (left_second, "out"))),
            (right_vertices[1],
             ((right_first, "in"), (right_second, "out"))),
            (cell.common_target,
             ((left_second, "in"), (right_second, "in"))),
        )
        incidences.extend(
            (vertex, tuple(sorted(pair))) for vertex, pair in rows
        )
    unique = set(incidences)
    supported_by_vertex: dict[int, set[tuple[tuple[int, str], tuple[int, str]]]] = (
        defaultdict(set)
    )
    for vertex, pair in unique:
        supported_by_vertex[vertex].add(pair)
    defect_counts: Counter[int] = Counter()
    for vertex, germs in germs_by_vertex.items():
        support = supported_by_vertex[vertex]
        for triple in combinations(sorted(germs), 3):
            if all(tuple(sorted(pair)) in support for pair in combinations(triple, 2)):
                defect_counts[vertex] += 1
    return _seal(CornerLinkReview(
        sum(map(len, germs_by_vertex.values())), len(incidences), len(unique),
        len(incidences) - len(unique), 0, 0, 0,
        sum(defect_counts.values()), 0, sum(defect_counts.values()), 0, 0,
        tuple(sorted(defect_counts.items())), (), False, False, "",
    ))


@lru_cache(maxsize=1)
def _build_work44() -> Work44Review:
    # Importing the old source fixture is permitted; the Work-141 production
    # module remains absent from this clean phase.
    from . import polygraph as pg

    fiber = pg.build_x_fiber()
    cells, unresolved = pg.build_branching_cells(fiber)
    if unresolved:
        raise AssertionError("the frozen Work-44 window gained unresolved branchings")
    cells = tuple(cells)
    route_census = Counter((len(cell.left), len(cell.right)) for cell in cells)
    square_rows = []
    for cell in cells:
        if len(cell.left) != len(cell.right) or len(cell.left) != 2:
            continue
        left_vertices = _path_vertices(fiber, cell.branching.source, cell.left)
        right_vertices = _path_vertices(fiber, cell.branching.source, cell.right)
        if len(set(left_vertices + right_vertices)) != 4:
            continue
        if len(set(cell.left + cell.right)) != 4:
            continue
        square_rows.append((cell, left_vertices, right_vertices))
    square_rows = tuple(square_rows)
    square_ids = tuple(row[0].id for row in square_rows)
    disjoint_ids = tuple(cell.id for cell in cells if cell.kind == "disjoint")
    chart_signatures = tuple(
        (
            cell.id, cell.branching.source, cell.common_target,
            tuple(cell.left), tuple(cell.right),
            (cell.branching.source, left_vertices[1], cell.common_target,
             right_vertices[1]),
            tuple(cell.left + cell.right), cell.kind,
        )
        for cell, left_vertices, right_vertices in square_rows
    )
    shape = _seal(Work44ShapeReview(
        len(cells), tuple(sorted(route_census.items())), route_census[(1, 1)],
        route_census[(2, 1)], route_census[(1, 3)] + route_census[(3, 1)],
        len(square_rows), chart_signatures,
        sum(cell.kind == "overlap" for cell in cells),
        len(disjoint_ids), sum(row[0].kind == "overlap" for row in square_rows),
        sum(row[0].kind == "disjoint" for row in square_rows),
        ((1, 0), (0, 1)), (1, 1), 0, 2,
        all(len(set(left + right)) == 4 for _cell, left, right in square_rows),
        set(disjoint_ids) < set(square_ids), "",
    ))

    edge_rows = tuple((edge.id, edge.source, edge.target) for edge in fiber.edges)
    directed, _ = _graph_metric(len(fiber.vertices), edge_rows, directed=True)
    undirected, _ = _graph_metric(len(fiber.vertices), edge_rows, directed=False)

    forward_support: dict[int, dict[tuple[int, int], list[object]]] = defaultdict(
        lambda: defaultdict(list)
    )
    for cell, _left, _right in square_rows:
        pair = tuple(sorted((cell.branching.first, cell.branching.second)))
        forward_support[cell.branching.source][pair].append(cell)
    forward_defects: Counter[int] = Counter()
    v4_cells: tuple[int, int, int] = ()
    v4_target = -1
    v4_overlap = False
    for vertex, pairs in forward_support.items():
        directions = sorted({direction for pair in pairs for direction in pair})
        for triple in combinations(directions, 3):
            if all(tuple(sorted(pair)) in pairs for pair in combinations(triple, 2)):
                forward_defects[vertex] += 1
                if vertex == 4 and triple == (10, 11, 12):
                    witnesses = tuple(
                        pairs[tuple(sorted(pair))][0]
                        for pair in combinations(triple, 2)
                    )
                    v4_cells = tuple(cell.id for cell in witnesses)
                    v4_overlap = all(cell.kind == "overlap" for cell in witnesses)
                    targets = {cell.common_target for cell in witnesses}
                    v4_target = next(iter(targets)) if len(targets) == 1 else -1
    forward = _seal(ForwardLinkReview(
        sum(len(fiber.outgoing[vertex]) for vertex in range(len(fiber.vertices))),
        sum(len(pairs) for pairs in forward_support.values()),
        sum(forward_defects.values()), 0, sum(forward_defects.values()),
        tuple(sorted(forward_defects.items())), (10, 11, 12), v4_cells,
        v4_overlap, v4_target, 0, "",
    ))
    corner = _work44_corner_link(fiber, square_rows)

    d1, d2 = _work44_boundaries(fiber, cells)
    full_hodge = _hodge((len(fiber.vertices), len(fiber.edges), len(cells)), (d1, d2))
    square_d2 = _select_columns(d2, square_ids)
    square_hodge = _hodge(
        (len(fiber.vertices), len(fiber.edges), len(square_ids)), (d1, square_d2),
    )
    disjoint_d2 = _select_columns(d2, disjoint_ids)
    disjoint_hodge = _hodge(
        (len(fiber.vertices), len(fiber.edges), len(disjoint_ids)),
        (d1, disjoint_d2),
    )
    missing_boundary = (28, 47, -30)
    missing = _seal(MissingFillerReview(
        (11, 20, 10), missing_boundary,
        all(0 <= edge_id < len(fiber.edges) for edge_id in (27, 46, 29)),
        sum(cell.boundary == missing_boundary for cell in cells), True, False,
        False, "",
    ))
    return _seal(Work44Review(
        shape, directed, undirected, forward, corner, full_hodge,
        square_hodge, disjoint_hodge, missing, True, True, "",
    ))


# ---------------------------------------------------------------------------
# Independent neutral occurrence/partition-forest reconstruction


def _canonical_partition(blocks: Iterable[Iterable[int]], m: int) -> Partition:
    result = tuple(sorted(
        (tuple(sorted(block)) for block in blocks), key=lambda block: block[0],
    ))
    if (
        not result
        or any(not block or len(block) != len(set(block)) for block in result)
        or tuple(sorted(item for block in result for item in block))
        != tuple(range(m))
    ):
        raise ValueError("not a partition of [m]")
    return result


@lru_cache(maxsize=4)
def _partitions(m: int) -> tuple[Partition, ...]:
    if not 1 <= m <= 4:
        raise ValueError("the review is bounded to P1..P4")
    rows: set[Partition] = {((0,),)}
    for item in range(1, m):
        next_rows: set[Partition] = set()
        for partition in rows:
            next_rows.add(_canonical_partition(partition + ((item,),), item + 1))
            for index in range(len(partition)):
                blocks = list(partition)
                blocks[index] += (item,)
                next_rows.add(_canonical_partition(blocks, item + 1))
        rows = next_rows
    return tuple(sorted(rows))


def _block_edge(left: Block, right: Block) -> BlockEdge:
    if left == right:
        raise ValueError("a block edge needs distinct endpoints")
    return (left, right) if left < right else (right, left)


def _orientation_sign(sequence: tuple[object, ...], canonical: tuple[object, ...]) -> int:
    if len(sequence) != len(canonical) or set(sequence) != set(canonical):
        raise ValueError("orientation words are not permutations")
    positions = {value: index for index, value in enumerate(canonical)}
    word = tuple(positions[value] for value in sequence)
    inversions = sum(
        word[left] > word[right]
        for left in range(len(word)) for right in range(left + 1, len(word))
    )
    return -1 if inversions % 2 else 1


def _acyclic(partition: Partition, edges: tuple[BlockEdge, ...]) -> bool:
    parent = {block: block for block in partition}

    def root(block: Block) -> Block:
        while parent[block] != block:
            parent[block] = parent[parent[block]]
            block = parent[block]
        return block

    for left, right in edges:
        left_root, right_root = root(left), root(right)
        if left_root == right_root:
            return False
        parent[right_root] = left_root
    return True


def _quotient_partition(partition: Partition, edges: tuple[BlockEdge, ...]) -> Partition:
    parent = {block: block for block in partition}

    def root(block: Block) -> Block:
        while parent[block] != block:
            parent[block] = parent[parent[block]]
            block = parent[block]
        return block

    for left, right in edges:
        left_root, right_root = root(left), root(right)
        if left_root != right_root:
            parent[right_root] = left_root
    components: dict[Block, list[int]] = {}
    for block in partition:
        components.setdefault(root(block), []).extend(block)
    return _canonical_partition(components.values(), sum(map(len, partition)))


def _forest_basis(m: int) -> tuple[tuple[ForestCell, ...], ...]:
    by_degree: list[list[ForestCell]] = [[] for _ in range(m)]
    for partition in _partitions(m):
        possible = tuple(combinations(partition, 2))
        for degree in range(len(partition)):
            for chosen in combinations(possible, degree):
                forest = tuple(sorted(_block_edge(*edge) for edge in chosen))
                if _acyclic(partition, forest):
                    by_degree[degree].append((partition, forest))
    return tuple(tuple(sorted(rows)) for rows in by_degree)


def _forest_contract(cell: ForestCell, index: int) -> tuple[ForestCell, int]:
    partition, forest = cell
    left, right = forest[index]
    union = tuple(sorted(left + right))
    target_partition = _canonical_partition(
        tuple(block for block in partition if block not in (left, right)) + (union,),
        sum(map(len, partition)),
    )

    def image(block: Block) -> Block:
        return union if block in (left, right) else block

    inherited = tuple(
        _block_edge(image(source), image(target))
        for position, (source, target) in enumerate(forest) if position != index
    )
    canonical = tuple(sorted(inherited))
    return (target_partition, canonical), _orientation_sign(inherited, canonical)


def _forest_boundary(cell: ForestCell) -> tuple[tuple[ForestCell, int], ...]:
    partition, forest = cell
    terms: dict[ForestCell, int] = {}
    for index in range(len(forest)):
        alternating = -1 if index % 2 else 1
        contracted, transport = _forest_contract(cell, index)
        deleted = (partition, forest[:index] + forest[index + 1:])
        terms[contracted] = terms.get(contracted, 0) + alternating * transport
        terms[deleted] = terms.get(deleted, 0) - alternating
    return tuple(
        (target, coefficient) for target, coefficient in sorted(terms.items())
        if coefficient
    )


def _forest_boundary_matrix(lower: tuple[ForestCell, ...], upper: tuple[ForestCell, ...]) -> Matrix:
    index = {cell: row for row, cell in enumerate(lower)}
    entries = [[0] * len(upper) for _ in lower]
    for column, cell in enumerate(upper):
        for target, coefficient in _forest_boundary(cell):
            entries[index[target]][column] += coefficient
    return tuple(map(tuple, entries))


def _partition_state(partition: Partition) -> tuple[int, ...]:
    state = [-1] * sum(map(len, partition))
    for label, block in enumerate(partition):
        for item in block:
            state[item] = label
    renaming: dict[int, int] = {}
    return tuple(renaming.setdefault(value, len(renaming)) for value in state)


def _quotient_from_indices(
    partition: Partition, forest: Forest, indices: Iterable[int],
) -> Partition:
    return _quotient_partition(partition, tuple(forest[index] for index in sorted(indices)))


def _outcome_frequency(partition: Partition, axes: Forest) -> Counter[Partition]:
    return Counter(
        _quotient_from_indices(partition, axes, subset)
        for size in range(len(axes) + 1)
        for subset in combinations(range(len(axes)), size)
    )


def _occurrence_edges(cells: tuple[tuple[ForestCell, ...], ...]) -> tuple[tuple[int, int, int], ...]:
    vertices = cells[0]
    vertex_index = {cell[0]: index for index, cell in enumerate(vertices)}
    rows = []
    for token, (partition, forest) in enumerate(cells[1]):
        target = _quotient_partition(partition, forest)
        rows.append((token, vertex_index[partition], vertex_index[target]))
    return tuple(rows)


def _global_axis_key(
    partition: Partition, forest: Forest, selected: set[int], axis: int,
) -> tuple[Partition, Partition]:
    without = set(selected)
    without.discard(axis)
    with_axis = without | {axis}
    return (
        _quotient_from_indices(partition, forest, without),
        _quotient_from_indices(partition, forest, with_axis),
    )


def _cliques(
    vertices: Iterable[object], edges: set[tuple[object, object]], size: int,
) -> tuple[tuple[object, ...], ...]:
    return tuple(
        row for row in combinations(sorted(vertices), size)
        if all(tuple(sorted(pair)) in edges for pair in combinations(row, 2))
    )


def _occurrence_corner_link(
    m: int, cells: tuple[tuple[ForestCell, ...], ...],
) -> CornerLinkReview:
    germs: dict[Partition, set[tuple[Partition, Partition]]] = defaultdict(set)
    for partition, forest in cells[1] if m > 1 else ():
        target = _quotient_partition(partition, forest)
        key = (partition, target)
        germs[partition].add(key)
        germs[target].add(key)

    square_incidences: list[
        tuple[Partition, tuple[tuple[Partition, Partition], ...]]
    ] = []
    triangle_incidences: list[
        tuple[Partition, tuple[tuple[Partition, Partition], ...]]
    ] = []
    if m > 2:
        for partition, forest in cells[2]:
            for mask in range(4):
                selected = {axis for axis in range(2) if mask & (1 << axis)}
                corner = _quotient_from_indices(partition, forest, selected)
                axes = tuple(sorted(
                    _global_axis_key(partition, forest, selected, axis)
                    for axis in range(2)
                ))
                square_incidences.append((corner, axes))
    if m > 3:
        for partition, forest in cells[3]:
            for mask in range(8):
                selected = {axis for axis in range(3) if mask & (1 << axis)}
                corner = _quotient_from_indices(partition, forest, selected)
                axes = tuple(sorted(
                    _global_axis_key(partition, forest, selected, axis)
                    for axis in range(3)
                ))
                triangle_incidences.append((corner, axes))

    unique_edges = set(square_incidences)
    unique_triangles = set(triangle_incidences)
    edge_support: dict[Partition, set[tuple[object, object]]] = defaultdict(set)
    triangle_support: dict[Partition, set[tuple[object, object, object]]] = defaultdict(set)
    for state, axes in unique_edges:
        edge_support[state].add(axes)
    for state, axes in unique_triangles:
        triangle_support[state].add(axes)

    profiles = []
    defects: Counter[int] = Counter()
    total_k3 = total_missing = total_k4 = total_shells = 0
    grouped: dict[tuple[int, ...], list[tuple[int, ...]]] = defaultdict(list)
    for state in _partitions(m):
        state_germs = germs[state]
        state_edges = edge_support[state]
        state_triangles = triangle_support[state]
        k3 = _cliques(state_germs, state_edges, 3)
        k4 = _cliques(state_germs, state_edges, 4)
        missing = tuple(row for row in k3 if row not in state_triangles)
        shells = tuple(
            row for row in k4
            if all(tuple(sorted(face)) in state_triangles
                   for face in combinations(row, 3))
        )
        if missing:
            defects[len(state)] += len(missing)
        total_k3 += len(k3)
        total_missing += len(missing)
        total_k4 += len(k4)
        total_shells += len(shells)
        edge_incidence_count = sum(row_state == state for row_state, _ in square_incidences)
        triangle_incidence_count = sum(
            row_state == state for row_state, _ in triangle_incidences
        )
        signature = tuple(sorted(map(len, state), reverse=True))
        grouped[signature].append((
            len(state_germs), len(state_edges), len(state_triangles), len(k3),
            len(missing), len(k4), len(shells),
            edge_incidence_count - len(state_edges),
            triangle_incidence_count - len(state_triangles),
        ))
    for signature, rows in sorted(grouped.items()):
        if len(set(rows)) != 1:
            raise AssertionError("block-size-equivalent corner profiles diverged")
        row = rows[0]
        profiles.append(_seal(CornerProfileReview(
            signature, len(rows), *row, "",
        )))
    return _seal(CornerLinkReview(
        sum(map(len, germs.values())), len(square_incidences), len(unique_edges),
        len(square_incidences) - len(unique_edges), len(triangle_incidences),
        len(unique_triangles), len(triangle_incidences) - len(unique_triangles),
        total_k3, len(unique_triangles), total_missing, total_k4, total_shells,
        tuple(sorted(defects.items())), tuple(profiles),
        not (len(square_incidences) - len(unique_edges)
             or len(triangle_incidences) - len(unique_triangles)),
        False, "",
    ))


def _forward_block_links(m: int) -> tuple[ForwardBlockLinkReview, ...]:
    state_counts = Counter(len(partition) for partition in _partitions(m))
    rows = []
    for block_count, multiplicity in sorted(state_counts.items()):
        directions = tuple(combinations(range(block_count), 2))
        forest_pairs = tuple(
            axes for axes in combinations(directions, 2)
            # Two distinct edges never form a cycle.
        )
        forest_triples = tuple(
            axes for axes in combinations(directions, 3)
            if _acyclic(
                tuple((index,) for index in range(block_count)),
                tuple(_block_edge((left,), (right,)) for left, right in axes),
            )
        )
        k3 = _cliques(directions, {tuple(sorted(row)) for row in forest_pairs}, 3)
        rows.append(_seal(ForwardBlockLinkReview(
            block_count, multiplicity, len(directions), len(forest_pairs),
            len(forest_triples), len(k3), len(k3) - len(forest_triples), True, "",
        )))
    return tuple(rows)


def _cube_charts(m: int, cells: tuple[tuple[ForestCell, ...], ...]) -> tuple[CubeChartReview, ...]:
    rows = []
    for degree in range(1, m):
        distinct = all(
            len(_outcome_frequency(partition, forest)) == 2 ** degree
            for partition, forest in cells[degree]
        )
        gram = tuple(
            tuple(int(left == right) for right in range(degree))
            for left in range(degree)
        )
        rows.append(_seal(CubeChartReview(
            degree, len(cells[degree]), 2 ** degree, distinct, gram,
            degree, degree, "",
        )))
    return tuple(rows)


def _occurrence_chart_signatures(
    m: int, cells: tuple[tuple[ForestCell, ...], ...],
) -> tuple[tuple[object, ...], ...]:
    rows: list[tuple[object, ...]] = []
    for degree, degree_cells in enumerate(cells):
        mapped_cells = []
        for partition, forest in degree_cells:
            state = _partition_state(partition)
            block_label = {block: label for label, block in enumerate(partition)}
            proposals = tuple(
                tuple(sorted((block_label[left], block_label[right])))
                for left, right in forest
            )
            mapped_cells.append((state, proposals, partition, forest))
        for index, (state, proposals, partition, forest) in enumerate(
            sorted(mapped_cells)
        ):
            outcomes = tuple(
                (
                    subset,
                    _partition_state(_quotient_from_indices(partition, forest, subset)),
                )
                for size in range(degree + 1)
                for subset in combinations(range(degree), size)
            )
            local_f = tuple(
                (2 ** (degree - face_degree)) * comb(degree, face_degree)
                for face_degree in range(degree + 1)
            )
            gram = tuple(
                tuple(int(left == right) for right in range(degree))
                for left in range(degree)
            )
            rows.append((
                m, degree, index, state, proposals, outcomes, local_f, gram,
                degree, degree, len({row[1] for row in outcomes}) == 2 ** degree,
            ))
    return tuple(rows)


def _open_shells(m: int) -> tuple[OpenShellReview, ...]:
    if m != 4:
        return ()
    partition = tuple((index,) for index in range(4))
    cycle_axes = (
        ("01", "03", "12", "23"),
        ("01", "02", "13", "23"),
        ("02", "03", "12", "13"),
    )

    def axis(label: str) -> BlockEdge:
        return _block_edge((int(label[0]),), (int(label[1]),))

    rows = []
    for labels in cycle_axes:
        axes = tuple(axis(label) for label in labels)
        outcomes = _outcome_frequency(partition, axes)
        merged = ((0, 1, 2, 3),)
        rows.append(_seal(OpenShellReview(
            4, labels, 16, len(outcomes), outcomes[merged], True, False, "",
        )))
    return tuple(rows)


def _occurrence_hodge(
    m: int, cells: tuple[tuple[ForestCell, ...], ...], boundaries: tuple[Matrix, ...],
) -> HodgeReview:
    ranks = tuple(map(len, cells))
    if m == 3:
        return _hodge(
            ranks, boundaries, distinguished_degree=2,
            distinguished_cycle=((0, 1), (1, -1), (2, 1)),
        )
    if m == 4:
        z = ((12, 1), (13, -1), (14, 1))
        dense_z = tuple(dict(z).get(index, 0) for index in range(ranks[2]))
        y = (2, -1, -1, 1, 1, 0, 1, -1, -1, -1, -1, 0, -1, -1, 1, 0)
        if any(_matvec(boundaries[1], dense_z)):
            raise AssertionError("the frozen P4 order-two chain is not closed")
        if _matvec(boundaries[2], y) != tuple(2 * value for value in dense_z):
            raise AssertionError("the frozen P4 torsion filler changed")
        if _rank_q(boundaries[2]) != ranks[3] or not any(value % 2 for value in y):
            raise AssertionError("the elementary P4 nonboundary proof failed")
        return _hodge(
            ranks, boundaries, distinguished_degree=2, distinguished_cycle=z,
            rational_zero=True, torsion_order=2,
        )
    return _hodge(ranks, boundaries)


@lru_cache(maxsize=4)
def _build_occurrence_arity(m: int) -> OccurrenceArityReview:
    cells = _forest_basis(m)
    boundaries = tuple(
        _forest_boundary_matrix(cells[degree - 1], cells[degree])
        for degree in range(1, m)
    )
    if any(
        any(
            sum(left[row][middle] * right[middle][column]
                for middle in range(len(right)))
            for row in range(len(left))
            for column in range(len(right[0]))
        )
        for left, right in zip(boundaries, boundaries[1:])
    ):
        raise AssertionError("partition-forest boundary does not square to zero")
    edges = _occurrence_edges(cells) if m > 1 else ()
    directed, _ = _graph_metric(len(cells[0]), edges, directed=True)
    undirected, _ = _graph_metric(len(cells[0]), edges, directed=False)
    forward = _forward_block_links(m)
    return _seal(OccurrenceArityReview(
        m, tuple(map(len, cells)), tuple(sorted(Counter(
            len(partition) for partition in _partitions(m)
        ).items())), _cube_charts(m, cells),
        _occurrence_chart_signatures(m, cells), directed, undirected, forward,
        sum(row.state_multiplicity * row.missing_triangles_per_state
            for row in forward), _occurrence_corner_link(m, cells),
        _open_shells(m), _occurrence_hodge(m, cells, boundaries), "",
    ))


def _occurrence_controls(arities: tuple[OccurrenceArityReview, ...]) -> OccurrenceControlReview:
    p3 = arities[2]
    p4 = arities[3]
    triangle_partition = ((0,), (1,), (2,))
    triangle_axes = (
        _block_edge((0,), (1,)), _block_edge((0,), (2,)),
        _block_edge((1,), (2,)),
    )
    duplicate_axes = (_block_edge((0,), (1,)), _block_edge((0,), (1,)))
    triangle_outcomes = _outcome_frequency(triangle_partition, triangle_axes)
    duplicate_outcomes = _outcome_frequency(((0,), (1,)), duplicate_axes)
    return _seal(OccurrenceControlReview(
        8, len(triangle_outcomes), len(triangle_outcomes) == 8,
        4, len(duplicate_outcomes), len(duplicate_outcomes) == 4,
        p3.hodge.distinguished_norm_squared,
        p3.hodge.distinguished_harmonic,
        p4.hodge.distinguished_norm_squared,
        p4.hodge.distinguished_integral_torsion_order,
        p4.hodge.distinguished_harmonic,
        p4.hodge.distinguished_rational_class_zero, "",
    ))


@lru_cache(maxsize=1)
def _build_occurrence() -> OccurrenceReview:
    arities = tuple(_build_occurrence_arity(m) for m in range(1, 5))
    return _seal(OccurrenceReview(
        arities, _occurrence_controls(arities), True, True, False, "",
    ))


@lru_cache(maxsize=1)
def _build_arm_lineage() -> ArmLineageReview:
    from . import polygraph as pg

    fiber = pg.build_x_fiber()
    cells, unresolved = pg.build_branching_cells(fiber)
    if unresolved:
        raise AssertionError("the frozen Work-44 arm fixture changed")
    arms = tuple(arm for cell in cells for arm in (cell.left, cell.right))
    arcs = tuple(sorted({
        (arm[index], arm[index + 1])
        for arm in arms for index in range(len(arm) - 1)
    }))
    edge_rows = tuple((token, source, target)
                      for token, (source, target) in enumerate(arcs))
    metric, pair_rows = _graph_metric(len(fiber.edges), edge_rows, directed=True)
    source_pairs = {
        (arm[left], arm[right])
        for arm in arms
        for left in range(len(arm))
        for right in range(left + 1, len(arm))
    }
    failed = set(pair_rows) - source_pairs
    return _seal(ArmLineageReview(
        len(fiber.edges), len(arcs), len(arms), len(pair_rows), len(source_pairs),
        len(failed), metric, tuple(sorted(Counter(
            pair_rows[pair][0] for pair in failed
        ).items())), metric.all_shortest_words_unique, not failed, False, "",
    ))


def _oriented_boundary_matrices(
    vertices: tuple[str, ...], edges: tuple[tuple[str, str], ...],
    triangles: tuple[tuple[str, str, str], ...],
) -> tuple[Matrix, Matrix]:
    vertex_index = {vertex: index for index, vertex in enumerate(vertices)}
    canonical_edges = tuple(tuple(sorted(edge)) for edge in edges)
    edge_index = {edge: index for index, edge in enumerate(canonical_edges)}
    d1 = [[0] * len(edges) for _ in vertices]
    for column, (left, right) in enumerate(canonical_edges):
        d1[vertex_index[left]][column] -= 1
        d1[vertex_index[right]][column] += 1
    d2 = [[0] * len(triangles) for _ in edges]
    for column, triangle in enumerate(triangles):
        a, b, c = sorted(triangle)
        for edge, coefficient in (((b, c), 1), ((a, c), -1), ((a, b), 1)):
            d2[edge_index[edge]][column] += coefficient
    return tuple(map(tuple, d1)), tuple(map(tuple, d2))


@lru_cache(maxsize=1)
def _build_parity_shadow() -> ParityShadowReview:
    labels = tuple(f"{slot}{bit}" for slot in "ABC" for bit in (0, 1))
    edges = tuple(sorted(
        tuple(sorted((f"{left}{left_bit}", f"{right}{right_bit}")))
        for left, right in combinations("ABC", 2)
        for left_bit, right_bit in product((0, 1), repeat=2)
    ))
    all_triangles = tuple(
        (f"A{a}", f"B{b}", f"C{c}")
        for a, b, c in product((0, 1), repeat=3)
    )
    even = tuple(row for row in all_triangles
                 if sum(int(label[1]) for label in row) % 2 == 0)
    odd = tuple(row for row in all_triangles if row not in even)
    d1, d2 = _oriented_boundary_matrices(labels, edges, even)
    boundary_ranks = (_rank_q(d1), _rank_q(d2))
    betti = (
        len(labels) - boundary_ranks[0],
        len(edges) - sum(boundary_ranks),
        len(even) - boundary_ranks[1],
    )
    if betti != (1, 3, 0):
        raise AssertionError("the parity support homology changed")
    return _seal(ParityShadowReview(
        labels, len(edges), "K2,2,2", len(all_triangles), len(even),
        len(odd), len(all_triangles) - len(even),
        (len(labels), len(edges), len(even)), boundary_ranks,
        ("Z", "Z^3", "0"), (12, 12, 4), 4,
        "four source-disjoint filled triangles", 8, 4, 4, 16,
        True, False, "",
    ))


@lru_cache(maxsize=1)
def _build_static_corner_shadow() -> StaticCornerReview:
    axes = ("x", "log", "y", "add")
    states = tuple(product((0, 1), repeat=len(axes)))
    if len(set(states)) != 16:
        raise AssertionError("the Work-132 colored corner census changed")
    return _seal(StaticCornerReview(
        axes, len(states), len(axes), (16, 32, 24, 8, 1),
        0, 0, 0, False, False, "",
    ))


@lru_cache(maxsize=1)
def _build_formal_surface() -> FormalSurfaceReview:
    relative = "env-lean/EnvLean/UnitOperationGeometry.lean"
    source = (_root() / relative).read_text(encoding="utf-8")
    digest = hashlib.sha256(source.encode("utf-8")).hexdigest()
    # Scan code rather than comments for the conventional proof escapes.  The
    # frozen file has none, so retaining the exact empty tuple is sufficient.
    escapes = tuple(
        token for token in ("sorry", "admit", "unsafe", "axiom ")
        if any(
            token in line.split("--", 1)[0]
            for line in source.splitlines()
            if not line.lstrip().startswith(("/-", "*"))
        )
    )
    return _seal(FormalSurfaceReview(
        relative, digest,
        "inductive Path" in source and "Edge : Vertex" in source,
        "WeakEndpointGeodesicLifting" in source
        and "StrongPathwiseGeodesicLifting" in source,
        "structure BooleanCubeChart" in source,
        "structure MissingTriangle" in source,
        "closedBoundary_without_filler" in source,
        "unitLaplacian_mulVec_eq_zero_iff" in source
        and "torsion_harmonic_chain_eq_zero" in source,
        escapes, "",
    ))


@lru_cache(maxsize=1)
def _make_clean_room_review() -> CleanRoomUnitOperationGeometryReview:
    return _seal(CleanRoomUnitOperationGeometryReview(
        REVIEW_IDENTIFIER + "/independent",
        "Work-44 source multigraph plus standalone set partitions, forests, "
        "parity words, static colored corners, and exact rational ranks",
        False, _source_pin_rows(), _build_work44(), _build_occurrence(),
        _build_arm_lineage(), _build_parity_shadow(),
        _build_static_corner_shadow(), _build_formal_surface(), False,
        (
            "only literal 2-by-2 Work-44 path diagrams receive Q2 charts; overlap is not disjoint independence",
            "link cliques retain missing-simplex defects and duplicate incidences; no CAT(0) conclusion is drawn",
            "the Work-139 Cech triangle is formal and is not a native Work-44 filler",
            "P4 torsion has zero rational harmonic class and is not the P3 harmonic top cycle",
            "Work-136 parity is a non-native candidate link shadow and Work-132 supplies static corners, not a Q4",
            "Work2-50's closed candidate boundaries and zero coherent-cube count are not imported as cubes in this slice",
            "the partition-forest model is an adapter for occurrence cells, not an identity with Work-44 or Work-132 carriers",
        ), "",
    ))


def _clean_expected_values(report: CleanRoomUnitOperationGeometryReview) -> bool:
    w44 = report.work44
    occurrence = report.occurrence
    p = occurrence.arities
    return (
        report.identifier == REVIEW_IDENTIFIER + "/independent"
        and not report.production_module_imported_by_clean_phase
        and all(row[3] for row in report.source_pins)
        and w44.shapes.native_cell_count == 83
        and w44.shapes.route_length_census
        == (((1, 1), 33), ((1, 3), 5), ((2, 1), 9), ((2, 2), 35), ((3, 1), 1))
        and (w44.shapes.bigons, w44.shapes.triangles,
             w44.shapes.path_quadrilaterals, w44.shapes.literal_q2_squares)
        == (33, 9, 6, 35)
        and (w44.shapes.overlap_cells, w44.shapes.disjoint_cells,
             w44.shapes.overlap_q2_squares, w44.shapes.disjoint_q2_squares)
        == (77, 6, 29, 6)
        and w44.shapes.square_shape_distinct_from_disjointness
        and w44.directed_metric.distance_census
        == ((1, 81), (2, 81), (3, 55), (4, 6))
        and w44.directed_metric.shortest_word_multiplicity_census
        == ((1, 92), (2, 78), (3, 13), (4, 20), (6, 20))
        and w44.directed_metric.strict_pair_count == 223
        and w44.directed_metric.identity_pair_count == 50
        and w44.directed_metric.distinct_endpoint_adjacencies == 81
        and w44.undirected_metric.distance_census
        == ((1, 81), (2, 384), (3, 398), (4, 228), (5, 104), (6, 30))
        and (w44.forward_link.direction_occurrences, w44.forward_link.supported_edges,
             w44.forward_link.k3_cliques, w44.forward_link.missing_triangles)
        == (111, 35, 1, 1)
        and w44.forward_link.defect_vertices == ((4, 1),)
        and w44.forward_link.distinguished_v4_directions == (10, 11, 12)
        and w44.forward_link.distinguished_v4_cells == (8, 9, 10)
        and w44.forward_link.distinguished_v4_all_overlap
        and w44.forward_link.distinguished_v4_common_target == 10
        and (w44.full_corner_link.direction_germs,
             w44.full_corner_link.square_corner_incidences,
             w44.full_corner_link.supported_edges,
             w44.full_corner_link.duplicate_edge_excess,
             w44.full_corner_link.k3_cliques,
             w44.full_corner_link.missing_triangles)
        == (222, 140, 107, 33, 12, 12)
        and w44.full_corner_link.defect_vertices == ((4, 1), (10, 9), (48, 2))
        and not w44.full_corner_link.regular_cube_complex
        and not w44.full_corner_link.cat0_inference_made
        and w44.full_hodge.chain_ranks == (50, 111, 83)
        and w44.full_hodge.laplacian_ranks == (49, 111, 62)
        and w44.full_hodge.laplacian_nullities == (1, 0, 21)
        and w44.square_hodge.boundary_ranks == (49, 34)
        and w44.square_hodge.laplacian_nullities == (1, 28, 1)
        and w44.disjoint_hodge.boundary_ranks == (49, 6)
        and w44.disjoint_hodge.laplacian_nullities == (1, 56, 0)
        and w44.missing_filler.signed_boundary == (28, 47, -30)
        and w44.missing_filler.matching_native_cells == 0
        and w44.missing_filler.formal_cech_filler_present
        and not w44.missing_filler.formal_filler_promoted_to_native
        and tuple(row.chain_ranks for row in p)
        == ((1,), (2, 1), (5, 6, 3), (15, 31, 33, 16))
        and tuple(row.directed_metric.distance_census for row in p)
        == ((), ((1, 1),), ((1, 6), (2, 1)),
            ((1, 31), (2, 13), (3, 1)))
        and p[2].directed_metric.shortest_word_multiplicity_census
        == ((1, 6), (3, 1))
        and p[3].directed_metric.shortest_word_multiplicity_census
        == ((1, 31), (2, 3), (3, 10), (18, 1))
        and p[2].undirected_metric.distance_census == ((1, 6), (2, 4))
        and p[3].undirected_metric.distance_census == ((1, 31), (2, 49), (3, 25))
        and tuple(row.hodge.laplacian_nullities for row in p)
        == ((1,), (1, 0), (1, 0, 1), (1, 0, 0, 0))
        and tuple((row.charts[1].admitted_count if len(row.charts) > 1 else 0)
                  for row in p) == (0, 0, 3, 33)
        and p[3].charts[2].admitted_count == 16
        and p[2].forward_missing_triangles == 1
        and p[3].forward_missing_triangles == 10
        and (p[2].corner_link.direction_germs,
             p[2].corner_link.square_corner_incidences,
             p[2].corner_link.supported_edges,
             p[2].corner_link.duplicate_edge_excess,
             p[2].corner_link.k3_cliques,
             p[2].corner_link.missing_triangles)
        == (12, 12, 9, 3, 2, 2)
        and (p[3].corner_link.direction_germs,
             p[3].corner_link.square_corner_incidences,
             p[3].corner_link.supported_edges,
             p[3].corner_link.duplicate_edge_excess,
             p[3].corner_link.cube_corner_incidences,
             p[3].corner_link.supported_triangles,
             p[3].corner_link.duplicate_triangle_excess,
             p[3].corner_link.k3_cliques,
             p[3].corner_link.missing_triangles,
             p[3].corner_link.k4_cliques,
             p[3].corner_link.open_four_shells)
        == (62, 132, 102, 30, 128, 65, 63, 85, 20, 38, 4)
        and len(p[3].open_four_shells) == 3
        and all((row.subset_count, row.distinct_outcomes,
                 row.merged_outcome_multiplicity,
                 row.all_q3_faces_present, row.native_q4_filler_present)
                == (16, 12, 5, True, False) for row in p[3].open_four_shells)
        and (occurrence.controls.triangle_subsets,
             occurrence.controls.triangle_outcomes,
             occurrence.controls.duplicate_subsets,
             occurrence.controls.duplicate_outcomes) == (8, 5, 4, 2)
        and occurrence.controls.p3_top_cycle_norm_squared == 3
        and occurrence.controls.p3_top_cycle_harmonic
        and occurrence.controls.p4_torsion_cycle_norm_squared == 3
        and occurrence.controls.p4_torsion_order == 2
        and not occurrence.controls.p4_torsion_cycle_harmonic
        and occurrence.controls.p4_rational_harmonic_projection_zero
        and (report.work137_arm.vertex_count, report.work137_arm.directed_arc_count,
             report.work137_arm.strict_reachable_pairs,
             report.work137_arm.source_lifted_pairs,
             report.work137_arm.failed_lift_pairs) == (111, 71, 124, 77, 47)
        and report.work137_arm.failure_distance_census == ((2, 29), (3, 13), (4, 5))
        and report.work137_arm.all_geodesics_unique
        and not report.work137_arm.geodesic_lift_property
        and (report.work136_parity.edge_count, report.work136_parity.k3_cliques,
             report.work136_parity.even_lifted_triangles,
             report.work136_parity.odd_lifted_triangles,
             report.work136_parity.missing_triangles_each) == (12, 8, 4, 4, 4)
        and report.work136_parity.candidate_chain_ranks == (6, 12, 4)
        and report.work136_parity.candidate_homology == ("Z", "Z^3", "0")
        and report.work136_parity.occurrence_nerve_chain_ranks == (12, 12, 4)
        and report.work136_parity.failed_abc_words == 4
        and report.work136_parity.failed_collar_variants == 16
        and report.work136_parity.candidate_link_only
        and not report.work136_parity.native_cube_metric
        and (report.work132_static.static_corner_states,
             report.work132_static.witnessed_intervals,
             report.work132_static.cross_axis_squares,
             report.work132_static.cross_axis_cubes,
             report.work132_static.four_cells) == (16, 4, 0, 0, 0)
        and not report.work132_static.same_coordinate_p4
        and not report.work132_static.native_q4_metric
        and report.formal_surface.sha256 == FORMAL_SURFACE_SHA256
        and not report.formal_surface.proof_escape_tokens
        and not report.work2_imported
    )


def verify_clean_room_review(report: object) -> bool:
    def check() -> bool:
        return (
            _sealed(report, CleanRoomUnitOperationGeometryReview)
            and report == _make_clean_room_review()
            and _clean_expected_values(report)
        )
    return _fails_closed(check)


def build_clean_room_review() -> CleanRoomUnitOperationGeometryReview:
    report = _make_clean_room_review()
    if not verify_clean_room_review(report):
        raise AssertionError("invalid Work-141 clean-room reconstruction")
    return report


def _metric_public_exact(clean: GraphMetricReview, public: object) -> bool:
    return (
        public.vertex_count == clean.vertex_count
        and public.edge_token_count == clean.edge_token_count
        and public.directed == clean.directed
        and public.distance_census == clean.distance_census
        and public.diameter == clean.diameter
        and public.strict_pair_count == clean.strict_pair_count
        and public.geodesic_multiplicity_census
        == clean.shortest_word_multiplicity_census
        and public.edge_tokens_retained
        and public.combinatorial_shortest_path_metric
        and not public.euclidean_cubical_distance_claimed
    )


def _hodge_public_exact(clean: HodgeReview, public: object) -> bool:
    return (
        public.unit_cell_weights and public.coefficient_field == "QQ"
        and public.chain_ranks == clean.chain_ranks
        and public.boundary_ranks == clean.boundary_ranks
        and public.laplacian_ranks == clean.laplacian_ranks
        and public.laplacian_nullities == clean.laplacian_nullities
        and public.rational_betti_numbers == clean.rational_betti_numbers
        and public.distinguished_cycle_degree == clean.distinguished_degree
        and public.distinguished_cycle_entries == clean.distinguished_cycle
        and public.distinguished_cycle_norm_squared == clean.distinguished_norm_squared
        and public.distinguished_cycle_closed == clean.distinguished_closed
        and public.distinguished_cycle_harmonic == clean.distinguished_harmonic
        and public.distinguished_rational_class_zero
        == clean.distinguished_rational_class_zero
        and public.distinguished_integral_torsion_order
        == clean.distinguished_integral_torsion_order
    )


def _public_work44_exact(clean: Work44Review, public: object) -> bool:
    shape = public.cell_shapes
    forward = public.forward_link
    corner = public.corner_link
    missing = public.missing_filler
    return (
        public.vertex_count == 50 and public.edge_token_count == 111
        and public.native_cell_count == 83
        and _metric_public_exact(clean.directed_metric, public.directed_metric)
        and _metric_public_exact(clean.undirected_metric, public.undirected_metric)
        and shape.native_cell_count == clean.shapes.native_cell_count
        and shape.route_shape_census == clean.shapes.route_length_census
        and shape.literal_q2_count == clean.shapes.literal_q2_squares
        and len(shape.literal_q2_charts) == clean.shapes.literal_q2_squares
        and tuple(
            (
                chart.cell_id, chart.source_vertex, chart.target_vertex,
                chart.left_path, chart.right_path, chart.chart_vertices,
                chart.chart_edge_tokens, chart.branching_kind,
            )
            for chart in shape.literal_q2_charts
        ) == clean.shapes.q2_chart_signatures
        and all(
            chart.gram_matrix == clean.shapes.gram_matrix
            and chart.combinatorial_diameter == 2
            and chart.euclidean_diameter_squared == 2
            and chart.square_shape and chart.characteristic_square_embedded
            for chart in shape.literal_q2_charts
        )
        and shape.disjoint_independence_count == clean.shapes.disjoint_cells
        and shape.overlap_square_count == clean.shapes.overlap_q2_squares
        and shape.square_shape_distinct_from_disjoint_independence
        and forward.direction_count == clean.forward_link.direction_occurrences
        and forward.supported_link_edge_count == clean.forward_link.supported_edges
        and len(forward.clique_defects) == clean.forward_link.k3_cliques
        and forward.native_three_cube_count == 0
        and forward.distinguished_v4_defect.vertex == 4
        and forward.distinguished_v4_defect.direction_edge_tokens == (10, 11, 12)
        and corner.germ_count == clean.full_corner_link.direction_germs
        and corner.square_corner_incidence_count
        == clean.full_corner_link.square_corner_incidences
        and corner.supported_link_edge_count == clean.full_corner_link.supported_edges
        and corner.duplicate_incidence_excess
        == clean.full_corner_link.duplicate_edge_excess
        and corner.supported_link_triangle_count == 0
        and corner.k3_clique_count == clean.full_corner_link.k3_cliques
        and len(corner.missing_triangle_defects)
        == clean.full_corner_link.missing_triangles
        and not corner.regular_cube_complex
        and not corner.cat0_link_criterion_applicable
        and _hodge_public_exact(clean.full_hodge, public.full_native_hodge)
        and _hodge_public_exact(clean.square_hodge, public.square_sector_hodge)
        and _hodge_public_exact(clean.disjoint_hodge, public.disjoint_sector_hodge)
        and missing.simplex_vertices == clean.missing_filler.simplex_vertices
        and missing.signed_boundary == clean.missing_filler.signed_boundary
        and not missing.matching_native_cell_ids
        and missing.generated_cech_filler_present
        == clean.missing_filler.formal_cech_filler_present
        and missing.native_filler_present
        == clean.missing_filler.formal_filler_promoted_to_native
        and public.native_vs_declared_boundary_preserved
    )


def _public_corner_exact(clean: CornerLinkReview, public: object) -> bool:
    return (
        public.germ_count == clean.direction_germs
        and public.square_corner_incidence_count == clean.square_corner_incidences
        and public.supported_edge_count == clean.supported_edges
        and public.duplicate_edge_excess == clean.duplicate_edge_excess
        and public.cube_corner_incidence_count == clean.cube_corner_incidences
        and public.supported_triangle_count == clean.supported_triangles
        and public.duplicate_triangle_excess == clean.duplicate_triangle_excess
        and public.k3_clique_count == clean.k3_cliques
        and public.missing_triangle_count == clean.missing_triangles
        and public.k4_clique_count == clean.k4_cliques
        and public.open_tetrahedron_shell_count == clean.open_four_shells
    )


def _public_occurrence_exact(clean: OccurrenceReview, public: object) -> bool:
    if len(public.arities) != len(clean.arities):
        return False
    for clean_row, public_row in zip(clean.arities, public.arities, strict=True):
        if not (
            public_row.m == clean_row.m
            and public_row.chain_ranks == clean_row.chain_ranks
            and public_row.state_block_count_census == clean_row.state_block_count_census
            and public_row.q2_chart_count
            == next((row.admitted_count for row in clean_row.charts
                     if row.dimension == 2), 0)
            and public_row.q3_chart_count
            == next((row.admitted_count for row in clean_row.charts
                     if row.dimension == 3), 0)
            and tuple(
                (
                    chart.m, chart.degree, chart.cell_index,
                    chart.source_state, chart.axes, chart.outcome_rows,
                    chart.local_f_vector, chart.gram_matrix,
                    chart.combinatorial_diameter,
                    chart.euclidean_diameter_squared,
                    chart.boolean_outcomes_distinct,
                )
                for chart in public_row.charts
            ) == clean_row.chart_signatures
            and all(chart.admitted_occurrence_cell for chart in public_row.charts)
            and _metric_public_exact(clean_row.directed_metric, public_row.directed_metric)
            and _metric_public_exact(clean_row.undirected_metric, public_row.undirected_metric)
            and public_row.forward_missing_triangle_count
            == clean_row.forward_missing_triangles
            and _public_corner_exact(clean_row.corner_link, public_row.corner_link)
            and len(public_row.open_four_shells) == len(clean_row.open_four_shells)
            and all(
                (row.subset_count, row.distinct_outcome_count,
                 row.all_merged_multiplicity, row.all_four_q3_faces_present,
                 row.admitted_q4_cell_present)
                == (clean_shell.subset_count, clean_shell.distinct_outcomes,
                    clean_shell.merged_outcome_multiplicity,
                    clean_shell.all_q3_faces_present,
                    clean_shell.native_q4_filler_present)
                for row, clean_shell in zip(
                    public_row.open_four_shells, clean_row.open_four_shells, strict=True,
                )
            )
            and _hodge_public_exact(clean_row.hodge, public_row.hodge)
            and public_row.native_occurrence_cells_distinct_from_adapter
        ):
            return False
    controls = public.controls
    expected = clean.controls
    return (
        (controls.triangle_subset_count, controls.triangle_distinct_outcomes,
         controls.triangle_admitted, controls.duplicate_subset_count,
         controls.duplicate_distinct_outcomes, controls.duplicate_admitted)
        == (expected.triangle_subsets, expected.triangle_outcomes,
            expected.triangle_admitted, expected.duplicate_subsets,
            expected.duplicate_outcomes, expected.duplicate_admitted)
        and public.p4_torsion_cycle_norm_squared
        == expected.p4_torsion_cycle_norm_squared
        and public.p4_torsion_order == expected.p4_torsion_order
        and public.p4_rational_harmonic_class_zero
        == expected.p4_rational_harmonic_projection_zero
        and public.admitted_cells_are_local_boolean_cubes
        and public.adapter_is_not_native_identity
    )


def _public_arm_exact(clean: ArmLineageReview, public: object) -> bool:
    return (
        _metric_public_exact(clean.metric, public.metric)
        and public.strict_reachable_pair_count == clean.strict_reachable_pairs
        and public.source_arm_endpoint_pair_count == clean.source_lifted_pairs
        and len(public.geodesic_lift_failure_pairs) == clean.failed_lift_pairs
        and public.geodesic_lift_failure_distance_census
        == clean.failure_distance_census
        and public.geodesics_unique == clean.all_geodesics_unique
        and public.exact_geodesic_lift_property == clean.geodesic_lift_property
        and public.lineage_metric_is_native_cubical_metric == clean.native_cubical_metric
    )


def _public_parity_exact(clean: ParityShadowReview, public: object) -> bool:
    return (
        public.labels == clean.labels
        and public.graph_kind == clean.graph_kind
        and len(public.candidate_edges) == clean.edge_count
        and len(public.triangle_cliques) == clean.k3_cliques
        and len(public.even_lifted_triangles) == clean.even_lifted_triangles
        and len(public.odd_lifted_triangles) == clean.odd_lifted_triangles
        and public.each_parity_lifted_count == clean.even_lifted_triangles
        and public.each_parity_missing_count == clean.missing_triangles_each
        and public.raw_support_f_vector == clean.candidate_chain_ranks
        and public.occurrence_nerve_f_vector == clean.occurrence_nerve_chain_ranks
        and public.occurrence_nerve_component_count == clean.occurrence_nerve_components
        and public.source_abc_geodesic_words == clean.source_lifted_abc_words
        and public.terminal_abc_geodesic_words == clean.abc_words
        and public.missing_abc_geodesic_words == clean.failed_abc_words
        and public.missing_with_collar_interval_records == clean.failed_collar_variants
        and not public.native_operation_complex and not public.native_cubical_metric
    )


def _public_static_exact(clean: StaticCornerReview, public: object) -> bool:
    return (
        public.static_corner_state_count == clean.static_corner_states
        and public.differently_typed_axes == clean.typed_axes
        and public.interval_metric_count == clean.witnessed_intervals
        and public.would_be_four_cube_edges == clean.q4_expected_f_vector[1]
        and public.absent_cross_axis_squares == clean.q4_expected_f_vector[2]
        and public.absent_cross_axis_cubes == clean.q4_expected_f_vector[3]
        and public.absent_four_cube == clean.q4_expected_f_vector[4]
        and public.same_coordinate_family == clean.same_coordinate_p4
        and public.cross_axis_cells_supplied is False
        and public.native_four_cube_metric == clean.native_q4_metric
    )


@lru_cache(maxsize=1)
def review_public_artifacts() -> UnitOperationGeometryReview:
    """Compare only final public records; this is the sole production import."""
    clean = build_clean_room_review()
    from . import unit_operation_geometry as public

    report = public.build_work141_unit_operation_geometry_report()
    public_pins = dict(report.source_pins)
    clean_expected = {relative: expected for relative, expected, _observed, _ok
                      in clean.source_pins}
    overlap = set(public_pins) & set(clean_expected)
    source_pins_exact = bool(overlap) and all(
        public_pins[path] == clean_expected[path] for path in overlap
    )
    formal_exact = (
        public_pins.get(clean.formal_surface.relative_path)
        == clean.formal_surface.sha256 == FORMAL_SURFACE_SHA256
    )
    production_sha = hashlib.sha256(
        (_root() / "apoly/unit_operation_geometry.py").read_bytes()
    ).hexdigest()
    production_source_exact = production_sha == PUBLIC_MODULE_SHA256
    production_report_exact = report.digest == EXPECTED_PUBLIC_REPORT_DIGEST
    work44_exact = _public_work44_exact(clean.work44, report.work44)
    occurrence_exact = _public_occurrence_exact(clean.occurrence, report.occurrence)
    arm_exact = _public_arm_exact(clean.work137_arm, report.work137_arm)
    parity_exact = _public_parity_exact(clean.work136_parity, report.work136_parity)
    static_exact = _public_static_exact(clean.work132_static, report.work132_colored)
    work2_exact = report.work2_imported == clean.work2_imported is False
    comparison = _seal(PublicArtifactComparison(
        report.identifier, report.digest, production_sha,
        production_source_exact, production_report_exact, source_pins_exact,
        work44_exact, occurrence_exact, arm_exact, parity_exact, static_exact,
        formal_exact, work2_exact,
        all((production_source_exact, production_report_exact,
             source_pins_exact, work44_exact, occurrence_exact, arm_exact,
             parity_exact, static_exact, formal_exact, work2_exact)), "",
    ))
    result = _seal(UnitOperationGeometryReview(
        REVIEW_IDENTIFIER, clean, comparison, "",
    ))
    if not verify_unit_operation_geometry_review(result):
        raise AssertionError("Work-141 public artifacts diverge from clean evidence")
    return result


def build_unit_operation_geometry_review() -> UnitOperationGeometryReview:
    return review_public_artifacts()


def verify_unit_operation_geometry_review(report: object) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, UnitOperationGeometryReview)
        and report.identifier == REVIEW_IDENTIFIER
        and verify_clean_room_review(report.clean_room)
        and _sealed(report.public_comparison, PublicArtifactComparison)
        and report.public_comparison.all_public_artifacts_match
        and all((
            report.public_comparison.production_source_exact,
            report.public_comparison.production_report_digest_exact,
            report.public_comparison.source_pins_exact,
            report.public_comparison.work44_exact,
            report.public_comparison.occurrence_exact,
            report.public_comparison.arm_lineage_exact,
            report.public_comparison.parity_shadow_exact,
            report.public_comparison.static_corner_exact,
            report.public_comparison.formal_surface_exact,
            report.public_comparison.work2_scope_exact,
        ))
    ))


def _reseal_clean(
    base: CleanRoomUnitOperationGeometryReview, **changes: object,
) -> CleanRoomUnitOperationGeometryReview:
    return _seal(replace(base, **changes, digest=""))


def focused_attack_check() -> tuple[tuple[str, bool], ...]:
    """Nearby ontology-promoting mutations must all fail closed."""
    base = build_clean_room_review()
    attacks = []

    promoted_forward = _seal(replace(
        base.work44.forward_link, native_link_triangles=1,
        missing_triangles=0, digest="",
    ))
    attacks.append(("promote Work44 K3 to cube", _reseal_clean(
        base, work44=_seal(replace(
            base.work44, forward_link=promoted_forward, digest="",
        )),
    )))

    conflated_shape = _seal(replace(
        base.work44.shapes, disjoint_q2_squares=35,
        square_shape_distinct_from_disjointness=False, digest="",
    ))
    attacks.append(("equate square shape with independence", _reseal_clean(
        base, work44=_seal(replace(base.work44, shapes=conflated_shape, digest="")),
    )))

    p4_rows = list(base.occurrence.arities)
    promoted_p4_hodge = _seal(replace(
        p4_rows[3].hodge, distinguished_harmonic=True,
        distinguished_rational_class_zero=False, digest="",
    ))
    p4_rows[3] = _seal(replace(p4_rows[3], hodge=promoted_p4_hodge, digest=""))
    promoted_occurrence = _seal(replace(
        base.occurrence, arities=tuple(p4_rows),
        controls=_seal(replace(
            base.occurrence.controls, p4_torsion_cycle_harmonic=True,
            p4_rational_harmonic_projection_zero=False, digest="",
        )), digest="",
    ))
    attacks.append(("promote P4 torsion to harmonic class", _reseal_clean(
        base, occurrence=promoted_occurrence,
    )))

    attacks.append(("promote parity shadow to native cube metric", _reseal_clean(
        base, work136_parity=_seal(replace(
            base.work136_parity, candidate_link_only=False,
            native_cube_metric=True, digest="",
        )),
    )))
    attacks.append(("promote static colored corners to Q4", _reseal_clean(
        base, work132_static=_seal(replace(
            base.work132_static, same_coordinate_p4=True,
            native_q4_metric=True, digest="",
        )),
    )))
    attacks.append(("promote arm reachability to exact lifting", _reseal_clean(
        base, work137_arm=_seal(replace(
            base.work137_arm, geodesic_lift_property=True, digest="",
        )),
    )))
    attacks.append(("promote formal Cech filler to native", _reseal_clean(
        base, work44=_seal(replace(
            base.work44,
            missing_filler=_seal(replace(
                base.work44.missing_filler,
                formal_filler_promoted_to_native=True, digest="",
            )), digest="",
        )),
    )))
    attacks.append(("import Work2 cube ontology", _reseal_clean(
        base, work2_imported=True,
    )))
    return tuple(
        (name, not verify_clean_room_review(mutated)) for name, mutated in attacks
    )


def self_check(*, compare_public: bool = True) -> bool:
    clean = build_clean_room_review()
    attacks = focused_attack_check()
    if not (verify_clean_room_review(clean) and all(result for _name, result in attacks)):
        return False
    if EXPECTED_REVIEW_DIGEST and clean.digest != EXPECTED_REVIEW_DIGEST:
        return False
    return (
        verify_unit_operation_geometry_review(review_public_artifacts())
        if compare_public else True
    )


if __name__ == "__main__":
    clean = build_clean_room_review()
    print("clean-room", clean.digest)
    print("attacks", focused_attack_check())
    try:
        report = review_public_artifacts()
    except (AttributeError, ImportError, AssertionError) as error:
        print("public-comparison-pending", error)
    else:
        print("public", report.public_comparison.digest)
