"""Work 188: directed geometry of the selected native overlap triangle.

The selected Work-44 path-pair cell is subdivided by one interior carrier
token.  Its three original boundary edge tokens survive literally, radial
terms cancel integrally, and the induced dual cell is supported by the
supplied source 2-cell.  No metric or proof role is inferred.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import integral_chain as ic
from . import nonboolean_candidate_tournament as w187
from . import polygraph as pg


Matrix = tuple[tuple[int, ...], ...]

__all__ = [
    "WORK188_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "DirectedRoute", "OrientedTriangleSubdivision", "InternalDualCell",
    "SemanticSubdivisionImage", "LocalIntegralIdentity",
    "Work188NonBooleanTriangleGeometryReport", "build_directed_routes",
    "build_triangle_subdivision", "build_internal_dual",
    "build_work188_nonboolean_triangle_geometry_report",
    "verify_work188_nonboolean_triangle_geometry_report", "focused_attacks",
    "self_check",
]


WORK188_IDENTIFIER = "Coh_poly/work188-nonboolean-triangle-geometry/v1"
EXPECTED_REPORT_DIGEST = "f804a5f2a6221d7e75ee19cd5537d01b2e8dc5ae83b93967e5669496025491a1"
SOURCE_PINS = (
    (
        "apoly/nonboolean_candidate_tournament.py",
        "cae7037967920b27be8d3bd7c5e4fa0383cdacc263137edecff7f06ed0fca746",
    ),
    (
        "apoly/polygraph.py",
        "00e65dfad0d839afb640ae86610bd3df8dce4758de5dc9f3ac8cc57906704475",
    ),
    (
        "apoly/integral_chain.py",
        "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780",
    ),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


def _matvec(matrix: Matrix, vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(value * vector[column] for column, value in enumerate(row))
                 for row in matrix)


def _matmul(left: Matrix, right: Matrix) -> Matrix:
    if not left:
        return ()
    if len(left[0]) != len(right):
        raise ValueError("matrix dimensions do not compose")
    columns = len(right[0]) if right else 0
    return tuple(tuple(sum(left[row][middle] * right[middle][column]
                           for middle in range(len(right)))
                       for column in range(columns))
                 for row in range(len(left)))


def _pair(cochain: tuple[int, ...], chain: tuple[int, ...]) -> int:
    if len(cochain) != len(chain):
        raise ValueError("cochain and chain ranks differ")
    return sum(left * right for left, right in zip(cochain, chain, strict=True))


@dataclass(frozen=True, slots=True)
class DirectedRoute:
    identifier: str
    role: str
    boundary_coefficient: int
    edge_tokens: tuple[str, ...]
    edge_ids: tuple[int, ...]
    state_vertices: tuple[int, ...]
    state_terms: tuple[str, ...]
    redex_tokens: tuple[str, ...]
    semantic_trace: tuple[str, ...]
    length: int
    forward_composable: bool
    supplied_native_edges: bool
    occurrence_tokens_distinct: bool
    digest: str


def build_directed_routes() -> tuple[DirectedRoute, DirectedRoute]:
    fiber = pg.build_x_fiber()
    cells, unresolved = pg.build_branching_cells(fiber)
    if unresolved or len(cells) <= 23:
        raise AssertionError("selected Work-44 cell unavailable")
    cell = cells[23]
    if (cell.left, cell.right) != ((27, 45), (29,)):
        raise AssertionError("selected Work-44 boundary drift")
    rows = []
    for role, coefficient, path in (
        ("two-step overlap resolution", 1, cell.left),
        ("direct outer resolution", -1, cell.right),
    ):
        vertices = w187.path_vertices(fiber, cell.branching.source, path)
        edges = tuple(fiber.edges[edge_id] for edge_id in path)
        rows.append(_seal(DirectedRoute(
            f"work188/route/{'left' if coefficient == 1 else 'right'}",
            role, coefficient, tuple(f"e{edge_id}" for edge_id in path),
            tuple(path), vertices,
            tuple(pg.pretty(fiber.vertices[vertex]) for vertex in vertices),
            tuple(edge.redex.label for edge in edges),
            tuple(str(pg.exact_eval(fiber.vertices[vertex])) for vertex in vertices),
            len(path), pg.compose_path(fiber, cell.branching.source, path)
            == cell.common_target, True, len(set(path)) == len(path), "",
        )))
    return tuple(rows)  # type: ignore[return-value]


NATIVE_D1: Matrix = (
    (-1, 0, -1),
    (1, -1, 0),
    (0, 1, 1),
)
NATIVE_D2: Matrix = ((1,), (1,), (-1,))

SUBDIVIDED_D1: Matrix = (
    (-1, 0, -1, -1, 0, 0),
    (1, -1, 0, 0, -1, 0),
    (0, 1, 1, 0, 0, -1),
    (0, 0, 0, 1, 1, 1),
)
SUBDIVIDED_D2: Matrix = (
    (1, 0, 0),
    (0, 1, 0),
    (0, 0, -1),
    (-1, 0, 1),
    (1, -1, 0),
    (0, 1, -1),
)

SUBDIVISION_S0: Matrix = (
    (1, 0, 0),
    (0, 1, 0),
    (0, 0, 1),
    (0, 0, 0),
)
SUBDIVISION_S1: Matrix = (
    (1, 0, 0),
    (0, 1, 0),
    (0, 0, 1),
    (0, 0, 0),
    (0, 0, 0),
    (0, 0, 0),
)
SUBDIVISION_S2: Matrix = ((1,), (1,), (1,))


@dataclass(frozen=True, slots=True)
class OrientedTriangleSubdivision:
    identifier: str
    native_vertex_tokens: tuple[str, str, str]
    interior_vertex_token: str
    boundary_edge_tokens: tuple[str, str, str]
    radial_edge_tokens: tuple[str, str, str]
    oriented_top_simplices: tuple[tuple[str, str, str], ...]
    top_simplex_tokens: tuple[str, str, str]
    native_chain_ranks: tuple[int, int, int]
    subdivided_chain_ranks: tuple[int, int, int]
    native_boundaries: tuple[Matrix, Matrix]
    subdivided_boundaries: tuple[Matrix, Matrix]
    subdivision_maps: tuple[Matrix, Matrix, Matrix]
    native_certificate: ic.IntegralChainCertificate
    subdivided_certificate: ic.IntegralChainCertificate
    boundary_tokens_preserved: bool
    boundary_token_multiplicities: tuple[int, int, int]
    radial_signed_multiplicities: tuple[int, int, int]
    top_orientations_compatible: bool
    subdivision_chain_map_checks: tuple[bool, bool]
    interior_vertex_is_native_state: bool
    radial_edges_are_native_rewrites: bool
    delta_complex_required: bool
    metric_realization_required: bool
    digest: str


def build_triangle_subdivision() -> OrientedTriangleSubdivision:
    native = ic.build_integral_chain_certificate(
        "work188/native-overlap-triangle", (3, 3, 1), (NATIVE_D1, NATIVE_D2),
    )
    subdivided = ic.build_integral_chain_certificate(
        "work188/cone-subdivided-overlap-triangle", (4, 6, 3),
        (SUBDIVIDED_D1, SUBDIVIDED_D2),
    )
    top_chain = (1, 1, 1)
    top_boundary = _matvec(SUBDIVIDED_D2, top_chain)
    return _seal(OrientedTriangleSubdivision(
        "work188/cell23/oriented-cone-subdivision",
        ("v11", "v20", "v10"), "b23",
        ("e27", "e45", "e29"), ("r11", "r20", "r10"),
        (
            ("v11", "v20", "b23"),
            ("v20", "v10", "b23"),
            ("v10", "v11", "b23"),
        ), ("t27", "t45", "t29"), (3, 3, 1), (4, 6, 3),
        (NATIVE_D1, NATIVE_D2), (SUBDIVIDED_D1, SUBDIVIDED_D2),
        (SUBDIVISION_S0, SUBDIVISION_S1, SUBDIVISION_S2), native, subdivided,
        top_boundary[:3] == (1, 1, -1), top_boundary[:3], top_boundary[3:],
        top_boundary == (1, 1, -1, 0, 0, 0),
        (
            _matmul(SUBDIVIDED_D1, SUBDIVISION_S1)
            == _matmul(SUBDIVISION_S0, NATIVE_D1),
            _matmul(SUBDIVIDED_D2, SUBDIVISION_S2)
            == _matmul(SUBDIVISION_S1, NATIVE_D2),
        ), False, False, False, False, "",
    ))


DUAL_D1: Matrix = (
    (-1, 1, 0),
    (0, -1, 1),
    (1, 0, -1),
)
DUAL_D2: Matrix = ((1,), (1,), (1,))


@dataclass(frozen=True, slots=True)
class InternalDualCell:
    identifier: str
    dual_vertex_tokens: tuple[str, str, str]
    dual_edge_tokens: tuple[str, str, str]
    primal_radial_tokens: tuple[str, str, str]
    oriented_dual_edges: tuple[tuple[str, str], ...]
    boundary_ports: tuple[tuple[str, str], ...]
    dual_center_cell_token: str
    dual_center_boundary: tuple[tuple[str, int], ...]
    dual_boundaries: tuple[Matrix, Matrix]
    dual_certificate: ic.IntegralChainCertificate
    opposite_primal_incidence_signs: tuple[bool, bool, bool]
    supplied_source_filler_required: bool
    supplied_source_filler_present: bool
    inferred_from_closed_dual_cycle: bool
    metric_dual_claimed: bool
    digest: str


def build_internal_dual(
    subdivision: OrientedTriangleSubdivision,
) -> InternalDualCell:
    d2 = subdivision.subdivided_boundaries[1]
    # Radial rows r11, r20, r10 respectively meet two triangles with signs
    # (-,+), (+,-), and (+,-); dual orientation runs negative to positive.
    opposite = tuple(
        sorted(value for value in d2[row] if value) == [-1, 1]
        for row in range(3, 6)
    )
    certificate = ic.build_integral_chain_certificate(
        "work188/internal-dual-around-b23", (3, 3, 1),
        (DUAL_D1, DUAL_D2),
    )
    return _seal(InternalDualCell(
        "work188/cell23/internal-dual", ("t27*", "t45*", "t29*"),
        ("r11*", "r20*", "r10*"), subdivision.radial_edge_tokens,
        (("t27*", "t29*"), ("t45*", "t27*"),
         ("t29*", "t45*")),
        (("e27", "t27*"), ("e45", "t45*"), ("e29", "t29*")),
        "b23*", (("r11*", 1), ("r20*", 1), ("r10*", 1)),
        (DUAL_D1, DUAL_D2), certificate, opposite, True, True, False, False,
        "",
    ))


@dataclass(frozen=True, slots=True)
class SemanticSubdivisionImage:
    identifier: str
    native_state_values: tuple[tuple[str, str], ...]
    interior_carrier_value: tuple[str, str]
    boundary_route_values: tuple[tuple[str, ...], tuple[str, ...]]
    top_simplex_images: tuple[str, str, str]
    radial_edge_images: tuple[str, str, str]
    comparison_value: str
    constant_extension_exact: bool
    interior_token_is_rewrite_state: bool
    radial_tokens_are_rewrite_events: bool
    route_tokens_quotiented: bool
    proof_role_claimed: bool
    branch_or_domain_data_added: bool
    digest: str


def _semantic_image(routes: tuple[DirectedRoute, DirectedRoute]
                    ) -> SemanticSubdivisionImage:
    all_values = tuple(value for route in routes for value in route.semantic_trace)
    exact = set(all_values) == {"x"}
    return _seal(SemanticSubdivisionImage(
        "work188/cell23/semantic-image",
        (("v11", "x"), ("v20", "x"), ("v10", "x")), ("b23", "x"),
        (routes[0].semantic_trace, routes[1].semantic_trace),
        ("id_x", "id_x", "id_x"), ("id_x", "id_x", "id_x"), "x",
        exact, False, False, False, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class LocalIntegralIdentity:
    identifier: str
    native_top_chain: tuple[int, ...]
    subdivided_top_chain: tuple[int, ...]
    native_boundary_chain: tuple[int, ...]
    subdivided_boundary_chain: tuple[int, ...]
    included_native_boundary_chain: tuple[int, ...]
    radial_cancellation: tuple[int, int, int]
    subdivision_commutes_with_boundary: bool
    native_square_zero: bool
    subdivided_square_zero: bool
    stokes_cochain_order: tuple[str, ...]
    stokes_formula: str
    stokes_test_count: int
    stokes_failure_count: int
    coefficient_ring: str
    digest: str


def _integral_identity(
    subdivision: OrientedTriangleSubdivision,
) -> LocalIntegralIdentity:
    native_top = (1,)
    subdivided_top = _matvec(SUBDIVISION_S2, native_top)
    native_boundary = _matvec(NATIVE_D2, native_top)
    subdivided_boundary = _matvec(SUBDIVIDED_D2, subdivided_top)
    included_boundary = _matvec(SUBDIVISION_S1, native_boundary)
    tests = (
        (0, 0, 0, 0, 0, 0),
        (1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0),
        (0, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 0),
        (0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1),
        (2, -3, 5, 7, -11, 13),
    )
    failures = sum(
        _pair(cochain, subdivided_boundary)
        != _pair(cochain[:3], native_boundary)
        for cochain in tests
    )
    return _seal(LocalIntegralIdentity(
        "work188/cell23/local-integral-chain-identity", native_top,
        subdivided_top, native_boundary, subdivided_boundary, included_boundary,
        subdivided_boundary[3:], subdivided_boundary == included_boundary,
        subdivision.native_certificate.square_zero,
        subdivision.subdivided_certificate.square_zero,
        ("alpha", "beta", "gamma", "rho_11", "rho_20", "rho_10"),
        "<omega, d S(F23)> = alpha + beta - gamma = <i*omega, d F23>",
        len(tests), failures, "Z", "",
    ))


@dataclass(frozen=True, slots=True)
class Work188NonBooleanTriangleGeometryReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    work187_digest: str
    routes: tuple[DirectedRoute, DirectedRoute]
    subdivision: OrientedTriangleSubdivision
    internal_dual: InternalDualCell
    semantic_image: SemanticSubdivisionImage
    integral_identity: LocalIntegralIdentity
    boundary_token_loss_count: int
    invented_native_state_count: int
    invented_rewrite_edge_count: int
    inferred_proof_cell_count: int
    inferred_metric_count: int
    nonclaims: tuple[str, ...]
    digest: str


def build_work188_nonboolean_triangle_geometry_report(
) -> Work188NonBooleanTriangleGeometryReport:
    work187 = w187.build_work187_nonboolean_tournament_report()
    if not w187.verify_work187_nonboolean_tournament_report(work187):
        raise AssertionError("invalid selected Work-187 carrier")
    routes = build_directed_routes()
    subdivision = build_triangle_subdivision()
    dual = build_internal_dual(subdivision)
    semantic = _semantic_image(routes)
    identity = _integral_identity(subdivision)
    return _seal(Work188NonBooleanTriangleGeometryReport(
        WORK188_IDENTIFIER, SOURCE_PINS, work187.digest, routes, subdivision,
        dual, semantic, identity, 0, 0, 0, 0, 0,
        (
            "the interior carrier token is not a new rewrite state",
            "radial subdivision edges are not new rewrite events",
            "semantic degeneration does not erase the two route tokens",
            "the native comparison cell is not promoted to a proof cell",
            "the internal dual 2-cell relies on the supplied primal filler",
            "no dual filler is inferred merely from a closed dual cycle",
            "no Euclidean embedding, angle, curvature, or Hodge weight is canonical",
            "the construction is local to the selected regular triangle",
        ), "",
    ))


def verify_work188_nonboolean_triangle_geometry_report(
    report: Work188NonBooleanTriangleGeometryReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work188NonBooleanTriangleGeometryReport:
            return False
        if report.identifier != WORK188_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        if report.work187_digest != w187.EXPECTED_REPORT_DIGEST:
            return False
        left, right = report.routes
        if not (
            (left.edge_ids, right.edge_ids) == ((27, 45), (29,))
            and (left.boundary_coefficient, right.boundary_coefficient) == (1, -1)
            and (left.length, right.length) == (2, 1)
            and left.state_vertices == (11, 20, 10)
            and right.state_vertices == (11, 10)
            and left.redex_tokens == (
                "add-zero@0.0[0]", "mul-zero@0[0]",
            )
            and right.redex_tokens == ("mul-zero@0[1]",)
            and left.semantic_trace == ("x", "x", "x")
            and right.semantic_trace == ("x", "x")
            and all(route.forward_composable and route.supplied_native_edges
                    and route.occurrence_tokens_distinct for route in report.routes)
        ):
            return False
        sub = report.subdivision
        if not (
            sub.native_chain_ranks == (3, 3, 1)
            and sub.subdivided_chain_ranks == (4, 6, 3)
            and sub.native_boundaries == (NATIVE_D1, NATIVE_D2)
            and sub.subdivided_boundaries == (SUBDIVIDED_D1, SUBDIVIDED_D2)
            and sub.subdivision_maps == (
                SUBDIVISION_S0, SUBDIVISION_S1, SUBDIVISION_S2,
            )
            and ic.integral_chain_certificate_valid(sub.native_certificate)
            and ic.integral_chain_certificate_valid(sub.subdivided_certificate)
            and tuple(row.free_rank for row in sub.native_certificate.homology)
            == (1, 0, 0)
            and tuple(row.free_rank for row in sub.subdivided_certificate.homology)
            == (1, 0, 0)
            and not sub.native_certificate.torsion_witnesses
            and not sub.subdivided_certificate.torsion_witnesses
            and sub.boundary_tokens_preserved
            and sub.boundary_token_multiplicities == (1, 1, -1)
            and sub.radial_signed_multiplicities == (0, 0, 0)
            and sub.top_orientations_compatible
            and sub.subdivision_chain_map_checks == (True, True)
            and not sub.interior_vertex_is_native_state
            and not sub.radial_edges_are_native_rewrites
            and not sub.delta_complex_required
            and not sub.metric_realization_required
            and sub.digest == _digest(replace(sub, digest=""))
        ):
            return False
        dual = report.internal_dual
        if not (
            dual.dual_boundaries == (DUAL_D1, DUAL_D2)
            and ic.integral_chain_certificate_valid(dual.dual_certificate)
            and tuple(row.free_rank for row in dual.dual_certificate.homology)
            == (1, 0, 0)
            and dual.opposite_primal_incidence_signs == (True, True, True)
            and dual.supplied_source_filler_required
            and dual.supplied_source_filler_present
            and not dual.inferred_from_closed_dual_cycle
            and not dual.metric_dual_claimed
            and dual.digest == _digest(replace(dual, digest=""))
        ):
            return False
        semantic = report.semantic_image
        if not (
            semantic.comparison_value == "x" and semantic.constant_extension_exact
            and not semantic.interior_token_is_rewrite_state
            and not semantic.radial_tokens_are_rewrite_events
            and not semantic.route_tokens_quotiented
            and not semantic.proof_role_claimed
            and not semantic.branch_or_domain_data_added
            and semantic.digest == _digest(replace(semantic, digest=""))
        ):
            return False
        identity = report.integral_identity
        if not (
            identity.native_top_chain == (1,)
            and identity.subdivided_top_chain == (1, 1, 1)
            and identity.native_boundary_chain == (1, 1, -1)
            and identity.subdivided_boundary_chain
            == identity.included_native_boundary_chain
            == (1, 1, -1, 0, 0, 0)
            and identity.radial_cancellation == (0, 0, 0)
            and identity.subdivision_commutes_with_boundary
            and identity.native_square_zero and identity.subdivided_square_zero
            and identity.stokes_test_count == 8
            and identity.stokes_failure_count == 0
            and identity.coefficient_ring == "Z"
            and identity.digest == _digest(replace(identity, digest=""))
        ):
            return False
        if (report.boundary_token_loss_count, report.invented_native_state_count,
                report.invented_rewrite_edge_count, report.inferred_proof_cell_count,
                report.inferred_metric_count) != (0, 0, 0, 0, 0):
            return False
        if len(report.nonclaims) != 8:
            return False
        return True
    except (AttributeError, IndexError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work188NonBooleanTriangleGeometryReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work188_nonboolean_triangle_geometry_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("right-route-sign", replace(report, routes=(report.routes[0], replace(
            report.routes[1], boundary_coefficient=1, digest="")), digest=""), True),
        ("boundary-token-loss", replace(report, boundary_token_loss_count=1,
                                         digest=""), True),
        ("radial-noncancellation", replace(report, integral_identity=replace(
            report.integral_identity, radial_cancellation=(1, 0, 0), digest=""),
            digest=""), True),
        ("wrong-top-orientation", replace(report, subdivision=replace(
            report.subdivision, top_orientations_compatible=False, digest=""),
            digest=""), True),
        ("center-as-state", replace(report, invented_native_state_count=1,
                                     digest=""), True),
        ("radial-as-rewrite", replace(report, invented_rewrite_edge_count=1,
                                       digest=""), True),
        ("route-token-quotient", replace(report, semantic_image=replace(
            report.semantic_image, route_tokens_quotiented=True, digest=""),
            digest=""), True),
        ("dual-filler-inferred", replace(report, internal_dual=replace(
            report.internal_dual, inferred_from_closed_dual_cycle=True, digest=""),
            digest=""), True),
        ("metric-inferred", replace(report, inferred_metric_count=1,
                                     digest=""), True),
        ("stokes-failure-erased", replace(report, integral_identity=replace(
            report.integral_identity, stokes_failure_count=1, digest=""),
            digest=""), True),
    )
    return tuple((name, not verify_work188_nonboolean_triangle_geometry_report(
        _seal(candidate) if reseal else candidate, check_files=False,
    )) for name, candidate, reseal in mutations)


def self_check() -> bool:
    report = build_work188_nonboolean_triangle_geometry_report()
    return (
        verify_work188_nonboolean_triangle_geometry_report(report)
        and all(rejected for _name, rejected in focused_attacks(report))
    )


if __name__ == "__main__":
    result = build_work188_nonboolean_triangle_geometry_report()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
    if not self_check():
        raise SystemExit("Work 188 non-Boolean triangle self-check failed")
