"""Work 141 unit operation geometry on frozen finite operation complexes.

This module equips only *supplied* native or admitted occurrence cells with
unit combinatorial and Euclidean cubical data.  Edge tokens remain distinct,
square-shaped path diagrams remain distinct from declared disjointness, and
forward links remain distinct from duplicate-aware full corner links.

The Work-44 square charts do not assemble into a regular cube complex: their
full corner links contain duplicate incidences.  Consequently the usual
regular-cube-complex CAT(0) criteria are inapplicable here, independently of
the recorded missing link simplices.  Work-136 and Work-132 data are retained
as candidate shadows only; they do not manufacture native operation cubes.
No Work-2 carrier or metric is imported in this phase.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import dataclass, fields, is_dataclass, replace
from functools import lru_cache
import hashlib
from itertools import combinations, product
from math import comb
from pathlib import Path
from typing import Callable, Iterable

from . import joint_display_work136 as w136
from . import native_declared_cech as ndc
from . import occurrence_context_work132 as w132
from . import occurrence_fiber as occ
from . import occurrence_fiber_work138 as w138
from . import occurrence_partition_adapter as opa
from . import operation_fold as of
from . import path_self_witness_work137 as w137
from . import polygraph as pg
from . import semantic_cech as cech


__all__ = [
    "WORK141_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "GraphMetric",
    "HodgeSector", "SquareChart", "Work44CellShapeAudit",
    "ForwardCliqueDefect", "ForwardLinkAudit", "CornerDuplicate",
    "CornerCliqueDefect", "CornerLinkAudit", "MissingFillerExclusion",
    "Work44UnitGeometry", "BooleanCubeChart", "ForwardMatroidLink",
    "CornerStateProfile", "OccurrenceCornerAudit", "OpenFourShell",
    "OccurrenceNegativeControls", "OccurrenceArityGeometry",
    "OccurrenceUnitGeometry", "ArmLineageGeometry", "ParityCandidateShadow",
    "ColoredIntervalShadow", "Work141UnitOperationGeometryReport",
    "build_work141_unit_operation_geometry_report",
    "verify_work141_unit_operation_geometry_report", "focused_attacks",
    "self_check",
]


WORK141_IDENTIFIER = "Coh_poly/work141-unit-operation-geometry/v1"
EXPECTED_REPORT_DIGEST = "912ae2e88f697697385c6d4c64fe5f0119a67f0586c6c25c57ffcd75c4639402"

SOURCE_PINS = (
    ("apoly/operation_fold.py", "7763699ab64e1d21f143dfeb99d472288c97490949a31c70ef794ef3d8d348fd"),
    ("apoly/integral_chain.py", "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
    ("apoly/polygraph.py", "00e65dfad0d839afb640ae86610bd3df8dce4758de5dc9f3ac8cc57906704475"),
    ("apoly/native_declared_cech.py", "a69f006c4f936679cf92110497c7d39d49104effae88a34711982ed5bc0ccacb"),
    ("apoly/semantic_cech.py", "9ff9063e6a9a1485abba4633d984d55f4c48134b32ac4c60fd988ca902eaae23"),
    ("apoly/joint_display_work136.py", "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15"),
    ("apoly/path_self_witness_work137.py", "14bc436793fe058021a8b2e25afb65e9d6b415a78f4f02e47850a12275d694cf"),
    ("apoly/occurrence_context_work132.py", "4661c3a016bfd0a673f65b78719b9a2f81795554ab1c32fc0cdbcb3e789cf4a2"),
    ("apoly/occurrence_fiber.py", "ec09a34cfa58d3cd6f57bf2a03f74c37731153be9034af368db116cbcde560b8"),
    ("apoly/occurrence_fiber_work138.py", "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c"),
    ("apoly/occurrence_partition_adapter.py", "16b5192dd20c495534979785d1cd7a53cf10b0fe70959a7f2b2afd7916063cd5"),
    ("apoly/partition_forest.py", "858622165ca4d7e3a3873f90f322b20aa7213e85fbeffdc6fca9ac11c589345e"),
    ("env-lean/EnvLean/UnitOperationGeometry.lean", "beb0c26fac878c081e21d498863207124d804774f2e61713911afc5145bd8b76"),
    ("work-44.md", "e96153d44cbf38f7c5510af125d0a28ab7f3ec13511c7ebe6c5dbb9433585cfe"),
    ("work-132.md", "e1b44e873a799ba1fe2276d4d6c0e372b575005b26be844bddc338359499ccda"),
    ("work-136.md", "83d101d36bf09f858a2f1b3d16237b4575432dd57f8cc947fa7cb796a004d64a"),
    ("work-137.md", "7d53bfbb22a6567797b16c1614253e23da9b47dede53b09e7a2e14b2893810ec"),
    ("work-138.md", "b81c29af1e63aa4b27b1628d47ab33302b9f3fed8995fce606af969bef08effe"),
    ("work-139.md", "4ece09cddd0e3c12351f1afb8f0269c24d48c6c2ef25474be0c5cd92f4061fff"),
)


Matrix = tuple[tuple[int, ...], ...]
State = tuple[int, ...]
Proposal = tuple[int, int]
Germ = tuple[int, str]


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RuntimeError, TypeError, ValueError,
    ):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _hash_path(relative: str) -> str:
    return hashlib.sha256((_root() / relative).read_bytes()).hexdigest()


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(_hash_path(relative) == expected for relative, expected in pins)
    )


def _tuple_matrix(matrix: object) -> Matrix:
    return tuple(tuple(int(value) for value in row) for row in matrix.rows())


@dataclass(frozen=True, slots=True)
class GraphMetric:
    identifier: str
    vertex_count: int
    edge_token_count: int
    directed: bool
    unit_edge_length: int
    distance_census: tuple[tuple[int, int], ...]
    diameter: int
    strict_pair_count: int
    geodesic_multiplicity_census: tuple[tuple[int, int], ...]
    edge_tokens_retained: bool
    combinatorial_shortest_path_metric: bool
    euclidean_cubical_distance_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class HodgeSector:
    identifier: str
    unit_cell_weights: bool
    coefficient_field: str
    chain_ranks: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    laplacian_ranks: tuple[int, ...]
    laplacian_nullities: tuple[int, ...]
    rational_betti_numbers: tuple[int, ...]
    distinguished_cycle_degree: int
    distinguished_cycle_entries: tuple[tuple[int, int], ...]
    distinguished_cycle_norm_squared: int
    distinguished_cycle_closed: bool
    distinguished_cycle_harmonic: bool
    distinguished_rational_class_zero: bool
    distinguished_integral_torsion_order: int
    digest: str


@dataclass(frozen=True, slots=True)
class SquareChart:
    cell_id: int
    source_vertex: int
    target_vertex: int
    left_path: tuple[int, int]
    right_path: tuple[int, int]
    chart_vertices: tuple[int, int, int, int]
    chart_edge_tokens: tuple[int, int, int, int]
    gram_matrix: tuple[tuple[int, int], tuple[int, int]]
    combinatorial_diameter: int
    euclidean_diameter_squared: int
    branching_kind: str
    square_shape: bool
    disjoint_independence_cell: bool
    characteristic_square_embedded: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work44CellShapeAudit:
    native_cell_count: int
    route_shape_census: tuple[tuple[tuple[int, int], int], ...]
    literal_q2_charts: tuple[SquareChart, ...]
    literal_q2_count: int
    square_gram_census: tuple[tuple[tuple[tuple[int, int], ...], int], ...]
    disjoint_independence_cell_ids: tuple[int, ...]
    disjoint_independence_count: int
    overlap_square_count: int
    square_shape_distinct_from_disjoint_independence: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ForwardCliqueDefect:
    vertex: int
    direction_edge_tokens: tuple[int, int, int]
    supported_link_edges: tuple[tuple[int, int, int], ...]
    native_cube_present: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ForwardLinkAudit:
    direction_count: int
    supported_link_edge_count: int
    square_cells_only: bool
    clique_defects: tuple[ForwardCliqueDefect, ...]
    distinguished_v4_defect: ForwardCliqueDefect
    native_three_cube_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class CornerDuplicate:
    vertex: int
    germs: tuple[Germ, Germ]
    incidences: tuple[tuple[int, int], ...]
    duplicate_excess: int
    digest: str


@dataclass(frozen=True, slots=True)
class CornerCliqueDefect:
    vertex: int
    germs: tuple[Germ, Germ, Germ]
    pairwise_square_supported: bool
    native_triangle_present: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CornerLinkAudit:
    germ_count: int
    square_corner_incidence_count: int
    supported_link_edge_count: int
    duplicate_incidence_excess: int
    duplicate_groups: tuple[CornerDuplicate, ...]
    supported_link_triangle_count: int
    k3_clique_count: int
    missing_triangle_defects: tuple[CornerCliqueDefect, ...]
    regular_cube_complex: bool
    cat0_link_criterion_applicable: bool
    nonregular_reason: str
    digest: str


@dataclass(frozen=True, slots=True)
class MissingFillerExclusion:
    work139_report_digest: str
    simplex_vertices: tuple[int, int, int]
    first_edge: int
    second_edge: int
    direct_edge: int
    signed_boundary: tuple[int, int, int]
    all_native_edges_present: bool
    matching_native_cell_ids: tuple[int, ...]
    comparison_cell_ids: tuple[int, int]
    comparison_boundaries: tuple[tuple[int, ...], tuple[int, ...]]
    comparison_boundaries_distinct: bool
    same_endpoint_image: bool
    generated_cech_filler_present: bool
    native_filler_present: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work44UnitGeometry:
    vertex_count: int
    edge_token_count: int
    native_cell_count: int
    directed_metric: GraphMetric
    undirected_metric: GraphMetric
    cell_shapes: Work44CellShapeAudit
    forward_link: ForwardLinkAudit
    corner_link: CornerLinkAudit
    full_native_hodge: HodgeSector
    square_sector_hodge: HodgeSector
    disjoint_sector_hodge: HodgeSector
    missing_filler: MissingFillerExclusion
    native_vs_declared_boundary_preserved: bool
    digest: str


@dataclass(frozen=True, slots=True)
class BooleanCubeChart:
    m: int
    degree: int
    cell_index: int
    source_state: State
    axes: tuple[Proposal, ...]
    outcome_rows: tuple[tuple[tuple[int, ...], State], ...]
    local_f_vector: tuple[int, ...]
    gram_matrix: Matrix
    combinatorial_diameter: int
    euclidean_diameter_squared: int
    boolean_outcomes_distinct: bool
    admitted_occurrence_cell: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ForwardMatroidLink:
    block_count: int
    direction_axes: tuple[Proposal, ...]
    vertex_count: int
    edge_count: int
    supported_triangle_count: int
    k3_clique_count: int
    missing_triangle_axes: tuple[tuple[Proposal, Proposal, Proposal], ...]
    graphic_forest_policy: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CornerStateProfile:
    state: State
    block_count: int
    germ_vertices: int
    supported_edges: int
    supported_triangles: int
    k3_cliques: int
    missing_triangles: int
    k4_cliques: int
    open_tetrahedron_shells: int
    duplicate_edge_excess: int
    duplicate_triangle_excess: int
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceCornerAudit:
    germ_count: int
    square_corner_incidence_count: int
    supported_edge_count: int
    duplicate_edge_excess: int
    cube_corner_incidence_count: int
    supported_triangle_count: int
    duplicate_triangle_excess: int
    k3_clique_count: int
    missing_triangle_count: int
    k4_clique_count: int
    open_tetrahedron_shell_count: int
    state_profiles: tuple[CornerStateProfile, ...]
    full_corner_not_forward_only: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OpenFourShell:
    source_state: State
    axes: tuple[Proposal, Proposal, Proposal, Proposal]
    subset_count: int
    distinct_outcome_count: int
    all_merged_outcome: State
    all_merged_multiplicity: int
    all_four_q3_faces_present: bool
    admitted_q4_cell_present: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceNegativeControls:
    triangle_axes: tuple[Proposal, Proposal, Proposal]
    triangle_subset_count: int
    triangle_distinct_outcomes: int
    triangle_admitted: bool
    duplicate_axes: tuple[Proposal, Proposal]
    duplicate_subset_count: int
    duplicate_distinct_outcomes: int
    duplicate_admitted: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceArityGeometry:
    m: int
    chain_ranks: tuple[int, ...]
    charts: tuple[BooleanCubeChart, ...]
    q2_chart_count: int
    q3_chart_count: int
    state_block_count_census: tuple[tuple[int, int], ...]
    directed_metric: GraphMetric
    undirected_metric: GraphMetric
    forward_missing_triangle_count: int
    corner_link: OccurrenceCornerAudit
    open_four_shells: tuple[OpenFourShell, ...]
    hodge: HodgeSector
    partition_forest_adapter_digest: str
    native_occurrence_cells_distinct_from_adapter: bool
    digest: str


@dataclass(frozen=True, slots=True)
class OccurrenceUnitGeometry:
    arities: tuple[OccurrenceArityGeometry, ...]
    forward_links_by_block_count: tuple[ForwardMatroidLink, ...]
    controls: OccurrenceNegativeControls
    work138_report_digest: str
    p4_torsion_cycle_norm_squared: int
    p4_torsion_order: int
    p4_rational_harmonic_class_zero: bool
    admitted_cells_are_local_boolean_cubes: bool
    adapter_is_not_native_identity: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ArmLineageGeometry:
    work137_report_digest: str
    work136_adapter_digest: str
    metric: GraphMetric
    strict_reachable_pair_count: int
    source_arm_endpoint_pair_count: int
    geodesics_unique: bool
    geodesic_lift_failure_pairs: tuple[tuple[str, str], ...]
    geodesic_lift_failure_distance_census: tuple[tuple[int, int], ...]
    exact_geodesic_lift_property: bool
    lineage_metric_is_native_cubical_metric: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ParityCandidateShadow:
    work136_report_digest: str
    labels: tuple[str, ...]
    graph_kind: str
    candidate_edges: tuple[tuple[str, str], ...]
    triangle_cliques: tuple[tuple[str, str, str], ...]
    even_lifted_triangles: tuple[tuple[str, str, str], ...]
    odd_lifted_triangles: tuple[tuple[str, str, str], ...]
    each_parity_lifted_count: int
    each_parity_missing_count: int
    raw_support_f_vector: tuple[int, int, int]
    raw_support_homology: tuple[tuple[int, tuple[int, ...]], ...]
    occurrence_nerve_f_vector: tuple[int, int, int]
    occurrence_nerve_component_count: int
    occurrence_nerve_homology: tuple[tuple[int, tuple[int, ...]], ...]
    source_abc_geodesic_words: int
    terminal_abc_geodesic_words: int
    missing_abc_geodesic_words: int
    missing_with_collar_interval_records: int
    native_operation_complex: bool
    native_cubical_metric: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ColoredIntervalShadow:
    work132_report_digest: str
    static_corner_state_count: int
    differently_typed_axes: tuple[str, ...]
    interval_metric_count: int
    would_be_four_cube_edges: int
    absent_cross_axis_squares: int
    absent_cross_axis_cubes: int
    absent_four_cube: int
    same_coordinate_family: bool
    cross_axis_cells_supplied: bool
    native_four_cube_metric: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work141UnitOperationGeometryReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    work44: Work44UnitGeometry
    occurrence: OccurrenceUnitGeometry
    work137_arm: ArmLineageGeometry
    work136_parity: ParityCandidateShadow
    work132_colored: ColoredIntervalShadow
    work2_imported: bool
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _graph_metric(
    identifier: str,
    vertex_count: int,
    edges: Iterable[tuple[int, int, int]],
    *,
    directed: bool,
) -> tuple[GraphMetric, dict[tuple[int, int], tuple[int, int]]]:
    """Unit shortest paths, counting distinct edge-token geodesics."""
    edge_rows = tuple(edges)
    tokens = tuple(row[0] for row in edge_rows)
    if len(set(tokens)) != len(tokens):
        raise ValueError("metric edges must have distinct tokens")
    adjacency: dict[int, list[tuple[int, int]]] = {
        vertex: [] for vertex in range(vertex_count)
    }
    for token, source, target in edge_rows:
        if source not in adjacency or target not in adjacency:
            raise ValueError("metric edge endpoint is outside the vertex set")
        adjacency[source].append((target, token))
        if not directed:
            adjacency[target].append((source, token))
    pair_rows: dict[tuple[int, int], tuple[int, int]] = {}
    for source in range(vertex_count):
        distance = {source: 0}
        ways = {source: 1}
        queue = deque((source,))
        while queue:
            current = queue.popleft()
            for target, _token in adjacency[current]:
                candidate = distance[current] + 1
                if target not in distance:
                    distance[target] = candidate
                    ways[target] = ways[current]
                    queue.append(target)
                elif distance[target] == candidate:
                    ways[target] += ways[current]
        for target in sorted(distance):
            if target == source or (not directed and target < source):
                continue
            pair_rows[(source, target)] = (distance[target], ways[target])
    distance_census = tuple(sorted(Counter(
        distance for distance, _ways in pair_rows.values()
    ).items()))
    multiplicities = tuple(sorted(Counter(
        ways for _distance, ways in pair_rows.values()
    ).items()))
    result = of._seal(GraphMetric(
        identifier, vertex_count, len(edge_rows), directed, 1,
        distance_census, max((row[0] for row in pair_rows.values()), default=0),
        len(pair_rows), multiplicities, len(tokens) == len(set(tokens)), True,
        False, "",
    ))
    return result, pair_rows


def _hodge_sector(
    identifier: str,
    chain_ranks: tuple[int, ...],
    boundaries: tuple[object, ...],
    *,
    distinguished_degree: int = -1,
    distinguished_entries: tuple[tuple[int, int], ...] = (),
    integral_torsion_order: int = 0,
) -> HodgeSector:
    from sage.all import QQ, matrix, vector

    rational_boundaries = tuple(matrix(QQ, boundary) for boundary in boundaries)
    boundary_ranks = tuple(int(boundary.rank()) for boundary in rational_boundaries)
    laplacian_ranks: list[int] = []
    laplacian_nullities: list[int] = []
    for degree, rank in enumerate(chain_ranks):
        laplacian = matrix(QQ, rank, rank, 0)
        if degree:
            lower = rational_boundaries[degree - 1]
            laplacian += lower.transpose() * lower
        if degree < len(rational_boundaries):
            upper = rational_boundaries[degree]
            laplacian += upper * upper.transpose()
        laplacian_ranks.append(int(laplacian.rank()))
        laplacian_nullities.append(rank - int(laplacian.rank()))
    betti = tuple(
        rank
        - (boundary_ranks[degree - 1] if degree else 0)
        - (boundary_ranks[degree] if degree < len(boundary_ranks) else 0)
        for degree, rank in enumerate(chain_ranks)
    )
    norm_squared = 0
    closed = False
    harmonic = False
    rational_zero = False
    if distinguished_degree >= 0:
        rank = chain_ranks[distinguished_degree]
        entries = dict(distinguished_entries)
        if any(index < 0 or index >= rank for index in entries):
            raise ValueError("distinguished cycle index outside chain group")
        cycle = vector(QQ, tuple(entries.get(index, 0) for index in range(rank)))
        norm_squared = int(cycle * cycle)
        closed = (
            distinguished_degree == 0
            or rational_boundaries[distinguished_degree - 1] * cycle == 0
        )
        laplacian = matrix(QQ, rank, rank, 0)
        if distinguished_degree:
            lower = rational_boundaries[distinguished_degree - 1]
            laplacian += lower.transpose() * lower
        if distinguished_degree < len(rational_boundaries):
            upper = rational_boundaries[distinguished_degree]
            laplacian += upper * upper.transpose()
        harmonic = bool(laplacian * cycle == 0)
        if distinguished_degree < len(rational_boundaries):
            upper = rational_boundaries[distinguished_degree]
            rational_zero = bool(
                matrix(QQ, list(upper.columns()) + [cycle]).rank()
                == upper.rank()
            )
    return of._seal(HodgeSector(
        identifier, True, "QQ", chain_ranks, boundary_ranks,
        tuple(laplacian_ranks), tuple(laplacian_nullities), betti,
        distinguished_degree, distinguished_entries, norm_squared,
        bool(closed), bool(harmonic), bool(rational_zero),
        integral_torsion_order, "",
    ))


def _path_vertices(
    fiber: pg.EvaluationFiber, start: int, path: tuple[int, ...],
) -> tuple[int, ...]:
    vertices = [start]
    current = start
    for edge_id in path:
        edge = fiber.edges[edge_id]
        if edge.source != current:
            raise AssertionError("noncomposable path in frozen Work-44 cell")
        current = edge.target
        vertices.append(current)
    return tuple(vertices)


def _work44_square_charts(
    fiber: pg.EvaluationFiber, cells: tuple[pg.RewriteTwoCell, ...],
) -> tuple[SquareChart, ...]:
    charts = []
    for cell in cells:
        if len(cell.left) != 2 or len(cell.right) != 2:
            continue
        left_vertices = _path_vertices(fiber, cell.branching.source, cell.left)
        right_vertices = _path_vertices(fiber, cell.branching.source, cell.right)
        chart_vertices = (
            cell.branching.source, left_vertices[1], cell.common_target,
            right_vertices[1],
        )
        chart_edges = cell.left + cell.right
        charts.append(of._seal(SquareChart(
            cell.id, cell.branching.source, cell.common_target,
            (cell.left[0], cell.left[1]), (cell.right[0], cell.right[1]),
            chart_vertices, chart_edges, ((1, 0), (0, 1)), 2, 2,
            cell.kind, True, cell.kind == "disjoint",
            len(set(chart_vertices)) == 4 and len(set(chart_edges)) == 4,
            "",
        )))
    return tuple(charts)


def _work44_cell_shapes(
    fiber: pg.EvaluationFiber, cells: tuple[pg.RewriteTwoCell, ...],
) -> Work44CellShapeAudit:
    charts = _work44_square_charts(fiber, cells)
    route_census = tuple(sorted(Counter(
        (len(cell.left), len(cell.right)) for cell in cells
    ).items()))
    disjoint_ids = tuple(cell.id for cell in cells if cell.kind == "disjoint")
    gram_census = tuple(sorted(Counter(chart.gram_matrix for chart in charts).items()))
    return of._seal(Work44CellShapeAudit(
        len(cells), route_census, charts, len(charts), gram_census,
        disjoint_ids, len(disjoint_ids),
        sum(chart.branching_kind == "overlap" for chart in charts),
        set(disjoint_ids) < {chart.cell_id for chart in charts}, "",
    ))


def _work44_forward_link(
    fiber: pg.EvaluationFiber, charts: tuple[SquareChart, ...],
) -> ForwardLinkAudit:
    support: dict[int, dict[tuple[int, int], list[int]]] = defaultdict(
        lambda: defaultdict(list)
    )
    for chart in charts:
        pair = tuple(sorted((chart.left_path[0], chart.right_path[0])))
        support[chart.source_vertex][pair].append(chart.cell_id)
    defects = []
    for vertex, pair_rows in sorted(support.items()):
        directions = sorted({edge for pair in pair_rows for edge in pair})
        for triple in combinations(directions, 3):
            pairs = tuple(combinations(triple, 2))
            if all(pair in pair_rows for pair in pairs):
                supported = tuple(
                    (pair[0], pair[1], min(pair_rows[pair])) for pair in pairs
                )
                defects.append(of._seal(ForwardCliqueDefect(
                    vertex, triple, supported, False, "",
                )))
    distinguished = next(
        row for row in defects
        if row.vertex == 4 and row.direction_edge_tokens == (10, 11, 12)
    )
    return of._seal(ForwardLinkAudit(
        len(fiber.edges),
        sum(len(rows) for rows in support.values()), True, tuple(defects),
        distinguished, 0, "",
    ))


def _work44_corner_link(
    fiber: pg.EvaluationFiber, charts: tuple[SquareChart, ...],
) -> CornerLinkAudit:
    incidences: dict[tuple[int, tuple[Germ, Germ]], list[tuple[int, int]]] = defaultdict(list)
    germs_by_vertex: dict[int, set[Germ]] = defaultdict(set)
    for edge in fiber.edges:
        germs_by_vertex[edge.source].add((edge.id, "out"))
        germs_by_vertex[edge.target].add((edge.id, "in"))
    for chart in charts:
        source, left, target, right = chart.chart_vertices
        a, b, x, y = chart.chart_edge_tokens
        rows = (
            (source, ((a, "out"), (x, "out"))),
            (left, ((a, "in"), (b, "out"))),
            (right, ((x, "in"), (y, "out"))),
            (target, ((b, "in"), (y, "in"))),
        )
        for corner, (vertex, pair) in enumerate(rows):
            ordered_pair = tuple(sorted(pair))
            germs_by_vertex[vertex].update(ordered_pair)
            incidences[(vertex, ordered_pair)].append((chart.cell_id, corner))
    duplicates = tuple(
        of._seal(CornerDuplicate(vertex, pair, tuple(rows), len(rows) - 1, ""))
        for (vertex, pair), rows in sorted(incidences.items()) if len(rows) > 1
    )
    supported = {
        vertex: {pair for (row_vertex, pair) in incidences if row_vertex == vertex}
        for vertex in germs_by_vertex
    }
    defects = []
    clique_count = 0
    for vertex, germs in sorted(germs_by_vertex.items()):
        for triple in combinations(sorted(germs), 3):
            if all(tuple(sorted(pair)) in supported[vertex]
                   for pair in combinations(triple, 2)):
                clique_count += 1
                defects.append(of._seal(CornerCliqueDefect(
                    vertex, triple, True, False, "",
                )))
    return of._seal(CornerLinkAudit(
        sum(len(rows) for rows in germs_by_vertex.values()),
        4 * len(charts), len(incidences),
        sum(len(rows) - 1 for rows in incidences.values()), duplicates,
        0, clique_count, tuple(defects), False, False,
        "duplicate square-corner incidences violate regular cube-complex attaching",
        "",
    ))


def _work44_hodge(
    identifier: str,
    fiber: pg.EvaluationFiber,
    cells: tuple[pg.RewriteTwoCell, ...],
    selected_cell_ids: tuple[int, ...] | None = None,
) -> HodgeSector:
    from sage.all import ZZ, matrix

    d1, d2 = pg.chain_matrices(fiber, cells)
    if selected_cell_ids is not None:
        d2 = matrix(ZZ, [d2.column(index) for index in selected_cell_ids]).transpose()
    return _hodge_sector(
        identifier, (len(fiber.vertices), len(fiber.edges), d2.ncols()),
        (d1, d2),
    )


def _work44_missing_filler(
    fiber: pg.EvaluationFiber,
    cells: tuple[pg.RewriteTwoCell, ...],
) -> MissingFillerExclusion:
    simplex = (11, 20, 10)
    first_edge, second_edge, direct_edge = 27, 46, 29
    signed = (28, 47, -30)
    matching = tuple(cell.id for cell in cells if cell.boundary == signed)
    comparison_ids = (23, 24)
    comparison = tuple(cells[index].boundary for index in comparison_ids)
    all_edges = all(
        fiber.edges[edge_id].source == source
        and fiber.edges[edge_id].target == target
        for edge_id, source, target in (
            (first_edge, 11, 20), (second_edge, 20, 10),
            (direct_edge, 11, 10),
        )
    )
    formal_triangle = cech.sparse_chain(2, len(fiber.vertices), ((simplex, 1),))
    formal_boundary = cech.chain_boundary(formal_triangle)
    expected_boundary = cech.sparse_chain(1, len(fiber.vertices), (
        ((20, 10), 1), ((11, 10), -1), ((11, 20), 1),
    ))
    c23, c24 = (cells[index] for index in comparison_ids)
    return of._seal(MissingFillerExclusion(
        ndc.EXPECTED_REPORT_DIGEST, simplex, first_edge, second_edge,
        direct_edge, signed, all_edges, matching, comparison_ids, comparison,
        comparison[0] != comparison[1],
        ndc.path_fan(fiber, c23.branching.source, c23.left)
            == ndc.path_fan(fiber, c24.branching.source, c24.left),
        cech.sparse_cech_chain_valid(formal_triangle)
            and formal_boundary == expected_boundary,
        bool(matching), "",
    ))


def _build_work44_geometry() -> Work44UnitGeometry:
    fiber = pg.build_x_fiber()
    cells, unresolved = pg.build_branching_cells(fiber)
    if unresolved:
        raise AssertionError("frozen Work-44 fiber has unresolved branchings")
    edges = tuple((edge.id, edge.source, edge.target) for edge in fiber.edges)
    directed, _directed_pairs = _graph_metric(
        "work141/work44/directed", len(fiber.vertices), edges, directed=True,
    )
    undirected, _undirected_pairs = _graph_metric(
        "work141/work44/undirected", len(fiber.vertices), edges, directed=False,
    )
    shapes = _work44_cell_shapes(fiber, cells)
    square_ids = tuple(chart.cell_id for chart in shapes.literal_q2_charts)
    disjoint_ids = shapes.disjoint_independence_cell_ids
    return of._seal(Work44UnitGeometry(
        len(fiber.vertices), len(fiber.edges), len(cells), directed, undirected,
        shapes, _work44_forward_link(fiber, shapes.literal_q2_charts),
        _work44_corner_link(fiber, shapes.literal_q2_charts),
        _work44_hodge("work141/work44/hodge/full", fiber, cells),
        _work44_hodge("work141/work44/hodge/squares", fiber, cells, square_ids),
        _work44_hodge("work141/work44/hodge/disjoint", fiber, cells, disjoint_ids),
        _work44_missing_filler(fiber, cells), True, "",
    ))


def _identity_gram(degree: int) -> Matrix:
    return tuple(tuple(int(row == column) for column in range(degree))
                 for row in range(degree))


def _occurrence_chart(m: int, index: int, cell: occ.OccurrenceFoldCell) -> BooleanCubeChart:
    outcomes = occ.quotient_outcome_table(cell.state, cell.proposals)
    degree = cell.degree
    return of._seal(BooleanCubeChart(
        m, degree, index, cell.state, cell.proposals,
        tuple((row.subset, row.state) for row in outcomes),
        tuple((2 ** (degree - face_degree)) * comb(degree, face_degree)
              for face_degree in range(degree + 1)),
        _identity_gram(degree), degree, degree,
        len({row.state for row in outcomes}) == 2 ** degree,
        True, "",
    ))


def _forward_matroid_link(block_count: int) -> ForwardMatroidLink:
    state = tuple(range(block_count))
    axes = tuple(combinations(range(block_count), 2))
    supported_edges = tuple(
        pair for pair in combinations(axes, 2)
        if occ.boolean_independent(state, pair)
    )
    supported_triangles = tuple(
        triple for triple in combinations(axes, 3)
        if occ.boolean_independent(state, triple)
    )
    supported_edge_set = {frozenset(pair) for pair in supported_edges}
    cliques = tuple(
        triple for triple in combinations(axes, 3)
        if all(frozenset(pair) in supported_edge_set
               for pair in combinations(triple, 2))
    )
    triangle_set = set(supported_triangles)
    missing = tuple(triple for triple in cliques if triple not in triangle_set)
    return of._seal(ForwardMatroidLink(
        block_count, axes, len(axes), len(supported_edges),
        len(supported_triangles), len(cliques), missing, True, "",
    ))


def _occurrence_edges(
    complex_: occ.OccurrenceFoldComplex,
) -> tuple[
    tuple[tuple[int, int, int], ...],
    tuple[tuple[State, State], ...],
    dict[frozenset[State], int],
]:
    vertex_index = {
        (cell.state, cell.proposals): index
        for index, cell in enumerate(complex_.cells[0])
    }
    graph_edges = []
    state_ends = []
    by_ends: dict[frozenset[State], int] = {}
    edge_cells = complex_.cells[1] if len(complex_.cells) > 1 else ()
    for token, cell in enumerate(edge_cells):
        boundary = occ.cell_boundary(cell)
        source_cell = next(row for row, coefficient in boundary if coefficient == -1)
        target_cell = next(row for row, coefficient in boundary if coefficient == 1)
        source = vertex_index[(source_cell.state, source_cell.proposals)]
        target = vertex_index[(target_cell.state, target_cell.proposals)]
        graph_edges.append((token, source, target))
        state_ends.append((source_cell.state, target_cell.state))
        key = frozenset((source_cell.state, target_cell.state))
        if key in by_ends:
            raise AssertionError("occurrence state graph unexpectedly has parallel endpoints")
        by_ends[key] = token
    return tuple(graph_edges), tuple(state_ends), by_ends


def _cube_corner_germs(
    cell: occ.OccurrenceFoldCell,
    state_ends: tuple[tuple[State, State], ...],
    edge_by_ends: dict[frozenset[State], int],
) -> tuple[tuple[State, tuple[Germ, ...]], ...]:
    outcome = {
        frozenset(row.subset): row.state
        for row in occ.quotient_outcome_table(cell.state, cell.proposals)
    }
    rows = []
    for subset, state in sorted(outcome.items(), key=lambda row: (len(row[0]), tuple(row[0]))):
        germs = []
        for axis in range(cell.degree):
            neighbor_subset = subset ^ frozenset((axis,))
            neighbor = outcome[neighbor_subset]
            token = edge_by_ends[frozenset((state, neighbor))]
            source, target = state_ends[token]
            if state == source:
                direction = "out"
            elif state == target:
                direction = "in"
            else:
                raise AssertionError("edge germ endpoint mismatch")
            germs.append((token, direction))
        rows.append((state, tuple(sorted(germs))))
    return tuple(rows)


def _occurrence_corner_audit(
    complex_: occ.OccurrenceFoldComplex,
) -> OccurrenceCornerAudit:
    _graph_edges, state_ends, edge_by_ends = _occurrence_edges(complex_)
    germs: dict[State, set[Germ]] = defaultdict(set)
    for token, (source, target) in enumerate(state_ends):
        germs[source].add((token, "out"))
        germs[target].add((token, "in"))
    square_rows: dict[State, dict[tuple[Germ, Germ], list[tuple[int, int]]]] = defaultdict(
        lambda: defaultdict(list)
    )
    triangle_rows: dict[
        State, dict[tuple[Germ, Germ, Germ], list[tuple[int, int]]]
    ] = defaultdict(lambda: defaultdict(list))
    for index, cell in enumerate(complex_.cells[2] if len(complex_.cells) > 2 else ()):
        for corner, (state, corner_germs) in enumerate(
            _cube_corner_germs(cell, state_ends, edge_by_ends)
        ):
            square_rows[state][corner_germs].append((index, corner))
    for index, cell in enumerate(complex_.cells[3] if len(complex_.cells) > 3 else ()):
        for corner, (state, corner_germs) in enumerate(
            _cube_corner_germs(cell, state_ends, edge_by_ends)
        ):
            triangle_rows[state][corner_germs].append((index, corner))
    profiles = []
    for state in sorted(cell.state for cell in complex_.cells[0]):
        state_germs = tuple(sorted(germs[state]))
        supported_edges = set(square_rows[state])
        supported_triangles = set(triangle_rows[state])
        cliques3 = tuple(
            triple for triple in combinations(state_germs, 3)
            if all(tuple(sorted(pair)) in supported_edges
                   for pair in combinations(triple, 2))
        )
        missing3 = tuple(triple for triple in cliques3
                         if triple not in supported_triangles)
        cliques4 = tuple(
            quadruple for quadruple in combinations(state_germs, 4)
            if all(tuple(sorted(pair)) in supported_edges
                   for pair in combinations(quadruple, 2))
        )
        shells = tuple(
            quadruple for quadruple in cliques4
            if all(tuple(sorted(triple)) in supported_triangles
                   for triple in combinations(quadruple, 3))
        )
        profiles.append(of._seal(CornerStateProfile(
            state, len(set(state)), len(state_germs), len(supported_edges),
            len(supported_triangles), len(cliques3), len(missing3),
            len(cliques4), len(shells),
            sum(len(rows) - 1 for rows in square_rows[state].values()),
            sum(len(rows) - 1 for rows in triangle_rows[state].values()), "",
        )))
    return of._seal(OccurrenceCornerAudit(
        2 * (len(complex_.cells[1]) if len(complex_.cells) > 1 else 0),
        sum(len(rows) for by_state in square_rows.values() for rows in by_state.values()),
        sum(len(by_state) for by_state in square_rows.values()),
        sum(len(rows) - 1 for by_state in square_rows.values()
            for rows in by_state.values()),
        sum(len(rows) for by_state in triangle_rows.values() for rows in by_state.values()),
        sum(len(by_state) for by_state in triangle_rows.values()),
        sum(len(rows) - 1 for by_state in triangle_rows.values()
            for rows in by_state.values()),
        sum(row.k3_cliques for row in profiles),
        sum(row.missing_triangles for row in profiles),
        sum(row.k4_cliques for row in profiles),
        sum(row.open_tetrahedron_shells for row in profiles),
        tuple(profiles), True, "",
    ))


def _occurrence_hodge(
    complex_: occ.OccurrenceFoldComplex,
    work138_report: w138.Work138OccurrenceFiberReport,
) -> HodgeSector:
    from sage.all import ZZ, matrix

    boundaries = tuple(matrix(ZZ, rows) for rows in complex_.boundaries)
    if complex_.m == 3:
        return _hodge_sector(
            "work141/occurrence/P3/hodge", complex_.chain_ranks, boundaries,
            distinguished_degree=2,
            distinguished_entries=((0, 1), (1, -1), (2, 1)),
        )
    if complex_.m == 4:
        return _hodge_sector(
            "work141/occurrence/P4/hodge", complex_.chain_ranks, boundaries,
            distinguished_degree=2,
            distinguished_entries=work138_report.torsion.cycle_entries,
            integral_torsion_order=2,
        )
    return _hodge_sector(
        f"work141/occurrence/P{complex_.m}/hodge",
        complex_.chain_ranks, boundaries,
    )


def _p4_open_four_shells(
    complex_: occ.OccurrenceFoldComplex,
) -> tuple[OpenFourShell, ...]:
    source = (0, 1, 2, 3)
    axes = tuple(combinations(range(4), 2))
    admitted_q3 = {
        (cell.state, cell.proposals) for cell in complex_.cells[3]
    }
    admitted_q4 = set(
        (cell.state, cell.proposals)
        for cell in (complex_.cells[4] if len(complex_.cells) > 4 else ())
    )
    result = []
    for quadruple in combinations(axes, 4):
        if not all(occ.boolean_independent(source, triple)
                   for triple in combinations(quadruple, 3)):
            continue
        if occ.boolean_independent(source, quadruple):
            continue
        table = occ.quotient_outcome_table(source, quadruple)
        merged = next(row.state for row in table if len(row.subset) == 4)
        result.append(of._seal(OpenFourShell(
            source, quadruple, len(table), len({row.state for row in table}),
            merged, sum(row.state == merged for row in table),
            all((source, tuple(triple)) in admitted_q3
                for triple in combinations(quadruple, 3)),
            (source, quadruple) in admitted_q4, "",
        )))
    return tuple(result)


def _build_occurrence_arity(
    m: int,
    forward_links: tuple[ForwardMatroidLink, ...],
    work138_report: w138.Work138OccurrenceFiberReport,
) -> OccurrenceArityGeometry:
    complex_ = occ.occurrence_fold_complex(m)
    graph_edges, _state_ends, _edge_by_ends = _occurrence_edges(complex_)
    directed, _directed_pairs = _graph_metric(
        f"work141/occurrence/P{m}/directed", complex_.chain_ranks[0],
        graph_edges, directed=True,
    )
    undirected, _undirected_pairs = _graph_metric(
        f"work141/occurrence/P{m}/undirected", complex_.chain_ranks[0],
        graph_edges, directed=False,
    )
    charts = tuple(
        _occurrence_chart(m, index, cell)
        for degree_cells in complex_.cells
        for index, cell in enumerate(degree_cells)
    )
    block_census = tuple(sorted(Counter(
        len(set(cell.state)) for cell in complex_.cells[0]
    ).items()))
    missing_forward = sum(
        count * len(forward_links[blocks - 1].missing_triangle_axes)
        for blocks, count in block_census
    )
    adapter = opa.occurrence_partition_adapter(m)
    return of._seal(OccurrenceArityGeometry(
        m, complex_.chain_ranks, charts,
        len(complex_.cells[2]) if len(complex_.cells) > 2 else 0,
        len(complex_.cells[3]) if len(complex_.cells) > 3 else 0,
        block_census, directed, undirected, missing_forward,
        _occurrence_corner_audit(complex_),
        _p4_open_four_shells(complex_) if m == 4 else (),
        _occurrence_hodge(complex_, work138_report), adapter.digest, True, "",
    ))


def _occurrence_controls() -> OccurrenceNegativeControls:
    triangle_axes = ((0, 1), (0, 2), (1, 2))
    duplicate_axes = ((0, 1), (0, 1))
    triangle = occ.quotient_outcome_table((0, 1, 2), triangle_axes)
    duplicate = occ.quotient_outcome_table((0, 1), duplicate_axes)
    return of._seal(OccurrenceNegativeControls(
        triangle_axes, len(triangle), len({row.state for row in triangle}),
        occ.boolean_independent((0, 1, 2), triangle_axes),
        duplicate_axes, len(duplicate), len({row.state for row in duplicate}),
        occ.boolean_independent((0, 1), duplicate_axes), "",
    ))


def _build_occurrence_geometry() -> OccurrenceUnitGeometry:
    report138 = w138.build_work138_occurrence_fiber_report()
    forward_links = tuple(_forward_matroid_link(blocks) for blocks in range(1, 5))
    arities = tuple(
        _build_occurrence_arity(m, forward_links, report138) for m in range(1, 5)
    )
    p4 = arities[3]
    return of._seal(OccurrenceUnitGeometry(
        arities, forward_links, _occurrence_controls(), report138.digest,
        p4.hodge.distinguished_cycle_norm_squared,
        p4.hodge.distinguished_integral_torsion_order,
        p4.hodge.distinguished_rational_class_zero,
        all(chart.boolean_outcomes_distinct and chart.admitted_occurrence_cell
            for row in arities for chart in row.charts),
        True, "",
    ))


def _build_arm_lineage_geometry() -> ArmLineageGeometry:
    report = w137.build_work137_path_self_witnessing_report()
    control = report.work44_control
    scope = control.scope
    vertex_index = {vertex: index for index, vertex in enumerate(scope.vertices)}
    edge_rows = tuple(
        (token, vertex_index[source], vertex_index[target])
        for token, (source, target) in enumerate(scope.edges)
    )
    metric, pairs = _graph_metric(
        "work141/work137/work44-arm-lineage", len(scope.vertices),
        edge_rows, directed=True,
    )
    failures = control.reach_only_pairs
    failure_distances = tuple(sorted(Counter(
        (pairs.get((vertex_index[source], vertex_index[target]))
         or pairs[(vertex_index[target], vertex_index[source])])[0]
        for source, target in failures
    ).items()))
    return of._seal(ArmLineageGeometry(
        report.digest, control.upstream_adapter_digest, metric,
        len(scope.reachable_ordered_pairs), control.source_codisplay_pair_count,
        all(ways == 1 for _distance, ways in pairs.values()), failures,
        failure_distances, False, False, "",
    ))


def _build_parity_shadow() -> ParityCandidateShadow:
    report = w136.build_work136_joint_display_report()
    converse = w137.build_work137_path_self_witnessing_report().converse_control
    even = report.even
    odd = report.odd
    labels = tuple(sorted({row for pair, count in even.pair_table if count
                           for row in pair}))
    edges = tuple(pair for pair, count in even.pair_table if count)
    triangle_cliques = tuple(row.classes for row in even.triangles)
    even_lifted = even.complete_display_support
    odd_lifted = odd.complete_display_support
    comparison = report.comparison
    return of._seal(ParityCandidateShadow(
        report.digest, labels, "K2,2,2", edges, triangle_cliques,
        even_lifted, odd_lifted, comparison.jointly_admitted_each,
        comparison.certified_lineage_phantoms_each,
        (len(labels), len(edges), len(even_lifted)),
        ((1, ()), (3, ()), (0, ())),
        (12, 12, 4), 4, ((4, ()), (0, ()), (0, ())),
        converse.source_complete_path_count,
        converse.terminal_complete_path_count,
        len(converse.added_complete_paths), len(converse.added_terminal_paths),
        False, False, "",
    ))


def _build_colored_interval_shadow() -> ColoredIntervalShadow:
    report = w132.build_work132_occurrence_context_report()
    candidate = report.colored_candidate
    axes = tuple(row[0] for row in candidate.typed_profile[:4])
    return of._seal(ColoredIntervalShadow(
        report.digest, len(candidate.states), axes, len(axes), 32, 24, 8, 1,
        candidate.p4_same_coordinate_obligation_passes,
        report.positive_contextual_p4_adapters > 0, False, "",
    ))


def _sealed_tree(value: object) -> bool:
    if is_dataclass(value):
        if not hasattr(value, "digest") or not of._seal_valid(value, type(value)):
            return False
        return all(
            field.name == "digest" or _sealed_tree(getattr(value, field.name))
            for field in fields(value)
        )
    if type(value) is tuple:
        return all(_sealed_tree(item) for item in value)
    return True


@lru_cache(maxsize=1)
def _assemble() -> Work141UnitOperationGeometryReport:
    return of._seal(Work141UnitOperationGeometryReport(
        WORK141_IDENTIFIER, SOURCE_PINS, _build_work44_geometry(),
        _build_occurrence_geometry(), _build_arm_lineage_geometry(),
        _build_parity_shadow(), _build_colored_interval_shadow(), False,
        (
            "the frozen Work44 edge-token graph and P1--P4 occurrence state graphs carry exact unit shortest-path metrics and geodesic counts",
            "the 35 literal Work44 Q2 diagrams and all admitted occurrence cells carry their displayed unit orthogonal cube charts",
            "duplicate-aware full corner links, forward graphic-matroid links, and all stated missing-simplex defects are exhaustive in the frozen ranges",
            "unit-weight rational Hodge Laplacians realize the stated Work44 sectors and P1--P4 nullities",
            "the Work137 Work44-arm metric has the exact 47 recorded geodesic lift failures",
        ),
        (
            "square-shaped Work44 cells are not reclassified as the six disjoint-independence cells",
            "duplicate Work44 corner incidences are not collapsed into a regular cube complex, so no CAT(0) link criterion is applied",
            "the formal Work139 Cech filler is recorded but is not imported as a native cell or metric-link filler",
            "the Work136 parity support remains a candidate shadow, not a native operation complex or cubical metric",
            "the Work132 conditional (P2)^4 candidate supplies four interval metrics but no cross-axis square, cube, or four-cube metric",
            "no Work2 carrier, metric, Hodge structure, or comparison is imported",
        ), "",
    ))


def build_work141_unit_operation_geometry_report() -> Work141UnitOperationGeometryReport:
    report = _assemble()
    if not verify_work141_unit_operation_geometry_report(report, replay_sources=False):
        raise AssertionError("invalid Work141 unit-operation-geometry report")
    return report


def _profile_signature(row: CornerStateProfile) -> tuple[int, ...]:
    return (
        row.block_count, row.germ_vertices, row.supported_edges,
        row.supported_triangles, row.k3_cliques, row.missing_triangles,
        row.k4_cliques, row.open_tetrahedron_shells,
        row.duplicate_edge_excess, row.duplicate_triangle_excess,
    )


def verify_work141_unit_operation_geometry_report(
    report: object, *, replay_sources: bool = False,
) -> bool:
    def check() -> bool:
        if not (
            type(report) is Work141UnitOperationGeometryReport
            and _sealed_tree(report) and report == _assemble()
            and report.identifier == WORK141_IDENTIFIER
            and report.source_pins == SOURCE_PINS
            and (not replay_sources or _pins_valid(report.source_pins))
            and not report.work2_imported
            and len(report.promoted_claims) == 5
            and len(report.retained_nonclaims) == 6
            and (not EXPECTED_REPORT_DIGEST
                 or report.digest == EXPECTED_REPORT_DIGEST)
        ):
            return False

        work44 = report.work44
        if not (
            (work44.vertex_count, work44.edge_token_count, work44.native_cell_count)
                == (50, 111, 83)
            and work44.directed_metric.distance_census
                == ((1, 81), (2, 81), (3, 55), (4, 6))
            and work44.directed_metric.geodesic_multiplicity_census
                == ((1, 92), (2, 78), (3, 13), (4, 20), (6, 20))
            and work44.undirected_metric.distance_census
                == ((1, 81), (2, 384), (3, 398), (4, 228),
                    (5, 104), (6, 30))
            and work44.directed_metric.edge_tokens_retained
            and work44.undirected_metric.edge_tokens_retained
            and work44.cell_shapes.route_shape_census
                == (((1, 1), 33), ((1, 3), 5), ((2, 1), 9),
                    ((2, 2), 35), ((3, 1), 1))
            and work44.cell_shapes.literal_q2_count == 35
            and work44.cell_shapes.disjoint_independence_cell_ids
                == (31, 32, 42, 44, 50, 55)
            and work44.cell_shapes.disjoint_independence_count == 6
            and work44.cell_shapes.overlap_square_count == 29
            and work44.cell_shapes.square_shape_distinct_from_disjoint_independence
            and all(
                chart.gram_matrix == ((1, 0), (0, 1))
                and chart.square_shape and chart.characteristic_square_embedded
                and chart.combinatorial_diameter == 2
                and chart.euclidean_diameter_squared == 2
                for chart in work44.cell_shapes.literal_q2_charts
            )
            and work44.forward_link.direction_count == 111
            and work44.forward_link.supported_link_edge_count == 35
            and len(work44.forward_link.clique_defects) == 1
            and work44.forward_link.distinguished_v4_defect.vertex == 4
            and work44.forward_link.distinguished_v4_defect.direction_edge_tokens
                == (10, 11, 12)
            and work44.forward_link.distinguished_v4_defect.supported_link_edges
                == ((10, 11, 8), (10, 12, 9), (11, 12, 10))
            and not work44.forward_link.distinguished_v4_defect.native_cube_present
            and work44.forward_link.native_three_cube_count == 0
            and (
                work44.corner_link.germ_count,
                work44.corner_link.square_corner_incidence_count,
                work44.corner_link.supported_link_edge_count,
                work44.corner_link.duplicate_incidence_excess,
                work44.corner_link.k3_clique_count,
                len(work44.corner_link.missing_triangle_defects),
            ) == (222, 140, 107, 33, 12, 12)
            and len(work44.corner_link.duplicate_groups) == 26
            and work44.corner_link.supported_link_triangle_count == 0
            and not work44.corner_link.regular_cube_complex
            and not work44.corner_link.cat0_link_criterion_applicable
            and work44.full_native_hodge.laplacian_ranks == (49, 111, 62)
            and work44.full_native_hodge.laplacian_nullities == (1, 0, 21)
            and work44.square_sector_hodge.laplacian_nullities == (1, 28, 1)
            and work44.disjoint_sector_hodge.laplacian_nullities == (1, 56, 0)
            and work44.missing_filler.work139_report_digest
                == ndc.EXPECTED_REPORT_DIGEST
            and work44.missing_filler.simplex_vertices == (11, 20, 10)
            and (work44.missing_filler.first_edge,
                 work44.missing_filler.second_edge,
                 work44.missing_filler.direct_edge) == (27, 46, 29)
            and work44.missing_filler.signed_boundary == (28, 47, -30)
            and work44.missing_filler.matching_native_cell_ids == ()
            and work44.missing_filler.comparison_cell_ids == (23, 24)
            and work44.missing_filler.comparison_boundaries
                == ((28, 46, -30), (29, 46, -30))
            and work44.missing_filler.comparison_boundaries_distinct
            and work44.missing_filler.same_endpoint_image
            and work44.missing_filler.generated_cech_filler_present
            and not work44.missing_filler.native_filler_present
            and work44.native_vs_declared_boundary_preserved
        ):
            return False

        occurrence = report.occurrence
        arities = occurrence.arities
        if not (
            tuple(row.m for row in arities) == (1, 2, 3, 4)
            and tuple(row.chain_ranks for row in arities)
                == ((1,), (2, 1), (5, 6, 3), (15, 31, 33, 16))
            and tuple(row.q2_chart_count for row in arities) == (0, 0, 3, 33)
            and tuple(row.q3_chart_count for row in arities) == (0, 0, 0, 16)
            and tuple(row.state_block_count_census for row in arities) == (
                ((1, 1),), ((1, 1), (2, 1)),
                ((1, 1), (2, 3), (3, 1)),
                ((1, 1), (2, 7), (3, 6), (4, 1)),
            )
            and tuple(row.directed_metric.distance_census for row in arities)
                == ((), ((1, 1),), ((1, 6), (2, 1)),
                    ((1, 31), (2, 13), (3, 1)))
            and tuple(row.directed_metric.geodesic_multiplicity_census
                      for row in arities)
                == ((), ((1, 1),), ((1, 6), (3, 1)),
                    ((1, 31), (2, 3), (3, 10), (18, 1)))
            and tuple(row.undirected_metric.distance_census for row in arities)
                == ((), ((1, 1),), ((1, 6), (2, 4)),
                    ((1, 31), (2, 49), (3, 25)))
            and tuple(row.forward_missing_triangle_count for row in arities)
                == (0, 0, 1, 10)
            and all(
                chart.local_f_vector
                    == tuple(2 ** (chart.degree - degree) * comb(chart.degree, degree)
                             for degree in range(chart.degree + 1))
                and chart.gram_matrix == _identity_gram(chart.degree)
                and chart.combinatorial_diameter == chart.degree
                and chart.euclidean_diameter_squared == chart.degree
                and chart.boolean_outcomes_distinct
                and chart.admitted_occurrence_cell
                for row in arities for chart in row.charts
            )
            and tuple(
                (row.vertex_count, row.edge_count, row.supported_triangle_count,
                 row.k3_clique_count, len(row.missing_triangle_axes))
                for row in occurrence.forward_links_by_block_count
            ) == ((0, 0, 0, 0, 0), (1, 0, 0, 0, 0),
                  (3, 3, 0, 1, 1), (6, 15, 16, 20, 4))
            and all(row.graphic_forest_policy
                    for row in occurrence.forward_links_by_block_count)
        ):
            return False

        p3_corner = arities[2].corner_link
        p4_corner = arities[3].corner_link
        p4_profiles = Counter(_profile_signature(row)
                              for row in p4_corner.state_profiles)
        if not (
            (
                p3_corner.germ_count, p3_corner.square_corner_incidence_count,
                p3_corner.supported_edge_count, p3_corner.duplicate_edge_excess,
                p3_corner.k3_clique_count, p3_corner.missing_triangle_count,
            ) == (12, 12, 9, 3, 2, 2)
            and (
                p4_corner.germ_count, p4_corner.square_corner_incidence_count,
                p4_corner.supported_edge_count, p4_corner.duplicate_edge_excess,
                p4_corner.cube_corner_incidence_count,
                p4_corner.supported_triangle_count,
                p4_corner.duplicate_triangle_excess, p4_corner.k3_clique_count,
                p4_corner.missing_triangle_count, p4_corner.k4_clique_count,
                p4_corner.open_tetrahedron_shell_count,
            ) == (62, 132, 102, 30, 128, 65, 63, 85, 20, 38, 4)
            and p4_profiles == Counter({
                (1, 7, 18, 16, 22, 6, 13, 1, 0, 0): 1,
                (2, 4, 6, 3, 4, 1, 1, 0, 3, 6): 4,
                (2, 3, 3, 1, 1, 0, 0, 0, 2, 3): 3,
                (3, 4, 6, 3, 4, 1, 1, 0, 2, 5): 6,
                (4, 6, 15, 16, 20, 4, 15, 3, 0, 0): 1,
            })
            and len(arities[3].open_four_shells) == 3
            and all(
                shell.subset_count == 16
                and shell.distinct_outcome_count == 12
                and shell.all_merged_outcome == (0, 0, 0, 0)
                and shell.all_merged_multiplicity == 5
                and shell.all_four_q3_faces_present
                and not shell.admitted_q4_cell_present
                for shell in arities[3].open_four_shells
            )
            and tuple(row.hodge.laplacian_nullities for row in arities)
                == ((1,), (1, 0), (1, 0, 1), (1, 0, 0, 0))
            and arities[2].hodge.distinguished_cycle_entries
                == ((0, 1), (1, -1), (2, 1))
            and arities[2].hodge.distinguished_cycle_norm_squared == 3
            and arities[2].hodge.distinguished_cycle_closed
            and arities[2].hodge.distinguished_cycle_harmonic
            and not arities[2].hodge.distinguished_rational_class_zero
            and arities[3].hodge.distinguished_cycle_entries
                == ((12, 1), (13, -1), (14, 1))
            and arities[3].hodge.distinguished_cycle_norm_squared == 3
            and arities[3].hodge.distinguished_cycle_closed
            and not arities[3].hodge.distinguished_cycle_harmonic
            and arities[3].hodge.distinguished_rational_class_zero
            and arities[3].hodge.distinguished_integral_torsion_order == 2
            and occurrence.controls.triangle_subset_count == 8
            and occurrence.controls.triangle_distinct_outcomes == 5
            and not occurrence.controls.triangle_admitted
            and occurrence.controls.duplicate_subset_count == 4
            and occurrence.controls.duplicate_distinct_outcomes == 2
            and not occurrence.controls.duplicate_admitted
            and occurrence.p4_torsion_cycle_norm_squared == 3
            and occurrence.p4_torsion_order == 2
            and occurrence.p4_rational_harmonic_class_zero
            and occurrence.admitted_cells_are_local_boolean_cubes
            and occurrence.adapter_is_not_native_identity
        ):
            return False

        arm = report.work137_arm
        parity = report.work136_parity
        colored = report.work132_colored
        return (
            (arm.metric.vertex_count, arm.metric.edge_token_count,
             arm.strict_reachable_pair_count, arm.source_arm_endpoint_pair_count)
                == (111, 71, 124, 77)
            and arm.metric.distance_census
                == ((1, 71), (2, 35), (3, 13), (4, 5))
            and arm.metric.geodesic_multiplicity_census == ((1, 124),)
            and arm.geodesics_unique
            and len(arm.geodesic_lift_failure_pairs) == 47
            and arm.geodesic_lift_failure_distance_census
                == ((2, 29), (3, 13), (4, 5))
            and not arm.exact_geodesic_lift_property
            and not arm.lineage_metric_is_native_cubical_metric
            and parity.labels == ("A0", "A1", "B0", "B1", "C0", "C1")
            and parity.graph_kind == "K2,2,2"
            and len(parity.candidate_edges) == 12
            and len(parity.triangle_cliques) == 8
            and parity.each_parity_lifted_count == 4
            and parity.each_parity_missing_count == 4
            and parity.raw_support_f_vector == (6, 12, 4)
            and parity.raw_support_homology == ((1, ()), (3, ()), (0, ()))
            and parity.occurrence_nerve_f_vector == (12, 12, 4)
            and parity.occurrence_nerve_component_count == 4
            and parity.occurrence_nerve_homology
                == ((4, ()), (0, ()), (0, ()))
            and (parity.source_abc_geodesic_words,
                 parity.terminal_abc_geodesic_words,
                 parity.missing_abc_geodesic_words,
                 parity.missing_with_collar_interval_records) == (4, 8, 4, 16)
            and not parity.native_operation_complex
            and not parity.native_cubical_metric
            and colored.static_corner_state_count == 16
            and colored.differently_typed_axes == ("x", "log", "y", "add")
            and colored.interval_metric_count == 4
            and (colored.would_be_four_cube_edges,
                 colored.absent_cross_axis_squares,
                 colored.absent_cross_axis_cubes,
                 colored.absent_four_cube) == (32, 24, 8, 1)
            and not colored.same_coordinate_family
            and not colored.cross_axis_cells_supplied
            and not colored.native_four_cube_metric
        )
    return _fails_closed(check)


def _attack_replace(
    report: Work141UnitOperationGeometryReport, field: str, value: object,
) -> bool:
    try:
        mutated = of._seal(replace(report, **{field: value, "digest": ""}))
    except (TypeError, ValueError):
        return True
    return not verify_work141_unit_operation_geometry_report(mutated)


def focused_attacks(
    report: Work141UnitOperationGeometryReport,
) -> tuple[bool, ...]:
    bad_forward = of._seal(replace(
        report.work44.forward_link, direction_count=55, digest="",
    ))
    bad_corner = of._seal(replace(
        report.work44.corner_link, germ_count=126, digest="",
    ))
    bad_regular = of._seal(replace(
        report.work44.corner_link, regular_cube_complex=True,
        cat0_link_criterion_applicable=True, digest="",
    ))
    bad_filler = of._seal(replace(
        report.work44.missing_filler, generated_cech_filler_present=False,
        digest="",
    ))
    work44_forward = of._seal(replace(
        report.work44, forward_link=bad_forward, digest="",
    ))
    work44_corner = of._seal(replace(
        report.work44, corner_link=bad_corner, digest="",
    ))
    work44_regular = of._seal(replace(
        report.work44, corner_link=bad_regular, digest="",
    ))
    work44_filler = of._seal(replace(
        report.work44, missing_filler=bad_filler, digest="",
    ))
    bad_p4_hodge = of._seal(replace(
        report.occurrence.arities[3].hodge,
        distinguished_cycle_harmonic=True,
        distinguished_rational_class_zero=False, digest="",
    ))
    bad_p4 = of._seal(replace(
        report.occurrence.arities[3], hodge=bad_p4_hodge, digest="",
    ))
    bad_occurrence = of._seal(replace(
        report.occurrence,
        arities=report.occurrence.arities[:3] + (bad_p4,), digest="",
    ))
    bad_arm = of._seal(replace(
        report.work137_arm, exact_geodesic_lift_property=True, digest="",
    ))
    bad_parity = of._seal(replace(
        report.work136_parity, native_cubical_metric=True, digest="",
    ))
    bad_colored = of._seal(replace(
        report.work132_colored, cross_axis_cells_supplied=True,
        native_four_cube_metric=True, digest="",
    ))
    return (
        _attack_replace(report, "identifier", "forged"),
        _attack_replace(report, "source_pins", report.source_pins[:-1]),
        _attack_replace(report, "work44", work44_forward),
        _attack_replace(report, "work44", work44_corner),
        _attack_replace(report, "work44", work44_regular),
        _attack_replace(report, "work44", work44_filler),
        _attack_replace(report, "occurrence", bad_occurrence),
        _attack_replace(report, "work137_arm", bad_arm),
        _attack_replace(report, "work136_parity", bad_parity),
        _attack_replace(report, "work132_colored", bad_colored),
        _attack_replace(report, "work2_imported", True),
        _attack_replace(report, "retained_nonclaims", ()),
    )


def self_check(*, replay_sources: bool = True) -> Work141UnitOperationGeometryReport:
    report = build_work141_unit_operation_geometry_report()
    if not verify_work141_unit_operation_geometry_report(
        report, replay_sources=replay_sources,
    ):
        raise AssertionError("Work141 unit-operation-geometry self-check failed")
    if not all(focused_attacks(report)):
        raise AssertionError("Work141 focused mutation attack was accepted")
    return report
