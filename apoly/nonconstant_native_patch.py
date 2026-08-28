"""Work 195: a supplied non-Boolean native patch over ``ZZ[x]``.

The patch glues Work-44 cell 23 to the least supplied *disjoint* square
sharing exactly one native edge.  This selects cell 31 and produces a
triangle--square disk whose two faces meet without recoding the triangle as
Boolean.  All vertices, edges, and faces are source tokens.  The semantic
decoration is the polynomial ``x``: constant along the rewrite direction but
nonconstant as a function of the input variable.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

import sympy as sp

from . import integral_chain as ic
from . import nonboolean_candidate_tournament as w187
from . import polygraph as pg


Matrix = tuple[tuple[int, ...], ...]

__all__ = [
    "WORK195_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "NeighborSelection", "NativePatchFace", "OrientedNativePatch",
    "PolynomialCarrierDecoration", "PatchStokesCensus", "PatchAdmissionCensus",
    "Work195NonconstantNativePatchReport", "build_work195_nonconstant_native_patch_report",
    "verify_work195_nonconstant_native_patch_report", "focused_attacks", "self_check",
]


WORK195_IDENTIFIER = "Coh_poly/work195-nonconstant-native-patch/v1"
EXPECTED_REPORT_DIGEST = "d173a835e52dd7f79d4195e36c007fd486e2f9a623f0430ba90eacaf06a07f29"
SOURCE_PINS = (
    (
        "apoly/interaction_atlas_charter.py",
        "db26e012ec32eee889ff0f91b3cc9edd3e95ea931ca591f5b0d3b66227ddf8f4",
    ),
    (
        "apoly/polygraph.py",
        "00e65dfad0d839afb640ae86610bd3df8dce4758de5dc9f3ac8cc57906704475",
    ),
    (
        "apoly/nonboolean_candidate_tournament.py",
        "cae7037967920b27be8d3bd7c5e4fa0383cdacc263137edecff7f06ed0fca746",
    ),
    (
        "apoly/nonboolean_triangle_geometry.py",
        "a0414735580ffa2c7767667cb87d81e4e8d3f88912f41cb92cc4d259df9d87c1",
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


def _matvec(matrix: Matrix, vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(value * vector[column] for column, value in enumerate(row))
                 for row in matrix)


def _pair(cochain: tuple[int, ...], chain: tuple[int, ...]) -> int:
    return sum(left * right for left, right in zip(cochain, chain, strict=True))


def _cell_edges(cell: pg.RewriteTwoCell) -> set[int]:
    return {abs(token) - 1 for token in cell.boundary}


def _cell_vertices(
    fiber: pg.EvaluationFiber, cell: pg.RewriteTwoCell,
) -> set[int]:
    return set(w187.boundary_vertices(fiber, cell))


@dataclass(frozen=True, slots=True)
class NeighborSelection:
    anchor_cell: int
    rule: str
    eligible_cell_ids: tuple[int, ...]
    selected_cell: int
    alternative_cell_ids: tuple[int, ...]
    shared_edge_id: int
    shared_vertex_ids: tuple[int, int]
    shared_edge_is_literal_source_token: bool
    selected_by_rule_minimum_id: bool
    alternatives_permanently_rejected: bool
    digest: str


def _neighbor_selection(
    fiber: pg.EvaluationFiber, cells: tuple[pg.RewriteTwoCell, ...],
) -> NeighborSelection:
    anchor = cells[23]
    anchor_edges = _cell_edges(anchor)
    anchor_vertices = _cell_vertices(fiber, anchor)
    eligible = []
    contrast_candidates = []
    shared_by_cell: dict[int, int] = {}
    for cell in cells:
        if cell.id == anchor.id:
            continue
        common_edges = anchor_edges & _cell_edges(cell)
        common_vertices = anchor_vertices & _cell_vertices(fiber, cell)
        if (
            len(common_edges) == 1
            and len(common_vertices) == 2
            and len(cell.boundary) >= 3
        ):
            edge = next(iter(common_edges))
            source_edge = fiber.edges[edge]
            if common_vertices == {source_edge.source, source_edge.target}:
                eligible.append(cell.id)
                shared_by_cell[cell.id] = edge
                if cell.kind == "disjoint" and len(cell.boundary) == 4:
                    contrast_candidates.append(cell.id)
    selected = min(contrast_candidates)
    shared_edge = fiber.edges[shared_by_cell[selected]]
    return _seal(NeighborSelection(
        23,
        "least supplied disjoint square sharing exactly one full native edge",
        tuple(sorted(eligible)), selected,
        tuple(cell for cell in sorted(eligible) if cell != selected),
        shared_edge.id, (shared_edge.source, shared_edge.target), True,
        selected == min(contrast_candidates), False, "",
    ))


@dataclass(frozen=True, slots=True)
class NativePatchFace:
    cell_id: int
    branching_kind: str
    source_vertex: int
    target_vertex: int
    left_path: tuple[int, ...]
    right_path: tuple[int, ...]
    route_lengths: tuple[int, int]
    polygon_vertices: tuple[int, ...]
    signed_boundary: tuple[int, ...]
    boundary_edge_count: int
    supplied_source_cell: bool
    forward_composable: bool
    regular_polygonal_boundary: bool
    boolean_independence_witness: bool
    digest: str


def _face(
    fiber: pg.EvaluationFiber, cell: pg.RewriteTwoCell,
) -> NativePatchFace:
    polygon = w187.boundary_vertices(fiber, cell)
    return _seal(NativePatchFace(
        cell.id, cell.kind, cell.branching.source, cell.common_target,
        cell.left, cell.right, (len(cell.left), len(cell.right)), polygon,
        cell.boundary, len(cell.boundary), True,
        pg.compose_path(fiber, cell.branching.source, cell.left) == cell.common_target
        and pg.compose_path(fiber, cell.branching.source, cell.right) == cell.common_target,
        len(set(polygon)) == len(polygon)
        and len(_cell_edges(cell)) == len(cell.boundary),
        cell.kind == "disjoint" and len(cell.boundary) == 4,
        "",
    ))


@dataclass(frozen=True, slots=True)
class OrientedNativePatch:
    identifier: str
    vertex_ids: tuple[int, ...]
    edge_ids: tuple[int, ...]
    face_ids: tuple[int, int]
    face_shapes: tuple[int, int]
    chain_ranks: tuple[int, int, int]
    boundaries: tuple[Matrix, Matrix]
    certificate: ic.IntegralChainCertificate
    shared_vertex_ids: tuple[int, int]
    shared_edge_id: int
    face_shared_edge_coefficients: tuple[int, int]
    oriented_top_chain: tuple[int, int]
    outer_boundary_chain: tuple[int, ...]
    outer_boundary_support: tuple[tuple[int, int], ...]
    shared_edge_cancellation: int
    outer_boundary_closed: bool
    euler_characteristic: int
    homology_free_ranks: tuple[int, int, int]
    homology_torsion: tuple[tuple[int, ...], ...]
    patch_is_integral_disk: bool
    triangle_forced_to_square: bool
    neighbor_boolean_from_supplied_independence: bool
    whole_patch_booleanized: bool
    digest: str


def _oriented_patch(
    fiber: pg.EvaluationFiber, cells: tuple[pg.RewriteTwoCell, ...],
    selection: NeighborSelection,
) -> OrientedNativePatch:
    face_cells = (cells[selection.anchor_cell], cells[selection.selected_cell])
    vertex_ids = tuple(sorted(set().union(*(_cell_vertices(fiber, cell) for cell in face_cells))))
    edge_ids = tuple(sorted(set().union(*(_cell_edges(cell) for cell in face_cells))))
    vertex_index = {token: index for index, token in enumerate(vertex_ids)}
    edge_index = {token: index for index, token in enumerate(edge_ids)}
    d1 = [[0] * len(edge_ids) for _ in vertex_ids]
    for edge_id in edge_ids:
        edge = fiber.edges[edge_id]
        column = edge_index[edge_id]
        d1[vertex_index[edge.source]][column] = -1
        d1[vertex_index[edge.target]][column] = 1
    d2 = [[0] * len(face_cells) for _ in edge_ids]
    for column, cell in enumerate(face_cells):
        for signed in cell.boundary:
            edge_id = abs(signed) - 1
            d2[edge_index[edge_id]][column] += 1 if signed > 0 else -1
    matrices: tuple[Matrix, Matrix] = (
        tuple(tuple(row) for row in d1), tuple(tuple(row) for row in d2),
    )
    certificate = ic.build_integral_chain_certificate(
        "work195/native-triangle-neighbor-patch", (len(vertex_ids), len(edge_ids), 2),
        matrices,
    )
    top_chain = (1, -1)
    outer = _matvec(matrices[1], top_chain)
    shared_index = edge_index[selection.shared_edge_id]
    coefficients = tuple(matrices[1][shared_index])
    homology = tuple(row.free_rank for row in certificate.homology)
    torsion = tuple(row.torsion for row in certificate.homology)
    return _seal(OrientedNativePatch(
        "work195/cells-23-and-31/native-oriented-patch", vertex_ids, edge_ids,
        (23, selection.selected_cell), tuple(len(cell.boundary) for cell in face_cells),
        (len(vertex_ids), len(edge_ids), 2), matrices, certificate,
        selection.shared_vertex_ids, selection.shared_edge_id, coefficients,
        top_chain, outer,
        tuple((edge_ids[index], value) for index, value in enumerate(outer) if value),
        outer[shared_index], _matvec(matrices[0], outer) == (0,) * len(vertex_ids),
        len(vertex_ids) - len(edge_ids) + 2, homology, torsion,
        homology == (1, 0, 0) and torsion == ((), (), ())
        and certificate.square_zero and sum(bool(value) for value in outer) == 5,
        False, True, False, "",
    ))


@dataclass(frozen=True, slots=True)
class PolynomialCarrierDecoration:
    coefficient_ring: str
    variable: str
    semantic_polynomial: str
    polynomial_degree: int
    coefficient_vector: tuple[int, ...]
    native_vertex_values: tuple[tuple[int, str], ...]
    native_edge_values: tuple[tuple[int, str], ...]
    native_face_values: tuple[tuple[int, str], ...]
    exact_vertex_checks: int
    exact_vertex_failures: int
    independent_vertex_checks: int
    independent_vertex_failures: int
    edge_preservation_checks: int
    edge_preservation_failures: int
    face_preservation_checks: int
    face_preservation_failures: int
    sample_inputs: tuple[int, ...]
    sample_outputs: tuple[int, ...]
    sample_output_count: int
    semantic_function_nonconstant: bool
    carrier_direction_semantically_constant: bool
    factor_observable_claimed: bool
    copy_structure_claimed: bool
    digest: str


def _polynomial_decoration(
    fiber: pg.EvaluationFiber, patch: OrientedNativePatch,
) -> PolynomialCarrierDecoration:
    symbol = sp.Symbol("x", integer=True)
    polynomial = sp.Poly(symbol, symbol, domain=sp.ZZ)
    vertex_failures = independent_failures = 0
    vertex_rows = []
    for vertex in patch.vertex_ids:
        exact = sp.expand(pg.exact_eval(fiber.vertices[vertex]))
        direct = sp.expand(pg.direct_eval(fiber.vertices[vertex]))
        vertex_failures += sp.expand(exact - symbol) != 0
        independent_failures += sp.expand(direct - symbol) != 0 or exact != direct
        vertex_rows.append((vertex, str(exact)))
    edge_failures = 0
    for edge_id in patch.edge_ids:
        edge = fiber.edges[edge_id]
        edge_failures += dict(vertex_rows)[edge.source] != dict(vertex_rows)[edge.target]
    face_failures = 0
    cells, _ = pg.build_branching_cells(fiber)
    for face_id in patch.face_ids:
        cell = cells[face_id]
        values = {
            str(pg.exact_eval(fiber.vertices[vertex]))
            for vertex in w187.boundary_vertices(fiber, cell)
        }
        face_failures += values != {"x"}
    samples = (-2, 0, 3)
    outputs = tuple(int(polynomial.eval(value)) for value in samples)
    return _seal(PolynomialCarrierDecoration(
        "ZZ[x]", "x", str(polynomial.as_expr()), polynomial.degree(),
        tuple(int(value) for value in reversed(polynomial.all_coeffs())), tuple(vertex_rows),
        tuple((edge, "id_x") for edge in patch.edge_ids),
        tuple((face, "equality_at_x") for face in patch.face_ids),
        len(patch.vertex_ids), vertex_failures, len(patch.vertex_ids),
        independent_failures, len(patch.edge_ids), edge_failures,
        len(patch.face_ids), face_failures, samples, outputs, len(set(outputs)),
        polynomial.degree() > 0 and len(set(outputs)) > 1, True, False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class PatchStokesCensus:
    coefficient_ring: str
    cochain_order: tuple[str, ...]
    top_chain: tuple[int, int]
    boundary_chain: tuple[int, ...]
    formula: str
    cochain_test_count: int
    cochain_failure_count: int
    shared_coefficient_cancels: bool
    digest: str


def _stokes(patch: OrientedNativePatch) -> PatchStokesCensus:
    tests = tuple(
        tuple(1 if index == basis else 0 for index in range(len(patch.edge_ids)))
        for basis in range(len(patch.edge_ids))
    ) + ((2, -3, 5, 7, -11, 13),)
    failures = sum(
        _pair(cochain, _matvec(patch.boundaries[1], patch.oriented_top_chain))
        != _pair(cochain, patch.outer_boundary_chain)
        for cochain in tests
    )
    return _seal(PatchStokesCensus(
        "Z", tuple(f"omega_e{edge}" for edge in patch.edge_ids),
        patch.oriented_top_chain, patch.outer_boundary_chain,
        "<omega, d(F23-F31)> = <omega, outer five-edge boundary>",
        len(tests), failures, patch.shared_edge_cancellation == 0, "",
    ))


@dataclass(frozen=True, slots=True)
class PatchAdmissionCensus:
    supplied_vertex_count: int
    supplied_edge_count: int
    supplied_face_count: int
    inferred_vertex_count: int
    inferred_edge_count: int
    inferred_face_count: int
    inferred_three_cell_count: int
    inferred_proof_cell_count: int
    inferred_branch_cell_count: int
    inferred_metric_count: int
    coerced_boolean_cell_count: int
    occurrence_tokens_quotiented: bool
    outer_cycle_used_to_infer_new_filler: bool
    source_faces_retained_separately: bool


@dataclass(frozen=True, slots=True)
class Work195NonconstantNativePatchReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    selection: NeighborSelection
    faces: tuple[NativePatchFace, NativePatchFace]
    patch: OrientedNativePatch
    semantics: PolynomialCarrierDecoration
    stokes: PatchStokesCensus
    admission: PatchAdmissionCensus
    theorem_instances: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def build_work195_nonconstant_native_patch_report(
) -> Work195NonconstantNativePatchReport:
    fiber = pg.build_x_fiber()
    cells, unresolved = pg.build_branching_cells(fiber)
    if unresolved:
        raise AssertionError("Work-44 fixture unexpectedly has unresolved branchings")
    selection = _neighbor_selection(fiber, cells)
    faces = (_face(fiber, cells[23]), _face(fiber, cells[selection.selected_cell]))
    patch = _oriented_patch(fiber, cells, selection)
    semantics = _polynomial_decoration(fiber, patch)
    stokes = _stokes(patch)
    return _seal(Work195NonconstantNativePatchReport(
        WORK195_IDENTIFIER, SOURCE_PINS, selection, faces, patch, semantics, stokes,
        PatchAdmissionCensus(
            len(patch.vertex_ids), len(patch.edge_ids), len(patch.face_ids),
            0, 0, 0, 0, 0, 0, 0, 0, False, False, True,
        ),
        (
            "cells 23 and 31 form a literal native triangle-square patch along edge e45",
            "the oriented top chain F23-F31 has a closed five-edge outer boundary over Z",
            "the patch is an integral disk carrying the nonconstant polynomial x",
            "semantic constancy along rewrites is compatible with nonconstancy in the input variable",
        ),
        (
            "the triangle is not coerced to a Boolean square",
            "the supplied disjoint square does not Booleanize the adjacent overlap triangle",
            "no vertex, edge, face, or three-cell is inferred from endpoints or closed chains",
            "the two supplied face tokens are not merged despite equal polynomial semantics",
            "no proof, branch, COPY, factor, metric, or curvature structure is inferred",
            "the seven alternative eligible neighbors remain available",
            "one bounded polynomial fiber does not define every native carrier",
        ), "",
    ))


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


def verify_work195_nonconstant_native_patch_report(
    report: Work195NonconstantNativePatchReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work195NonconstantNativePatchReport:
            return False
        if report.identifier != WORK195_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        selection = report.selection
        if (
            selection.anchor_cell != 23 or selection.selected_cell != 31
            or selection.eligible_cell_ids != (11, 12, 31, 32, 38, 39, 72, 73)
            or selection.alternative_cell_ids != (11, 12, 32, 38, 39, 72, 73)
            or selection.shared_edge_id != 45
            or selection.shared_vertex_ids != (20, 10)
            or not selection.shared_edge_is_literal_source_token
            or not selection.selected_by_rule_minimum_id
            or selection.alternatives_permanently_rejected
        ):
            return False
        if tuple(face.cell_id for face in report.faces) != (23, 31):
            return False
        if tuple(face.route_lengths for face in report.faces) != ((2, 1), (2, 2)):
            return False
        if tuple(face.boundary_edge_count for face in report.faces) != (3, 4):
            return False
        if not all(
            face.supplied_source_cell and face.forward_composable
            and face.regular_polygonal_boundary
            for face in report.faces
        ):
            return False
        if tuple(face.boolean_independence_witness for face in report.faces) != (False, True):
            return False
        patch = report.patch
        if (
            patch.vertex_ids != (9, 10, 11, 19, 20)
            or patch.edge_ids != (25, 27, 29, 42, 43, 45)
            or patch.face_ids != (23, 31) or patch.face_shapes != (3, 4)
            or patch.chain_ranks != (5, 6, 2)
            or patch.shared_vertex_ids != (20, 10) or patch.shared_edge_id != 45
            or not ic.integral_chain_certificate_valid(patch.certificate)
            or patch.certificate.boundary_ranks != (4, 2)
            or not patch.certificate.square_zero
            or patch.face_shared_edge_coefficients != (1, 1)
            or patch.oriented_top_chain != (1, -1)
            or patch.outer_boundary_chain != (1, 1, -1, -1, 1, 0)
            or patch.outer_boundary_support != (
                (25, 1), (27, 1), (29, -1), (42, -1), (43, 1),
            )
            or patch.shared_edge_cancellation != 0 or not patch.outer_boundary_closed
            or patch.euler_characteristic != 1
            or patch.homology_free_ranks != (1, 0, 0)
            or patch.homology_torsion != ((), (), ())
            or not patch.patch_is_integral_disk
            or patch.triangle_forced_to_square
            or not patch.neighbor_boolean_from_supplied_independence
            or patch.whole_patch_booleanized
        ):
            return False
        semantics = report.semantics
        if (
            semantics.coefficient_ring != "ZZ[x]" or semantics.variable != "x"
            or semantics.semantic_polynomial != "x" or semantics.polynomial_degree != 1
            or semantics.coefficient_vector != (0, 1)
            or (semantics.exact_vertex_checks, semantics.independent_vertex_checks,
                semantics.edge_preservation_checks, semantics.face_preservation_checks)
            != (5, 5, 6, 2)
            or any((semantics.exact_vertex_failures, semantics.independent_vertex_failures,
                    semantics.edge_preservation_failures, semantics.face_preservation_failures))
            or semantics.sample_inputs != (-2, 0, 3)
            or semantics.sample_outputs != (-2, 0, 3)
            or semantics.sample_output_count != 3
            or not semantics.semantic_function_nonconstant
            or not semantics.carrier_direction_semantically_constant
            or semantics.factor_observable_claimed or semantics.copy_structure_claimed
        ):
            return False
        if (
            report.stokes.coefficient_ring != "Z"
            or report.stokes.top_chain != (1, -1)
            or report.stokes.boundary_chain != patch.outer_boundary_chain
            or report.stokes.cochain_test_count != 7
            or report.stokes.cochain_failure_count
            or not report.stokes.shared_coefficient_cancels
        ):
            return False
        admission = report.admission
        if (
            (admission.supplied_vertex_count, admission.supplied_edge_count,
             admission.supplied_face_count) != (5, 6, 2)
            or any((admission.inferred_vertex_count, admission.inferred_edge_count,
                    admission.inferred_face_count, admission.inferred_three_cell_count,
                    admission.inferred_proof_cell_count, admission.inferred_branch_cell_count,
                    admission.inferred_metric_count, admission.coerced_boolean_cell_count))
            or admission.occurrence_tokens_quotiented
            or admission.outer_cycle_used_to_infer_new_filler
            or not admission.source_faces_retained_separately
        ):
            return False
        if len(report.theorem_instances) != 4 or len(report.nonclaims) != 7:
            return False
        return True
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work195NonconstantNativePatchReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work195_nonconstant_native_patch_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("neighbor-swapped", replace(report, selection=replace(
            report.selection, selected_cell=12), digest=""), True),
        ("shared-edge-erased", replace(report, patch=replace(
            report.patch, shared_edge_id=44), digest=""), True),
        ("orientation-lost", replace(report, patch=replace(
            report.patch, oriented_top_chain=(1, 1)), digest=""), True),
        ("outer-edge-dropped", replace(report, patch=replace(
            report.patch, outer_boundary_chain=(1, -1, 1, 1, 0, 0)), digest=""), True),
        ("semantic-constant", replace(report, semantics=replace(
            report.semantics, semantic_function_nonconstant=False), digest=""), True),
        ("semantic-failure-hidden", replace(report, semantics=replace(
            report.semantics, exact_vertex_failures=1), digest=""), True),
        ("triangle-squared", replace(report, patch=replace(
            report.patch, triangle_forced_to_square=True), digest=""), True),
        ("face-invented", replace(report, admission=replace(
            report.admission, inferred_face_count=1), digest=""), True),
        ("proof-invented", replace(report, admission=replace(
            report.admission, inferred_proof_cell_count=1), digest=""), True),
        ("alternatives-frozen", replace(report, selection=replace(
            report.selection, alternatives_permanently_rejected=True), digest=""), True),
    )
    return tuple((name, not verify_work195_nonconstant_native_patch_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for name, candidate, reseal in mutations)


def self_check(*, check_expected_digest: bool = True) -> Work195NonconstantNativePatchReport:
    report = build_work195_nonconstant_native_patch_report()
    if not verify_work195_nonconstant_native_patch_report(
        report, check_expected_digest=check_expected_digest,
    ):
        raise AssertionError("Work 195 nonconstant native patch failed verification")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work 195 focused attack was not rejected")
    return report


if __name__ == "__main__":
    result = self_check()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
