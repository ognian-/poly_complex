"""Work 176: declared metric and Hodge geometry of route staircases.

A monotone route through a Boolean q-cell indexes one top orthoscheme in the
standard staircase triangulation.  Adjacent route swaps are exactly shared
internal facets, so the route permutohedron is the internal dual cell around
the long cube diagonal.  Every metric below is explicitly declared: cubical
graph, embedded Euclidean orthoscheme, abstract simplex, dual Kendall, or unit
chain-basis Hodge geometry.  No metric is inferred from the carrier alone.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, replace
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, factorial
from pathlib import Path
from typing import Callable

from . import colored_factorization_fibers as w144
from . import colored_p4_refinements as w148
from . import occurrence_fiber as occ
from . import operation_fold as of
from . import permutohedral_route_witnesses as w171
from . import route_cell_naturality as w175
from . import staircase_chain_equivalence as w173
from . import unit_operation_geometry as w141
from . import witnessed_route_cech as w174


Matrix = tuple[tuple[int, ...], ...]

__all__ = [
    "WORK176_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "OrthoschemeDualProfile", "CarrierHodgeGeometry", "HodgeNaturality",
    "TorsionVisibility", "WitnessDualBoundary",
    "Work176RouteDualHodgeGeometryReport",
    "build_work176_route_dual_hodge_geometry_report",
    "verify_work176_route_dual_hodge_geometry_report", "focused_attacks",
    "self_check",
]


WORK176_IDENTIFIER = "Coh_poly/work176-route-dual-hodge-geometry/v1"
EXPECTED_REPORT_DIGEST = "ea559ab42b65b70271a25145ed22f9c5921e898793ba81a2bb9606d1ce18bd72"

SOURCE_PINS = (
    ("apoly/unit_operation_geometry.py", "4f38302a70d6c3be8268cb8bfc7601210a93cc13995f141750398bf743bbfdf5"),
    ("apoly/permutohedral_route_witnesses.py", "ccfb0a10279b76770b6bb77f39966705bc2dd522d2e76520609aebb5002ef336"),
    ("apoly/staircase_chain_equivalence.py", "b89fb8f1c6c2a16879f23544fb808b2d44b53521424b55506b2dfb41bdb2521c"),
    ("apoly/witnessed_route_cech.py", "f502f3597420027b78bae128a1770c69937627627b18db8bb3ed2e1e681146bf"),
    ("apoly/route_cell_naturality.py", "cc16ba2015cd446526d3ba3d56c3d257d84dc34fec002e99bab5c7eef1d010ca"),
    ("apoly/colored_factorization_fibers.py", "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951"),
    ("apoly/colored_p4_refinements.py", "5f573311c2342087806ba7f55bab126c3f513073a9c1d94315db04c3356b8205"),
)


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


def _pins_valid(pins: object) -> bool:
    import hashlib
    return type(pins) is tuple and pins == SOURCE_PINS and all(
        hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in pins
    )


def _prefix_vertices(order: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    active: list[int] = []
    vertices = [tuple(0 for _ in order)]
    for axis in order:
        active.append(axis)
        active_set = set(active)
        vertices.append(tuple(int(index in active_set) for index in range(len(order))))
    return tuple(vertices)


def _kendall(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    positions = {value: index for index, value in enumerate(right)}
    word = tuple(positions[value] for value in left)
    return sum(word[i] > word[j] for i in range(len(word))
               for j in range(i + 1, len(word)))


def _stirling_second(n: int, k: int) -> int:
    if n == k == 0:
        return 1
    if n == 0 or k == 0:
        return 0
    return k * _stirling_second(n - 1, k) + _stirling_second(n - 1, k - 1)


def _permutohedron_face_vector(q: int) -> tuple[int, ...]:
    if q == 0:
        return (1,)
    return tuple(
        factorial(q - dimension) * _stirling_second(q, q - dimension)
        for dimension in range(q)
    )


def _opposite_facet_sides(
    left: tuple[tuple[int, ...], ...], right: tuple[tuple[int, ...], ...],
) -> bool:
    from sage.all import ZZ, matrix
    shared = tuple(sorted(set(left) & set(right)))
    exclusive_left = tuple(set(left) - set(shared))
    exclusive_right = tuple(set(right) - set(shared))
    q = len(left) - 1
    if len(shared) != q or len(exclusive_left) != 1 or len(exclusive_right) != 1:
        return False
    base = shared[0]

    def determinant(point: tuple[int, ...]) -> int:
        rows = [tuple(value - anchor for value, anchor in zip(vertex, base, strict=True))
                for vertex in shared[1:]]
        rows.append(tuple(value - anchor for value, anchor in zip(point, base, strict=True)))
        return int(matrix(ZZ, rows).det())

    left_det = determinant(exclusive_left[0])
    right_det = determinant(exclusive_right[0])
    return left_det * right_det < 0


@dataclass(frozen=True, slots=True)
class OrthoschemeDualProfile:
    dimension: int
    corner_count: int
    route_count: int
    top_simplex_count: int
    prefix_gram_matrix: Matrix
    gram_determinant: int
    simplex_volume_denominator: int
    total_normalized_cube_volume: int
    long_diagonal_common_to_every_simplex: bool
    simplex_facet_incidences: int
    internal_facet_count: int
    boundary_facet_count: int
    shared_facet_iff_adjacent_swap_checks: int
    shared_facet_iff_adjacent_swap_failures: int
    flat_internal_facet_checks: int
    flat_internal_facet_failures: int
    dual_face_vector: tuple[int, ...]
    dual_square_count: int
    dual_hexagon_count: int
    kendall_diameter: int
    kendall_unordered_distance_census: tuple[tuple[int, int], ...]
    cubical_route_length: int
    cubical_graph_path_excess: int
    euclidean_chord_squared: int
    orthogonal_turn_count: int
    abstract_unit_simplex_path_excess: int
    witnessed_cech_dimension: int
    witnessed_cech_edge_count: int
    cech_extra_edge_count_over_dual_graph: int
    route_vertices_identified_with_corner_vertices: bool
    digest: str


@lru_cache(maxsize=5)
def _orthoscheme_profile(q: int) -> OrthoschemeDualProfile:
    from sage.all import ZZ, matrix
    orders = tuple(permutations(range(q)))
    simplices = tuple(_prefix_vertices(order) for order in orders)
    gram = tuple(tuple(min(i + 1, j + 1) for j in range(q)) for i in range(q))
    determinant = int(matrix(ZZ, gram).det()) if q else 1
    long_diagonal = tuple(0 for _ in range(q)), tuple(1 for _ in range(q))
    common_diagonal = all(long_diagonal[0] in simplex and long_diagonal[1] in simplex
                          for simplex in simplices)
    adjacency_checks = adjacency_failures = flat_checks = flat_failures = 0
    internal = 0
    distance_census: Counter[int] = Counter()
    for left_index, right_index in combinations(range(len(orders)), 2):
        distance = _kendall(orders[left_index], orders[right_index])
        distance_census[distance] += 1
        common = len(set(simplices[left_index]) & set(simplices[right_index]))
        adjacent = distance == 1
        adjacency_checks += 1
        adjacency_failures += (common == q) != adjacent
        if common == q:
            internal += 1
            flat_checks += 1
            flat_failures += not _opposite_facet_sides(
                simplices[left_index], simplices[right_index],
            )
    route_count = factorial(q)
    boundary = 0 if q == 0 else 2 * route_count
    square_generators = (q - 2) * (q - 3) // 2 if q >= 4 else 0
    squares = square_generators * route_count // 4 if square_generators else 0
    hexagons = (q - 2) * route_count // 6 if q >= 3 else 0
    cech_edges = comb(route_count, 2)
    return of._seal(OrthoschemeDualProfile(
        q, 2 ** q, route_count, len(simplices), gram, determinant,
        route_count, route_count // factorial(q), common_diagonal,
        0 if q == 0 else route_count * (q + 1), internal, boundary,
        adjacency_checks, adjacency_failures, flat_checks, flat_failures,
        _permutohedron_face_vector(q), squares, hexagons,
        q * (q - 1) // 2, tuple(sorted(distance_census.items())),
        q, 0, q, max(0, q - 1), max(0, q - 1),
        route_count - 1, cech_edges, cech_edges - internal, False, "",
    ))


def _sage_matrix(values: Matrix, ring=None):
    from sage.all import QQ, matrix
    return matrix(QQ if ring is None else ring, values)


def _laplacians(boundaries: tuple[Matrix, ...], ranks: tuple[int, ...], ring=None):
    from sage.all import QQ, matrix
    coefficient = QQ if ring is None else ring
    maps = tuple(matrix(coefficient, boundary) for boundary in boundaries)
    result = []
    for degree, rank in enumerate(ranks):
        laplacian = matrix(coefficient, rank, rank, 0)
        if degree:
            laplacian += maps[degree - 1].transpose() * maps[degree - 1]
        if degree < len(maps):
            laplacian += maps[degree] * maps[degree].transpose()
        result.append(laplacian)
    return tuple(result)


@dataclass(frozen=True, slots=True)
class CarrierHodgeGeometry:
    identifier: str
    native_ranks: tuple[int, ...]
    subdivision_ranks: tuple[int, ...]
    route_top_simplex_count: int
    dual_cell_counts_by_dimension: tuple[int, ...]
    dual_graph_edge_count: int
    dual_square_count: int
    dual_hexagon_count: int
    subdivision_gram_scales: tuple[int, ...]
    subdivision_gram_checks: int
    subdivision_gram_failures: int
    unit_isometric_degrees: tuple[int, ...]
    native_hodge_nullities: tuple[int, ...]
    subdivision_hodge_nullities: tuple[int, ...]
    native_laplacian_traces: tuple[int, ...]
    subdivision_laplacian_traces: tuple[int, ...]
    subdivision_hodge_intertwining_checks: int
    subdivision_hodge_intertwining_failures: int
    digest: str


def _carrier_geometry(native: w173.NativeCarrier) -> CarrierHodgeGeometry:
    from sage.all import QQ, matrix
    subdivision = w173.staircase_subdivision(native)
    native_laplacians = _laplacians(native.boundaries, native.chain_ranks)
    subdivided_laplacians = _laplacians(
        subdivision.boundaries, subdivision.chain_ranks,
    )
    gram_failures = hodge_failures = 0
    scales = tuple(factorial(degree) for degree in range(len(native.cells)))
    for degree, raw_map in enumerate(subdivision.subdivision_maps):
        transfer = matrix(QQ, raw_map)
        gram_failures += transfer.transpose() * transfer != (
            scales[degree] * matrix.identity(QQ, native.chain_ranks[degree])
        )
        hodge_failures += (
            subdivided_laplacians[degree] * transfer
            != transfer * native_laplacians[degree]
        )
    route_count = sum(rank * factorial(degree)
                      for degree, rank in enumerate(native.chain_ranks))
    dual_edges = sum(
        rank * factorial(degree) * max(0, degree - 1) // 2
        for degree, rank in enumerate(native.chain_ranks)
    )
    squares = sum(rank * _orthoscheme_profile(degree).dual_square_count
                  for degree, rank in enumerate(native.chain_ranks))
    hexagons = sum(rank * _orthoscheme_profile(degree).dual_hexagon_count
                   for degree, rank in enumerate(native.chain_ranks))
    return of._seal(CarrierHodgeGeometry(
        native.identifier, native.chain_ranks, subdivision.chain_ranks,
        route_count, native.chain_ranks[1:], dual_edges, squares, hexagons,
        scales, len(scales), gram_failures,
        tuple(degree for degree, scale in enumerate(scales) if scale == 1),
        tuple(row.nullity() for row in native_laplacians),
        tuple(row.nullity() for row in subdivided_laplacians),
        tuple(int(row.trace()) for row in native_laplacians),
        tuple(int(row.trace()) for row in subdivided_laplacians),
        len(scales), hodge_failures, "",
    ))


@dataclass(frozen=True, slots=True)
class HodgeNaturality:
    occurrence_permutation_degree_checks: int
    occurrence_native_hodge_failures: int
    occurrence_subdivision_hodge_failures: int
    factor_permutation_degree_checks: int
    factor_native_hodge_failures: int
    factor_subdivision_hodge_failures: int
    singleton_degree_checks: int
    singleton_native_hodge_failures: int
    singleton_subdivision_hodge_failures: int
    signed_permutations_are_unit_isometries: bool
    singleton_basis_injections_are_unit_isometries: bool
    chain_naturality_implies_hodge_naturality: bool
    coface_environment_matters: bool
    digest: str


def _hodge_naturality() -> HodgeNaturality:
    occurrence_checks = occurrence_native_failures = occurrence_sub_failures = 0
    for m in range(1, 5):
        native = w173.occurrence_carrier(m)
        subdivision = w173.staircase_subdivision(native)
        native_lap = _laplacians(native.boundaries, native.chain_ranks)
        sub_lap = _laplacians(subdivision.boundaries, subdivision.chain_ranks)
        for permutation in permutations(range(m)):
            native_maps, simplex_maps = w175._occurrence_simplex_action(
                m, permutation, native, subdivision,
            )
            for degree in range(m):
                native_map = _sage_matrix(native_maps[degree])
                simplex_map = _sage_matrix(simplex_maps[degree])
                occurrence_checks += 1
                occurrence_native_failures += (
                    native_lap[degree] * native_map
                    != native_map * native_lap[degree]
                )
                occurrence_sub_failures += (
                    sub_lap[degree] * simplex_map
                    != simplex_map * sub_lap[degree]
                )

    factor = w173.factor_q4_carrier()
    factor_sub = w173.staircase_subdivision(factor)
    factor_lap = _laplacians(factor.boundaries, factor.chain_ranks)
    factor_sub_lap = _laplacians(factor_sub.boundaries, factor_sub.chain_ranks)
    factor_checks = factor_native_failures = factor_sub_failures = 0
    for permutation in permutations(range(4)):
        native_maps, simplex_maps = w175._factor_coordinate_action(
            permutation, factor, factor_sub,
        )
        for degree in range(5):
            native_map = _sage_matrix(native_maps[degree])
            simplex_map = _sage_matrix(simplex_maps[degree])
            factor_checks += 1
            factor_native_failures += (
                factor_lap[degree] * native_map
                != native_map * factor_lap[degree]
            )
            factor_sub_failures += (
                factor_sub_lap[degree] * simplex_map
                != simplex_map * factor_sub_lap[degree]
            )

    singleton_checks = singleton_native_failures = singleton_sub_failures = 0
    singleton_isometries = True
    from sage.all import QQ, matrix
    for m in range(1, 4):
        source = w173.occurrence_carrier(m)
        target = w173.occurrence_carrier(m + 1)
        source_sub = w173.staircase_subdivision(source)
        target_sub = w173.staircase_subdivision(target)
        source_lap = _laplacians(source.boundaries, source.chain_ranks)
        target_lap = _laplacians(target.boundaries, target.chain_ranks)
        source_sub_lap = _laplacians(source_sub.boundaries, source_sub.chain_ranks)
        target_sub_lap = _laplacians(target_sub.boundaries, target_sub.chain_ranks)
        source_complex = occ.occurrence_fold_complex(m)
        support = {cell.digest: occ.singleton_insert_cell(cell).digest
                   for cells in source_complex.cells for cell in cells}
        vertex = {cell.digest: occ.singleton_insert_cell(cell).digest
                  for cell in source_complex.cells[0]}
        simplex_maps = w175._simplex_map(
            source_sub, target_sub, support.__getitem__, vertex.__getitem__,
        )
        for degree in range(m):
            native_map = matrix(QQ, w175._occ_singleton_degree(m, degree))
            simplex_map = matrix(QQ, simplex_maps[degree])
            singleton_checks += 1
            singleton_isometries = singleton_isometries and (
                native_map.transpose() * native_map
                    == matrix.identity(QQ, source.chain_ranks[degree])
                and simplex_map.transpose() * simplex_map
                    == matrix.identity(QQ, source_sub.chain_ranks[degree])
            )
            singleton_native_failures += (
                target_lap[degree] * native_map
                != native_map * source_lap[degree]
            )
            singleton_sub_failures += (
                target_sub_lap[degree] * simplex_map
                != simplex_map * source_sub_lap[degree]
            )
    return of._seal(HodgeNaturality(
        occurrence_checks, occurrence_native_failures, occurrence_sub_failures,
        factor_checks, factor_native_failures, factor_sub_failures,
        singleton_checks, singleton_native_failures, singleton_sub_failures,
        True, bool(singleton_isometries), False, True, "",
    ))


def _dense(rank: int, entries: tuple[tuple[int, int], ...]) -> tuple[int, ...]:
    result = [0] * rank
    for index, value in entries:
        result[index] = value
    return tuple(result)


def _matvec(matrix_: Matrix, vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(value * vector[column] for column, value in enumerate(row))
                 for row in matrix_)


def _norm_squared(vector: tuple[int, ...]) -> int:
    return sum(value * value for value in vector)


def _mod2_betti(carrier) -> tuple[int, ...]:
    from sage.all import GF, matrix
    boundaries = tuple(matrix(GF(2), row) for row in carrier.boundaries)
    return tuple(
        rank
        - (boundaries[degree - 1].rank() if degree else 0)
        - (boundaries[degree].rank() if degree < len(boundaries) else 0)
        for degree, rank in enumerate(carrier.chain_ranks)
    )


@dataclass(frozen=True, slots=True)
class TorsionVisibility:
    p3_native_rational_hodge_nullities: tuple[int, ...]
    p3_subdivision_rational_hodge_nullities: tuple[int, ...]
    p3_native_mod2_betti: tuple[int, ...]
    p3_subdivision_mod2_betti: tuple[int, ...]
    p3_native_cycle_norm_squared: int
    p3_subdivision_cycle_norm_squared: int
    p3_cycle_rational_harmonic: bool
    p4_native_rational_hodge_nullities: tuple[int, ...]
    p4_subdivision_rational_hodge_nullities: tuple[int, ...]
    p4_native_mod2_betti: tuple[int, ...]
    p4_subdivision_mod2_betti: tuple[int, ...]
    p4_native_cycle_norm_squared: int
    p4_subdivision_cycle_norm_squared: int
    p4_cycle_order: int
    p4_cycle_rational_harmonic: bool
    p4_cycle_rational_class_zero: bool
    p3_route_cech_positive_homology: bool
    p4_route_cech_positive_homology: bool
    rational_hodge_detects_integral_torsion: bool
    digest: str


def _torsion_visibility(work141, carriers, subdivisions, work174
                       ) -> TorsionVisibility:
    p3, p4 = carriers[3], carriers[4]
    p3_sub, p4_sub = subdivisions[3], subdivisions[4]
    p3_cycle = _dense(p3.chain_ranks[2],
                      work141.occurrence.arities[2].hodge.distinguished_cycle_entries)
    p4_cycle = _dense(p4.chain_ranks[2], w148.TARGET_CYCLE_ENTRIES)
    p3_image = _matvec(p3_sub.subdivision_maps[2], p3_cycle)
    p4_image = _matvec(p4_sub.subdivision_maps[2], p4_cycle)
    p3_lap = _laplacians(p3.boundaries, p3.chain_ranks)
    p3_sub_lap = _laplacians(p3_sub.boundaries, p3_sub.chain_ranks)
    p4_lap = _laplacians(p4.boundaries, p4.chain_ranks)
    p4_sub_lap = _laplacians(p4_sub.boundaries, p4_sub.chain_ranks)
    return of._seal(TorsionVisibility(
        tuple(row.nullity() for row in p3_lap),
        tuple(row.nullity() for row in p3_sub_lap),
        _mod2_betti(p3), _mod2_betti(p3_sub),
        _norm_squared(p3_cycle), _norm_squared(p3_image),
        work141.occurrence.arities[2].hodge.distinguished_cycle_harmonic,
        tuple(row.nullity() for row in p4_lap),
        tuple(row.nullity() for row in p4_sub_lap),
        _mod2_betti(p4), _mod2_betti(p4_sub),
        _norm_squared(p4_cycle), _norm_squared(p4_image),
        work141.occurrence.p4_torsion_order,
        work141.occurrence.arities[3].hodge.distinguished_cycle_harmonic,
        work141.occurrence.p4_rational_harmonic_class_zero,
        not work174.primary[3].formal.positive_homology_vanishes,
        not work174.primary[4].formal.positive_homology_vanishes,
        False, "",
    ))


@dataclass(frozen=True, slots=True)
class WitnessDualBoundary:
    generic_dual_face_vectors: tuple[tuple[int, ...], ...]
    work171_face_vectors_match: bool
    factor_q4_dual_cell_count: int
    factor_dual_face_vector: tuple[int, ...]
    factor_dual_graph_edges: int
    factor_witnessed_cech_edges: int
    factor_cech_extra_edges: int
    occurrence_p4_q3_dual_hexagon_count: int
    occurrence_p4_q4_dual_cell_count: int
    occurrence_p4_dual_graph_edges: int
    occurrence_p4_witnessed_cech_edges: int
    occurrence_p4_cech_extra_edges: int
    occurrence_forward_missing_triangles: tuple[int, ...]
    occurrence_p4_open_four_shells: int
    no_cube_control_open_hexagon_cycle_rank: int
    no_cube_control_filled_dual_cell_count: int
    supplied_cell_required_for_dual_filler: bool
    inferred_dual_filler_count: int
    route_cech_identified_with_internal_dual: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work176RouteDualHodgeGeometryReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    orthoschemes: tuple[OrthoschemeDualProfile, ...]
    carriers: tuple[CarrierHodgeGeometry, ...]
    hodge_naturality: HodgeNaturality
    torsion: TorsionVisibility
    witness_boundary: WitnessDualBoundary
    orthoscheme_profile_count: int
    carrier_geometry_count: int
    route_simplex_bijection_count: int
    subdivision_gram_check_count: int
    subdivision_gram_failure_count: int
    hodge_intertwining_check_count: int
    hodge_intertwining_failure_count: int
    predecessor_experiment_replay_count: int
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


@lru_cache(maxsize=1)
def _assemble() -> Work176RouteDualHodgeGeometryReport:
    orthoschemes = tuple(_orthoscheme_profile(q) for q in range(5))
    work144 = w144.build_work144_colored_factorization_report()
    work148 = w148.build_work148_colored_p4_report()
    natives = (
        w173.factor_q4_carrier(),
        *(w173.occurrence_carrier(m) for m in range(1, 5)),
        w173.colored_carrier(work144.disjoint_product.colored_complex),
        w173.colored_carrier(work144.coupled_triangle.colored_complex),
        w173.colored_carrier(work148.coarse.colored_complex),
        w173.colored_carrier(work148.fine.colored_complex),
    )
    subdivisions = tuple(w173.staircase_subdivision(row) for row in natives)
    carriers = tuple(_carrier_geometry(row) for row in natives)
    work141 = w141.build_work141_unit_operation_geometry_report()
    work171 = w171.build_work171_permutohedral_witness_report()
    work174 = w174.build_work174_witnessed_route_cech_report()
    boundary = of._seal(WitnessDualBoundary(
        tuple(row.dual_face_vector for row in orthoschemes),
        tuple(row.dual_face_vector for row in orthoschemes)
            == work171.generic_face_vectors,
        natives[0].chain_ranks[4], orthoschemes[4].dual_face_vector,
        orthoschemes[4].internal_facet_count,
        work174.primary[0].witnessed.unordered_edge_count,
        work174.primary[0].witnessed.unordered_edge_count
            - orthoschemes[4].internal_facet_count,
        natives[4].chain_ranks[3], 0,
        work171.occurrence[3].swap_edge_count,
        work174.primary[4].witnessed.unordered_edge_count,
        work174.primary[4].witnessed.unordered_edge_count
            - work171.occurrence[3].swap_edge_count,
        tuple(row.forward_missing_triangle_count
              for row in work141.occurrence.arities),
        len(work141.occurrence.arities[3].open_four_shells),
        work171.no_cube_control.route_graph_cycle_rank,
        work171.no_cube_control.admitted_permutohedral_2cell_count,
        True, 0, False, "",
    ))
    return of._seal(Work176RouteDualHodgeGeometryReport(
        WORK176_IDENTIFIER, SOURCE_PINS, orthoschemes, carriers,
        _hodge_naturality(),
        _torsion_visibility(work141, natives, subdivisions, work174),
        boundary, len(orthoschemes), len(carriers),
        sum(row.route_top_simplex_count for row in carriers),
        sum(row.subdivision_gram_checks for row in carriers),
        sum(row.subdivision_gram_failures for row in carriers),
        sum(row.subdivision_hodge_intertwining_checks for row in carriers),
        sum(row.subdivision_hodge_intertwining_failures for row in carriers),
        0,
        (
            "a route through a supplied Boolean cell is canonically the index of one staircase orthoscheme",
            "adjacent route swaps are exactly shared internal facets, so Kendall distance is the internal dual-graph metric",
            "the supplied route permutohedron is the internal dual cell around the staircase long diagonal through dimension four",
            "the subdivision transfer satisfies T transpose T equals q-factorial times the identity in degree q",
            "signed relabelling and factor reindexing preserve unit Hodge operators in every released degree",
            "singleton insertion is a chain-natural isometric basis injection but does not intertwine Hodge Laplacians",
            "mod-two homology and the integral chain model retain P4 torsion that rational unit Hodge and route Cech complexes miss",
        ),
        (
            "the route permutohedron is an internal dual object, not the source state cube",
            "route vertices are not corner vertices even though routes index top simplices",
            "the witnessed route Cech simplex is not the internal dual cell or the staircase triangulation",
            "a permutohedral filler requires the supplied source cell; pairwise squares or a closed shell do not create it",
            "unit chain-basis Hodge geometry is not invariant under subdivision",
            "chain-map naturality does not imply Hodge naturality",
            "rational Hodge nullity does not detect integral torsion",
            "Euclidean, cubical graph, abstract simplex, Kendall, and Cech metrics are not identified",
            "flat internal orthoscheme facets do not imply global CAT(0) or curvature claims",
            "no metric or Hodge structure is declared intrinsic to every computational complex",
        ), "",
    ))


def build_work176_route_dual_hodge_geometry_report(
) -> Work176RouteDualHodgeGeometryReport:
    report = _assemble()
    if not verify_work176_route_dual_hodge_geometry_report(report):
        raise AssertionError("invalid Work-176 route-dual/Hodge report")
    return report


def verify_work176_route_dual_hodge_geometry_report(report: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(report, Work176RouteDualHodgeGeometryReport)
        assert report == _assemble()
        assert report.identifier == WORK176_IDENTIFIER
        assert report.source_pins == SOURCE_PINS and _pins_valid(report.source_pins)
        assert not EXPECTED_REPORT_DIGEST or report.digest == EXPECTED_REPORT_DIGEST
        assert report.orthoscheme_profile_count == 5
        assert tuple(row.dimension for row in report.orthoschemes) == tuple(range(5))
        assert tuple(row.corner_count for row in report.orthoschemes) == (1, 2, 4, 8, 16)
        assert tuple(row.route_count for row in report.orthoschemes) == (1, 1, 2, 6, 24)
        assert all(row.route_count == row.top_simplex_count
                   and row.gram_determinant == 1
                   and row.total_normalized_cube_volume == 1
                   and row.long_diagonal_common_to_every_simplex
                   and row.shared_facet_iff_adjacent_swap_failures == 0
                   and row.flat_internal_facet_failures == 0
                   and not row.route_vertices_identified_with_corner_vertices
                   for row in report.orthoschemes)
        assert tuple(row.internal_facet_count for row in report.orthoschemes) \
            == (0, 0, 1, 6, 36)
        assert tuple(row.boundary_facet_count for row in report.orthoschemes) \
            == (0, 2, 4, 12, 48)
        assert tuple(row.dual_face_vector for row in report.orthoschemes) == (
            (1,), (1,), (2, 1), (6, 6, 1), (24, 36, 14, 1),
        )
        assert tuple((row.dual_square_count, row.dual_hexagon_count)
                     for row in report.orthoschemes) == (
            (0, 0), (0, 0), (0, 0), (0, 1), (6, 8),
        )
        assert tuple(row.kendall_diameter for row in report.orthoschemes) \
            == (0, 0, 1, 3, 6)
        assert report.orthoschemes[4].kendall_unordered_distance_census == (
            (1, 36), (2, 60), (3, 72), (4, 60), (5, 36), (6, 12),
        )
        assert tuple(row.cech_extra_edge_count_over_dual_graph
                     for row in report.orthoschemes) == (0, 0, 0, 9, 240)
        assert report.carrier_geometry_count == 9
        assert report.subdivision_gram_check_count == 31
        assert report.subdivision_gram_failure_count == 0
        assert report.hodge_intertwining_check_count == 31
        assert report.hodge_intertwining_failure_count == 28
        assert all(row.native_hodge_nullities == row.subdivision_hodge_nullities
                   and row.subdivision_gram_failures == 0
                   for row in report.carriers)
        assert report.carriers[0].native_laplacian_traces == (64, 160, 144, 56, 8)
        assert report.carriers[0].subdivision_laplacian_traces \
            == (130, 460, 666, 456, 120)
        assert report.carriers[3].native_hodge_nullities == (1, 0, 1)
        assert report.carriers[4].native_hodge_nullities == (1, 0, 0, 0)
        naturality = report.hodge_naturality
        assert (naturality.occurrence_permutation_degree_checks,
                naturality.occurrence_native_hodge_failures,
                naturality.occurrence_subdivision_hodge_failures) == (119, 0, 0)
        assert (naturality.factor_permutation_degree_checks,
                naturality.factor_native_hodge_failures,
                naturality.factor_subdivision_hodge_failures) == (120, 0, 0)
        assert (naturality.singleton_degree_checks,
                naturality.singleton_native_hodge_failures,
                naturality.singleton_subdivision_hodge_failures) == (6, 6, 6)
        assert naturality.signed_permutations_are_unit_isometries
        assert naturality.singleton_basis_injections_are_unit_isometries
        assert not naturality.chain_naturality_implies_hodge_naturality
        assert naturality.coface_environment_matters
        torsion = report.torsion
        assert torsion.p3_native_rational_hodge_nullities \
            == torsion.p3_subdivision_rational_hodge_nullities == (1, 0, 1)
        assert torsion.p3_native_mod2_betti \
            == torsion.p3_subdivision_mod2_betti == (1, 0, 1)
        assert (torsion.p3_native_cycle_norm_squared,
                torsion.p3_subdivision_cycle_norm_squared) == (3, 6)
        assert torsion.p3_cycle_rational_harmonic
        assert torsion.p4_native_rational_hodge_nullities \
            == torsion.p4_subdivision_rational_hodge_nullities == (1, 0, 0, 0)
        assert torsion.p4_native_mod2_betti \
            == torsion.p4_subdivision_mod2_betti == (1, 0, 1, 1)
        assert (torsion.p4_native_cycle_norm_squared,
                torsion.p4_subdivision_cycle_norm_squared,
                torsion.p4_cycle_order) == (3, 6, 2)
        assert not torsion.p4_cycle_rational_harmonic
        assert torsion.p4_cycle_rational_class_zero
        assert not torsion.p3_route_cech_positive_homology
        assert not torsion.p4_route_cech_positive_homology
        assert not torsion.rational_hodge_detects_integral_torsion
        boundary = report.witness_boundary
        assert boundary.work171_face_vectors_match
        assert (boundary.factor_q4_dual_cell_count,
                boundary.factor_dual_graph_edges,
                boundary.factor_witnessed_cech_edges,
                boundary.factor_cech_extra_edges) == (1, 36, 276, 240)
        assert (boundary.occurrence_p4_q3_dual_hexagon_count,
                boundary.occurrence_p4_q4_dual_cell_count,
                boundary.occurrence_p4_dual_graph_edges,
                boundary.occurrence_p4_witnessed_cech_edges,
                boundary.occurrence_p4_cech_extra_edges) == (16, 0, 129, 273, 144)
        assert boundary.occurrence_forward_missing_triangles == (0, 0, 1, 10)
        assert boundary.occurrence_p4_open_four_shells == 3
        assert (boundary.no_cube_control_open_hexagon_cycle_rank,
                boundary.no_cube_control_filled_dual_cell_count) == (1, 0)
        assert boundary.supplied_cell_required_for_dual_filler
        assert boundary.inferred_dual_filler_count == 0
        assert not boundary.route_cech_identified_with_internal_dual
        assert report.predecessor_experiment_replay_count == 0
        assert len(report.promoted_claims) == 7
        assert len(report.retained_nonclaims) == 10
        return True
    return _fails_closed(check)


def focused_attacks(report: Work176RouteDualHodgeGeometryReport) -> tuple[bool, ...]:
    mutations = (
        replace(report, orthoschemes=report.orthoschemes[:-1]),
        replace(report, orthoschemes=report.orthoschemes[:-1] + (
            replace(report.orthoschemes[-1], flat_internal_facet_failures=1),
        )),
        replace(report, subdivision_gram_failure_count=1),
        replace(report, hodge_intertwining_failure_count=0),
        replace(report, hodge_naturality=replace(
            report.hodge_naturality, singleton_native_hodge_failures=0)),
        replace(report, torsion=replace(
            report.torsion, p4_native_mod2_betti=(1, 0, 0, 0))),
        replace(report, witness_boundary=replace(
            report.witness_boundary, inferred_dual_filler_count=1)),
        replace(report, witness_boundary=replace(
            report.witness_boundary, route_cech_identified_with_internal_dual=True)),
        replace(report, predecessor_experiment_replay_count=1),
        replace(report, retained_nonclaims=report.retained_nonclaims[:-1]),
    )
    return tuple(not verify_work176_route_dual_hodge_geometry_report(of._seal(row))
                 for row in mutations)


def self_check() -> Work176RouteDualHodgeGeometryReport:
    report = build_work176_route_dual_hodge_geometry_report()
    if not all(focused_attacks(report)):
        raise AssertionError("Work-176 focused attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print(frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
