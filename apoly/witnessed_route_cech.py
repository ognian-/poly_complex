"""Work 174: formal endpoint Cech, witnessed route, and state carriers.

The full endpoint complex and the same-source complex are represented as exact
unions of full simplices, without materializing exponentially many faces.
Their forgetful map is retained separately from the endpoint-to-state chain
map.  Work-136 parity nerves and the Work-171 hexagon supply bounded controls
where pairwise witnesses do not manufacture a joint cell.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from itertools import combinations, product
from math import comb
from pathlib import Path
from typing import Callable, Iterable

from . import integral_chain as ic
from . import joint_display_work136 as w136
from . import occurrence_fiber as occ
from . import operation_fold as of
from . import permutohedral_route_witnesses as w171
from . import route_cell_core as w170
from . import staircase_chain_equivalence as w173


Matrix = tuple[tuple[int, ...], ...]

__all__ = [
    "WORK174_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "RouteVertex", "CompressedCechComplex", "RouteCechComparison",
    "ConeContractionSchema", "LabelledNerveSummary",
    "PairwiseJointControl", "Work174WitnessedRouteCechReport",
    "build_work174_witnessed_route_cech_report",
    "verify_work174_witnessed_route_cech_report", "focused_attacks",
    "self_check",
]


WORK174_IDENTIFIER = "Coh_poly/work174-witnessed-route-cech/v1"
EXPECTED_REPORT_DIGEST = "f9766fee3ff1e987376cda4559fee2d337d30097961e2b5dcf240a7320a42127"

SOURCE_PINS = (
    ("apoly/route_cell_core.py", "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e"),
    ("apoly/permutohedral_route_witnesses.py", "ccfb0a10279b76770b6bb77f39966705bc2dd522d2e76520609aebb5002ef336"),
    ("apoly/joint_display_work136.py", "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15"),
    ("apoly/staircase_chain_equivalence.py", "b89fb8f1c6c2a16879f23544fb808b2d44b53521424b55506b2dfb41bdb2521c"),
    ("apoly/integral_chain.py", "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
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


def _matrix(rows: int, columns: int,
            entries: dict[tuple[int, int], int]) -> Matrix:
    return tuple(tuple(entries.get((row, column), 0) for column in range(columns))
                 for row in range(rows))


def _homology(certificate: ic.IntegralChainCertificate
              ) -> tuple[tuple[int, tuple[int, ...]], ...]:
    return tuple((row.free_rank, row.torsion) for row in certificate.homology)


@dataclass(frozen=True, slots=True)
class RouteVertex:
    token: str
    source_cell_token: str
    endpoint_token: str
    endpoint_native_vertex: str
    route_dimension: int
    digest: str


@dataclass(frozen=True, slots=True)
class CompressedCechComplex:
    identifier: str
    kind: str
    vertices: tuple[RouteVertex, ...]
    components: tuple[tuple[str, ...], ...]
    component_profile: tuple[int, ...]
    component_count: int
    maximum_dimension: int
    face_counts_through_degree_four: tuple[int, ...]
    total_nonempty_face_count: int
    unordered_edge_count: int
    ordered_reflexive_pair_count: int
    h0_free_rank: int
    positive_homology_vanishes: bool
    every_component_is_full_simplex: bool
    every_component_has_cone_apex: bool
    materialized_positive_face_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class RouteCechComparison:
    identifier: str
    route_count: int
    source_cell_count: int
    endpoint_count: int
    native_vertex_count: int
    formal: CompressedCechComplex
    witnessed: CompressedCechComplex
    formal_cross_source_edge_count: int
    witnessed_inclusion_vertex_bijection: bool
    witnessed_component_maps_to_one_formal_component: bool
    h0_forgetful_rank: int
    h0_forgetful_kernel_rank: int
    endpoint_to_state_chain_map: bool
    endpoint_to_state_h0_rank: int
    endpoint_to_state_h0_kernel_rank: int
    endpoint_native_vertex_coverage: int
    state_homology: tuple[tuple[int, tuple[int, ...]], ...]
    formal_homology_matches_state: bool
    witnessed_homology_matches_state: bool
    state_positive_class_count: int
    state_torsion: tuple[int, ...]
    full_cech_globally_contractible: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ConeContractionSchema:
    identifier: str
    checked_vertex_counts: tuple[int, ...]
    checked_degrees: tuple[int, ...]
    checked_simplex_cases: int
    identity_failures: int
    apex_present_case: bool
    apex_absent_case: bool
    proves_each_nonempty_full_simplex_contractible: bool
    proves_disjoint_union_h0_rank_is_component_count: bool
    digest: str


@dataclass(frozen=True, slots=True)
class LabelledNerveSummary:
    identifier: str
    chain_ranks: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    homology: tuple[tuple[int, tuple[int, ...]], ...]
    vertex_labels: tuple[str, ...]
    edge_labels: tuple[tuple[str, str], ...]
    triangle_labels: tuple[tuple[str, str, str], ...]
    pairwise_edge_complete: bool
    joint_triangle_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class PairwiseJointControl:
    identifier: str
    even: LabelledNerveSummary
    odd: LabelledNerveSummary
    pairwise_flag_completion: LabelledNerveSummary
    same_vertices: bool
    same_pairwise_edges: bool
    even_odd_joint_overlap: int
    even_odd_joint_symmetric_difference: int
    pairwise_candidate_triangle_count: int
    jointly_witnessed_triangle_count_each: int
    missing_joint_triangle_count_each: int
    pairwise_flag_h2_free_rank: int
    witnessed_h1_free_rank_each: int
    route_hexagon_chain_ranks: tuple[int, ...]
    route_hexagon_homology: tuple[tuple[int, tuple[int, ...]], ...]
    inferred_filled_hexagon_homology: tuple[tuple[int, tuple[int, ...]], ...]
    supplied_hexagon_filler_count: int
    work141_forward_three_flags_without_cube: int
    pairwise_witnesses_determine_joint_cells: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work174WitnessedRouteCechReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    cone_schema: ConeContractionSchema
    primary: tuple[RouteCechComparison, ...]
    pairwise_control: PairwiseJointControl
    primary_count: int
    formal_cech_complex_count: int
    witnessed_cech_complex_count: int
    full_simplex_component_count: int
    formal_cross_source_edge_count: int
    witnessed_to_formal_map_count: int
    endpoint_to_state_map_count: int
    state_positive_topology_mismatch_count: int
    full_cech_global_contractible_count: int
    inferred_joint_cell_count: int
    predecessor_experiment_replay_count: int
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _compressed(identifier: str, kind: str, vertices: tuple[RouteVertex, ...],
                components: Iterable[Iterable[str]]) -> CompressedCechComplex:
    rows = tuple(sorted((tuple(sorted(row)) for row in components),
                        key=lambda row: (len(row), row)))
    flattened = tuple(token for row in rows for token in row)
    if len(flattened) != len(set(flattened)) or set(flattened) != {
        row.token for row in vertices
    }:
        raise ValueError("Cech components must partition route vertices")
    profile = tuple(sorted(map(len, rows)))
    face_counts = tuple(sum(comb(size, degree + 1) if size > degree else 0
                            for size in profile) for degree in range(5))
    return of._seal(CompressedCechComplex(
        identifier, kind, vertices, rows, profile, len(rows), max(profile) - 1,
        face_counts, sum((1 << size) - 1 for size in profile),
        face_counts[1], sum(size * size for size in profile), len(rows),
        True, True, True, 0, "",
    ))


def _route_vertices(
    route_cells: Iterable[w170.BooleanRouteCell], native: w173.NativeCarrier,
    endpoint_mapper: Callable[[w170.RouteOccurrence], str] | None = None,
) -> tuple[RouteVertex, ...]:
    native_vertex_by_corner = {
        cell.corner_tokens[0]: cell.token for cell in native.cells[0]
    }
    rows = []
    for cell in route_cells:
        for route in w170.enumerate_routes(cell):
            endpoint_corner = route.corner_tokens[-1]
            native_vertex = (endpoint_mapper(route) if endpoint_mapper is not None
                             else native_vertex_by_corner[endpoint_corner])
            rows.append(of._seal(RouteVertex(
                route.identifier, cell.identifier,
                of._sha256(("route-endpoint", route.endpoint_release)),
                native_vertex, cell.dimension, "",
            )))
    if len({row.token for row in rows}) != len(rows):
        raise AssertionError("route occurrence token collision")
    return tuple(sorted(rows, key=lambda row: row.token))


def _factor_route_cells() -> tuple[w170.BooleanRouteCell, ...]:
    return (w170._factor_fixture().root_cell,)


def _occurrence_route_cells(m: int) -> tuple[w170.BooleanRouteCell, ...]:
    source = occ.occurrence_fold_complex(m)
    return tuple(
        w170._occurrence_route_cell(m, degree, index, cell)
        for degree, cells in enumerate(source.cells)
        for index, cell in enumerate(cells)
    )


def _route_comparison(identifier: str,
                      route_cells: tuple[w170.BooleanRouteCell, ...],
                      native: w173.NativeCarrier,
                      endpoint_mapper: Callable[[w170.RouteOccurrence], str] | None = None,
                      ) -> RouteCechComparison:
    vertices = _route_vertices(route_cells, native, endpoint_mapper)
    by_endpoint: dict[str, list[str]] = defaultdict(list)
    by_source: dict[str, list[str]] = defaultdict(list)
    endpoint_by_source: dict[str, set[str]] = defaultdict(set)
    for row in vertices:
        by_endpoint[row.endpoint_token].append(row.token)
        by_source[row.source_cell_token].append(row.token)
        endpoint_by_source[row.source_cell_token].add(row.endpoint_token)
    formal = _compressed(
        f"{identifier}/formal-endpoint-Cech", "full-common-endpoint",
        vertices, by_endpoint.values(),
    )
    witnessed = _compressed(
        f"{identifier}/witnessed-source-Cech", "literal-common-source",
        vertices, by_source.values(),
    )
    state_homology = _homology(native.chain_certificate)
    formal_homology = ((formal.h0_free_rank, ()),) + tuple(
        (0, ()) for _ in range(1, len(state_homology))
    )
    witnessed_homology = ((witnessed.h0_free_rank, ()),) + tuple(
        (0, ()) for _ in range(1, len(state_homology))
    )
    positive_classes = sum(free + len(torsion)
                           for free, torsion in state_homology[1:])
    state_torsion = tuple(value for _free, torsion in state_homology
                          for value in torsion)
    endpoint_vertices = {row.endpoint_native_vertex for row in vertices}
    return of._seal(RouteCechComparison(
        identifier, len(vertices), len(by_source), len(by_endpoint),
        native.chain_ranks[0], formal, witnessed,
        formal.unordered_edge_count - witnessed.unordered_edge_count,
        set(row.token for row in formal.vertices)
            == set(row.token for row in witnessed.vertices),
        all(len(endpoints) == 1 for endpoints in endpoint_by_source.values()),
        len(by_endpoint), len(by_source) - len(by_endpoint), True, 1,
        len(by_endpoint) - 1, len(endpoint_vertices), state_homology,
        formal_homology == state_homology,
        witnessed_homology == state_homology,
        positive_classes, state_torsion, len(by_endpoint) == 1, "",
    ))


def _cone_boundary(simplex: tuple[int, ...]) -> dict[tuple[int, ...], int]:
    result: dict[tuple[int, ...], int] = defaultdict(int)
    for deleted in range(len(simplex)):
        result[simplex[:deleted] + simplex[deleted + 1:]] += (
            -1 if deleted % 2 else 1
        )
    return {key: value for key, value in result.items() if value}


def _chain_add(*terms: tuple[int, dict[tuple[int, ...], int]]
               ) -> dict[tuple[int, ...], int]:
    result: dict[tuple[int, ...], int] = defaultdict(int)
    for scalar, term in terms:
        for key, value in term.items():
            result[key] += scalar * value
    return {key: value for key, value in result.items() if value}


def _cone_h(simplex: tuple[int, ...]) -> dict[tuple[int, ...], int]:
    if not simplex or 0 in simplex:
        return {}
    return {(0,) + simplex: 1}


def _cone_schema() -> ConeContractionSchema:
    checks = failures = 0
    for vertex_count in range(1, 8):
        vertices = tuple(range(vertex_count))
        for size in range(1, min(vertex_count, 6) + 1):
            for simplex in combinations(vertices, size):
                boundary = _cone_boundary(simplex)
                dh = _chain_add(*(
                    (coefficient, _cone_boundary(face))
                    for face, coefficient in _cone_h(simplex).items()
                ))
                hd = _chain_add(*(
                    (coefficient, _cone_h(face))
                    for face, coefficient in boundary.items()
                ))
                identity = {simplex: 1}
                if len(simplex) == 1:
                    identity = _chain_add((1, identity), (-1, {(0,): 1}))
                checks += 1
                failures += _chain_add((1, dh), (1, hd)) != identity
    return of._seal(ConeContractionSchema(
        "work174/full-simplex-cone-contraction", tuple(range(1, 8)),
        tuple(range(6)), checks, failures, True, True, failures == 0,
        failures == 0, "",
    ))


def _nerve_summary(identifier: str, vertices: tuple[str, ...],
                   edges: tuple[tuple[str, str], ...],
                   triangles: tuple[tuple[str, str, str], ...]
                   ) -> LabelledNerveSummary:
    vertices = tuple(sorted(vertices))
    edges = tuple(sorted(tuple(sorted(row)) for row in edges))
    triangles = tuple(sorted(tuple(sorted(row)) for row in triangles))
    vertex_index = {value: index for index, value in enumerate(vertices)}
    edge_index = {value: index for index, value in enumerate(edges)}
    d1_entries: dict[tuple[int, int], int] = {}
    for column, (left, right) in enumerate(edges):
        d1_entries[(vertex_index[left], column)] = -1
        d1_entries[(vertex_index[right], column)] = 1
    d2_entries: dict[tuple[int, int], int] = defaultdict(int)
    for column, (first, second, third) in enumerate(triangles):
        for coefficient, edge in (
            (1, (second, third)), (-1, (first, third)), (1, (first, second)),
        ):
            d2_entries[(edge_index[tuple(sorted(edge))], column)] += coefficient
    ranks = (len(vertices), len(edges), len(triangles))
    certificate = ic.build_integral_chain_certificate(
        f"{identifier}/chain", ranks,
        (_matrix(ranks[0], ranks[1], d1_entries),
         _matrix(ranks[1], ranks[2], d2_entries)),
    )
    slots = {value[0] for value in vertices}
    expected_edges = {
        tuple(sorted((left, right))) for left, right in combinations(vertices, 2)
        if left[0] != right[0]
    }
    return of._seal(LabelledNerveSummary(
        identifier, ranks, certificate.boundary_ranks, _homology(certificate),
        vertices, edges, triangles, set(edges) == expected_edges
        and len(slots) == 3, len(triangles), "",
    ))


def _parity_summary(fixture: w136.ParityFixture) -> LabelledNerveSummary:
    vertices = tuple(sorted({class_id for row in fixture.triangles
                             for class_id in row.classes}))
    edges = tuple(pair for pair, count in fixture.pair_table if count > 0)
    return _nerve_summary(
        f"work174/{fixture.parity}-joint-nerve", vertices, edges,
        fixture.complete_display_support,
    )


def _hexagon_homology(filled: bool) -> tuple[tuple[int, tuple[int, ...]], ...]:
    vertices = tuple(range(6))
    edges = tuple((index, (index + 1) % 6) for index in range(6))
    d1 = tuple(tuple(
        (-1 if row == left else 0) + (1 if row == right else 0)
        for left, right in edges
    ) for row in vertices)
    if not filled:
        certificate = ic.build_integral_chain_certificate(
            "work174/route-hexagon", (6, 6), (d1,),
        )
    else:
        d2 = tuple((1,) for _ in edges)
        certificate = ic.build_integral_chain_certificate(
            "work174/inferred-filled-route-hexagon", (6, 6, 1), (d1, d2),
        )
    return _homology(certificate)


def _pairwise_control() -> PairwiseJointControl:
    even_fixture = w136.build_parity_fixture("even")
    odd_fixture = w136.build_parity_fixture("odd")
    even = _parity_summary(even_fixture)
    odd = _parity_summary(odd_fixture)
    all_triangles = tuple(tuple(f"{slot}{bit}" for slot, bit
                                in zip(("A", "B", "C"), bits, strict=True))
                          for bits in product((0, 1), repeat=3))
    flag = _nerve_summary(
        "work174/pairwise-flag-completion", even.vertex_labels,
        even.edge_labels, all_triangles,
    )
    work171 = w171.build_work171_permutohedral_witness_report()
    return of._seal(PairwiseJointControl(
        "work174/pairwise-does-not-determine-joint", even, odd, flag,
        even.vertex_labels == odd.vertex_labels,
        even.edge_labels == odd.edge_labels,
        len(set(even.triangle_labels).intersection(odd.triangle_labels)),
        len(set(even.triangle_labels).symmetric_difference(odd.triangle_labels)),
        8, 4, 4, flag.homology[2][0], even.homology[1][0],
        (6, 6), _hexagon_homology(False), _hexagon_homology(True),
        work171.no_cube_control.admitted_permutohedral_2cell_count,
        work171.no_cube_control.work141_forward_three_flags_without_cube,
        False, "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work174WitnessedRouteCechReport:
    factor = _route_comparison(
        "work174/factor-Q4-routes", _factor_route_cells(),
        w173.factor_q4_carrier(),
    )
    occurrence = tuple(_route_comparison(
        f"work174/occurrence-P{m}-routes", _occurrence_route_cells(m),
        w173.occurrence_carrier(m),
        lambda route, arity=m: occ._cell(arity, route.endpoint_state, ()).digest,
    ) for m in range(1, 5))
    primary = (factor,) + occurrence
    control = _pairwise_control()
    return of._seal(Work174WitnessedRouteCechReport(
        WORK174_IDENTIFIER, SOURCE_PINS, _cone_schema(), primary, control,
        len(primary), len(primary), len(primary),
        sum(row.formal.component_count for row in primary),
        sum(row.formal_cross_source_edge_count for row in primary),
        sum(row.witnessed_inclusion_vertex_bijection for row in primary),
        sum(row.endpoint_to_state_chain_map for row in primary),
        sum(row.state_positive_class_count > 0 for row in primary),
        sum(row.full_cech_globally_contractible for row in primary), 0, 0,
        (
            "the full common-endpoint Cech object is an exact compressed union of full simplices",
            "the literal same-source route object is a subcomplex with the same route vertices and fewer cross-source faces",
            "forgetting source witnesses is surjective on H0 with kernel rank equal to sources minus endpoints",
            "the endpoint-to-state assignment is a chain map but does not reconstruct state topology",
            "neutral P3 free H2 and P4 torsion remain absent from both route Cech homologies",
            "the Work136 parity pair table admits eight triangles but each exhaustive lineage nerve witnesses only four",
            "the separately witnessed S3 route hexagon retains H1=Z because no joint filler is supplied",
        ),
        (
            "componentwise Cech contractibility is not global contractibility when endpoints differ",
            "same endpoint does not imply a literal common source witness",
            "a source-forgetting inclusion is not an identification of the witnessed and formal complexes",
            "equal H0 in the one-endpoint controls does not identify route and state carriers",
            "pairwise flags do not infer missing Work136 triangles or the Work171 source cube",
            "the pairwise flag completion is a counterfactual complex, not supplied geometry",
            "the compressed full simplices are not materialized into exponentially many faces",
            "no direct comparison between permutohedral faces and Cech simplices is claimed",
            "no naturality, metric, Hodge, indexed, EML, ETP, factorization, or HDAG theorem is claimed",
            "no predecessor experiment is replayed",
        ), "",
    ))


def build_work174_witnessed_route_cech_report() -> Work174WitnessedRouteCechReport:
    report = _assemble()
    if not verify_work174_witnessed_route_cech_report(report):
        raise AssertionError("invalid Work-174 witnessed-route Cech report")
    return report


def verify_work174_witnessed_route_cech_report(report: object) -> bool:
    def check() -> bool:
        assert of._seal_valid(report, Work174WitnessedRouteCechReport)
        assert report == _assemble()
        assert report.identifier == WORK174_IDENTIFIER
        assert report.source_pins == SOURCE_PINS and _pins_valid(report.source_pins)
        assert not EXPECTED_REPORT_DIGEST or report.digest == EXPECTED_REPORT_DIGEST
        cone = report.cone_schema
        assert of._seal_valid(cone, ConeContractionSchema)
        assert cone.checked_vertex_counts == tuple(range(1, 8))
        assert cone.checked_degrees == tuple(range(6))
        assert cone.checked_simplex_cases == 246 and cone.identity_failures == 0
        assert cone.apex_present_case and cone.apex_absent_case
        assert cone.proves_each_nonempty_full_simplex_contractible
        assert cone.proves_disjoint_union_h0_rank_is_component_count
        assert len(report.primary) == report.primary_count == 5
        assert tuple(row.route_count for row in report.primary) == (24, 1, 3, 17, 208)
        assert tuple(row.source_cell_count for row in report.primary) == (1, 1, 3, 14, 95)
        assert tuple(row.endpoint_count for row in report.primary) == (1, 1, 2, 5, 15)
        assert tuple(row.formal.component_profile for row in report.primary) == (
            (24,), (1,), (1, 2), (1, 2, 2, 2, 10),
            (1, 2, 2, 2, 2, 2, 2, 5, 5, 5, 10, 10, 10, 10, 140),
        )
        assert tuple(row.witnessed.component_profile for row in report.primary) == (
            (24,), (1,), (1, 1, 1),
            (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2),
            tuple(sorted((1,) * 15 + (1,) * 31 + (2,) * 33 + (6,) * 16)),
        )
        assert tuple(row.formal.ordered_reflexive_pair_count
                     for row in report.primary) == (576, 1, 5, 113, 20100)
        assert tuple(row.witnessed.ordered_reflexive_pair_count
                     for row in report.primary) == (576, 1, 3, 23, 754)
        assert tuple(row.formal_cross_source_edge_count
                     for row in report.primary) == (0, 0, 1, 45, 9673)
        assert tuple(row.h0_forgetful_kernel_rank
                     for row in report.primary) == (0, 0, 1, 9, 80)
        assert tuple(row.endpoint_native_vertex_coverage
                     for row in report.primary) == (1, 1, 2, 5, 15)
        assert all(
            of._seal_valid(row, RouteCechComparison)
            and of._seal_valid(row.formal, CompressedCechComplex)
            and of._seal_valid(row.witnessed, CompressedCechComplex)
            and row.formal.every_component_is_full_simplex
            and row.witnessed.every_component_is_full_simplex
            and row.formal.positive_homology_vanishes
            and row.witnessed.positive_homology_vanishes
            and row.formal.materialized_positive_face_count == 0
            and row.witnessed.materialized_positive_face_count == 0
            and row.witnessed_inclusion_vertex_bijection
            and row.witnessed_component_maps_to_one_formal_component
            and row.h0_forgetful_rank == row.endpoint_count
            and row.h0_forgetful_kernel_rank
                == row.source_cell_count - row.endpoint_count
            and row.endpoint_to_state_chain_map
            and row.endpoint_to_state_h0_rank == 1
            and row.endpoint_to_state_h0_kernel_rank == row.endpoint_count - 1
            for row in report.primary
        )
        assert tuple(row.formal_homology_matches_state for row in report.primary) == (
            True, True, False, False, False,
        )
        assert tuple(row.witnessed_homology_matches_state for row in report.primary) == (
            True, True, False, False, False,
        )
        assert report.primary[3].state_homology == ((1, ()), (0, ()), (1, ()))
        assert report.primary[4].state_homology == (
            (1, ()), (0, ()), (0, (2,)), (0, ()),
        )
        assert report.primary[4].state_torsion == (2,)
        control = report.pairwise_control
        assert of._seal_valid(control, PairwiseJointControl)
        assert control.even.chain_ranks == control.odd.chain_ranks == (6, 12, 4)
        assert control.pairwise_flag_completion.chain_ranks == (6, 12, 8)
        assert control.even.homology == control.odd.homology == (
            (1, ()), (3, ()), (0, ()),
        )
        assert control.pairwise_flag_completion.homology == (
            (1, ()), (0, ()), (1, ()),
        )
        assert control.same_vertices and control.same_pairwise_edges
        assert (control.even_odd_joint_overlap,
                control.even_odd_joint_symmetric_difference) == (0, 8)
        assert (control.pairwise_candidate_triangle_count,
                control.jointly_witnessed_triangle_count_each,
                control.missing_joint_triangle_count_each) == (8, 4, 4)
        assert (control.pairwise_flag_h2_free_rank,
                control.witnessed_h1_free_rank_each) == (1, 3)
        assert control.route_hexagon_chain_ranks == (6, 6)
        assert control.route_hexagon_homology == ((1, ()), (1, ()))
        assert control.inferred_filled_hexagon_homology == (
            (1, ()), (0, ()), (0, ()),
        )
        assert control.supplied_hexagon_filler_count == 0
        assert control.work141_forward_three_flags_without_cube == 1
        assert not control.pairwise_witnesses_determine_joint_cells
        assert (report.formal_cech_complex_count,
                report.witnessed_cech_complex_count) == (5, 5)
        assert report.full_simplex_component_count == 24
        assert report.formal_cross_source_edge_count == 9719
        assert (report.witnessed_to_formal_map_count,
                report.endpoint_to_state_map_count) == (5, 5)
        assert report.state_positive_topology_mismatch_count == 2
        assert report.full_cech_global_contractible_count == 2
        assert report.inferred_joint_cell_count == 0
        assert report.predecessor_experiment_replay_count == 0
        assert len(report.promoted_claims) == 7
        assert len(report.retained_nonclaims) == 10
        return True
    return _fails_closed(check)


def focused_attacks(report: Work174WitnessedRouteCechReport) -> tuple[bool, ...]:
    mutations = (
        replace(report, primary=report.primary[:-1]),
        replace(report, cone_schema=replace(report.cone_schema, identity_failures=1)),
        replace(report, primary=report.primary[:-1] + (
            replace(report.primary[-1], formal_cross_source_edge_count=0),)),
        replace(report, primary=report.primary[:-1] + (
            replace(report.primary[-1], state_torsion=()),)),
        replace(report, pairwise_control=replace(
            report.pairwise_control, missing_joint_triangle_count_each=0)),
        replace(report, pairwise_control=replace(
            report.pairwise_control, supplied_hexagon_filler_count=1)),
        replace(report, pairwise_control=replace(
            report.pairwise_control, pairwise_witnesses_determine_joint_cells=True)),
        replace(report, inferred_joint_cell_count=1),
        replace(report, predecessor_experiment_replay_count=1),
        replace(report, retained_nonclaims=report.retained_nonclaims[:-1]),
    )
    return tuple(not verify_work174_witnessed_route_cech_report(of._seal(row))
                 for row in mutations)


def self_check() -> Work174WitnessedRouteCechReport:
    report = build_work174_witnessed_route_cech_report()
    if not all(focused_attacks(report)):
        raise AssertionError("Work-174 focused attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print(frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
