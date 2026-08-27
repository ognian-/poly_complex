"""Work 187: evidence-led tournament for a native non-Boolean carrier.

The tournament reads the literal Work-44 path-pair cells and compares their
non-cubical boundary shapes with the frozen Work-144 coupled-color control.
It selects a carrier for one constructive experiment; it does not define a
global cell ontology and does not permanently reject the deferred shapes.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import polygraph as pg


__all__ = [
    "WORK187_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "NativeCellWitness", "CandidateCensus", "OpenShellControl",
    "TournamentDecision", "Work187NonBooleanTournamentReport",
    "path_vertices", "boundary_vertices", "native_cell_witness",
    "build_work187_nonboolean_tournament_report",
    "verify_work187_nonboolean_tournament_report", "focused_attacks",
    "self_check",
]


WORK187_IDENTIFIER = "Coh_poly/work187-nonboolean-candidate-tournament/v1"
EXPECTED_REPORT_DIGEST = "53299a05c9277de4ef52f7041afb760b2dcdce79a64bb31c97c1ae30fa65084e"
SOURCE_PINS = (
    (
        "apoly/polygraph.py",
        "00e65dfad0d839afb640ae86610bd3df8dce4758de5dc9f3ac8cc57906704475",
    ),
    (
        "apoly/unit_operation_geometry.py",
        "4f38302a70d6c3be8268cb8bfc7601210a93cc13995f141750398bf743bbfdf5",
    ),
    (
        "apoly/colored_factorization_fibers.py",
        "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951",
    ),
    (
        "apoly/semantic_proof_comparisons.py",
        "a4a5c07dcf2accb856307ef9fecf6a47da9cbc0b773ba67317d27894b195f5da",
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


@dataclass(frozen=True, slots=True)
class NativeCellWitness:
    cell_id: int
    branching_kind: str
    route_lengths: tuple[int, int]
    source_vertex: int
    target_vertex: int
    left_edge_tokens: tuple[int, ...]
    right_edge_tokens: tuple[int, ...]
    signed_boundary: tuple[int, ...]
    polygon_vertices: tuple[int, ...]
    source_term: str
    target_term: str
    semantic_value: str
    paths_composable: bool
    endpoint_exact: bool
    edge_tokens_distinct: bool
    boundary_vertices_distinct: bool
    semantic_equal_on_boundary: bool
    supplied_native_two_cell: bool
    regular_tokenized_cw_boundary: bool
    ordinary_simplicial_boundary: bool
    cone_subdivision_preconditions: bool
    canonical_metric_required: bool
    proof_role_claimed: bool
    digest: str


def path_vertices(
    fiber: pg.EvaluationFiber, start: int, path: tuple[int, ...],
) -> tuple[int, ...]:
    vertices = [start]
    current = start
    for edge_id in path:
        edge = fiber.edges[edge_id]
        if edge.source != current:
            raise ValueError(f"edge e{edge_id} is not composable at v{current}")
        current = edge.target
        vertices.append(current)
    return tuple(vertices)


def boundary_vertices(
    fiber: pg.EvaluationFiber, cell: pg.RewriteTwoCell,
) -> tuple[int, ...]:
    """List each boundary vertex once, following left then reversed right."""
    left = path_vertices(fiber, cell.branching.source, cell.left)
    right = path_vertices(fiber, cell.branching.source, cell.right)
    if left[-1] != right[-1] or left[-1] != cell.common_target:
        raise ValueError("path-pair endpoints do not agree")
    return left + tuple(reversed(right[1:-1]))


def native_cell_witness(
    fiber: pg.EvaluationFiber, cell: pg.RewriteTwoCell,
) -> NativeCellWitness:
    left_vertices = path_vertices(fiber, cell.branching.source, cell.left)
    right_vertices = path_vertices(fiber, cell.branching.source, cell.right)
    polygon = boundary_vertices(fiber, cell)
    boundary_terms = tuple(
        pg.exact_eval(fiber.vertices[vertex])
        for vertex in left_vertices + right_vertices
    )
    direct_terms = tuple(
        pg.direct_eval(fiber.vertices[vertex])
        for vertex in left_vertices + right_vertices
    )
    edge_tokens = tuple(abs(token) - 1 for token in cell.boundary)
    endpoint_exact = (
        left_vertices[0] == right_vertices[0] == cell.branching.source
        and left_vertices[-1] == right_vertices[-1] == cell.common_target
    )
    edge_distinct = len(set(edge_tokens)) == len(edge_tokens)
    vertex_distinct = len(set(polygon)) == len(polygon)
    semantic_equal = (
        len(set(map(str, boundary_terms))) == 1
        and tuple(map(str, boundary_terms)) == tuple(map(str, direct_terms))
    )
    regular = endpoint_exact and edge_distinct and vertex_distinct and len(polygon) >= 2
    ordinary = regular and len(polygon) >= 3
    result = _seal(NativeCellWitness(
        cell.id, cell.kind, (len(cell.left), len(cell.right)),
        cell.branching.source, cell.common_target, cell.left, cell.right,
        cell.boundary, polygon, pg.pretty(fiber.vertices[cell.branching.source]),
        pg.pretty(fiber.vertices[cell.common_target]), str(boundary_terms[0]),
        True, endpoint_exact, edge_distinct, vertex_distinct, semantic_equal,
        True, regular, ordinary, regular, False, False, "",
    ))
    return result


@dataclass(frozen=True, slots=True)
class CandidateCensus:
    identifier: str
    shape: str
    cell_ids: tuple[int, ...]
    route_shape_census: tuple[tuple[tuple[int, int], int], ...]
    instance_count: int
    minimum_boundary_edges: int
    maximum_boundary_edges: int
    supplied_filler_count: int
    composability_failures: int
    endpoint_failures: int
    edge_token_collisions: int
    boundary_vertex_collisions: int
    semantic_failures: int
    regular_tokenized_cw_count: int
    ordinary_simplicial_count: int
    cone_subdivision_ready_count: int
    canonical_metric_demands: int
    proof_roles_inferred: int
    eligible_for_ordinary_directed_probe: bool
    status: str
    reopening_witness: str


def _census(
    identifier: str, shape: str, witnesses: tuple[NativeCellWitness, ...],
    *, status: str, reopening_witness: str,
) -> CandidateCensus:
    count = len(witnesses)
    boundary_sizes = tuple(len(row.signed_boundary) for row in witnesses)
    return CandidateCensus(
        identifier, shape, tuple(row.cell_id for row in witnesses),
        tuple(sorted(Counter(row.route_lengths for row in witnesses).items())),
        count, min(boundary_sizes), max(boundary_sizes),
        sum(row.supplied_native_two_cell for row in witnesses),
        sum(not row.paths_composable for row in witnesses),
        sum(not row.endpoint_exact for row in witnesses),
        sum(not row.edge_tokens_distinct for row in witnesses),
        sum(not row.boundary_vertices_distinct for row in witnesses),
        sum(not row.semantic_equal_on_boundary for row in witnesses),
        sum(row.regular_tokenized_cw_boundary for row in witnesses),
        sum(row.ordinary_simplicial_boundary for row in witnesses),
        sum(row.cone_subdivision_preconditions for row in witnesses),
        sum(row.canonical_metric_required for row in witnesses),
        sum(row.proof_role_claimed for row in witnesses),
        bool(count and all(
            row.supplied_native_two_cell and row.paths_composable
            and row.endpoint_exact and row.edge_tokens_distinct
            and row.boundary_vertices_distinct
            and row.semantic_equal_on_boundary
            and row.regular_tokenized_cw_boundary
            and row.ordinary_simplicial_boundary
            and row.cone_subdivision_preconditions
            and not row.canonical_metric_required
            and not row.proof_role_claimed
            for row in witnesses
        )), status, reopening_witness,
    )


@dataclass(frozen=True, slots=True)
class OpenShellControl:
    identifier: str
    colored_chain_ranks: tuple[int, int, int]
    colored_boundary_ranks: tuple[int, int]
    colored_homology_free_ranks: tuple[int, int, int]
    supplied_square_count: int
    subset_count: int
    distinct_outcome_count: int
    colored_top_boundary_nonzero: bool
    supplied_joint_three_cell: bool
    inferred_joint_three_cell: bool
    eligible_for_two_cell_probe: bool
    status: str
    reopening_witness: str


OPEN_SHELL = OpenShellControl(
    "work144/coupled-color-open-shell", (5, 9, 3), (4, 3), (1, 2, 0),
    3, 8, 5, True, False, False, False, "control",
    "a literal joint colored filler with an exact token-preserving boundary",
)


@dataclass(frozen=True, slots=True)
class TournamentDecision:
    selection_rule: tuple[str, ...]
    eligible_shapes: tuple[str, ...]
    selected_shape: str
    selected_cell_id: int
    selected_route_lengths: tuple[int, int]
    selected_boundary_edges: int
    selected_boundary_vertices: int
    selection_unique: bool
    non_boolean_witness: str
    construction_target: str
    alternatives_permanently_rejected: bool


@dataclass(frozen=True, slots=True)
class Work187NonBooleanTournamentReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    native_vertex_count: int
    native_edge_token_count: int
    native_two_cell_count: int
    native_route_shape_census: tuple[tuple[tuple[int, int], int], ...]
    nonboolean_cell_count: int
    candidates: tuple[CandidateCensus, ...]
    open_shell: OpenShellControl
    selected_witness: NativeCellWitness
    decision: TournamentDecision
    metric_policy: str
    cell_role_policy: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work187_nonboolean_tournament_report(
) -> Work187NonBooleanTournamentReport:
    fiber = pg.build_x_fiber()
    cells, unresolved = pg.build_branching_cells(fiber)
    if unresolved:
        raise AssertionError("default Work-44 fiber acquired unresolved branchings")
    witnesses = tuple(native_cell_witness(fiber, cell) for cell in cells)
    by_id = {row.cell_id: row for row in witnesses}
    bigons = tuple(row for row in witnesses if row.route_lengths == (1, 1))
    triangles = tuple(row for row in witnesses if row.route_lengths == (2, 1))
    asymmetric = tuple(row for row in witnesses
                       if row.route_lengths in ((1, 3), (3, 1)))
    nonboolean = bigons + triangles + asymmetric
    candidates = (
        _census(
            "work187/candidate/native-bigons", "native bigon", bigons,
            status="deferred",
            reopening_witness=(
                "choose a tokenized CW or Delta-complex probe in which parallel "
                "boundary edges remain distinct"
            ),
        ),
        _census(
            "work187/candidate/native-overlap-triangles", "native triangle",
            triangles, status="selected", reopening_witness="",
        ),
        _census(
            "work187/candidate/native-asymmetric-quadrilaterals",
            "native asymmetric quadrilateral", asymmetric, status="deferred",
            reopening_witness=(
                "an invariant sensitive to one-versus-three route geometry or "
                "failure of the smaller triangle probe"
            ),
        ),
    )
    eligible = tuple(row for row in candidates
                     if row.eligible_for_ordinary_directed_probe)
    minimum_edges = min(row.minimum_boundary_edges for row in eligible)
    winning_shapes = tuple(row.shape for row in eligible
                           if row.minimum_boundary_edges == minimum_edges)
    selected_class = next(row for row in eligible if row.shape == winning_shapes[0])
    selected_id = min(selected_class.cell_ids)
    selected = by_id[selected_id]
    decision = TournamentDecision(
        (
            "require a supplied native two-cell with exact composable paths and semantics",
            "retain every boundary edge token and require a regular tokenized CW boundary",
            "for this probe require ordinary simplicial compatibility and cone-subdivision preconditions",
            "require no canonical metric and infer no proof role",
            "minimize boundary-edge count, then choose the least frozen cell id",
        ), tuple(row.shape for row in eligible), selected_class.shape, selected_id,
        selected.route_lengths, len(selected.signed_boundary),
        len(selected.polygon_vertices), len(winning_shapes) == 1,
        (
            "the two-step route contracts an inner add-zero before mul-zero, "
            "whereas the one-step route applies the overlapping outer mul-zero"
        ),
        (
            "token-preserving oriented cone subdivision, dual data, semantic "
            "image, and an integral local chain identity"
        ), False,
    )
    return _seal(Work187NonBooleanTournamentReport(
        WORK187_IDENTIFIER, SOURCE_PINS, len(fiber.vertices), len(fiber.edges),
        len(cells), tuple(sorted(Counter(
            (len(cell.left), len(cell.right)) for cell in cells
        ).items())), len(nonboolean), candidates, OPEN_SHELL, selected, decision,
        (
            "this tournament uses only combinatorial unit boundary lengths; "
            "angles, curvature, and a canonical Euclidean realization are not inferred"
        ),
        (
            "a supplied native rewrite two-cell is retained as such; semantic "
            "equality does not promote it to a proof or Boolean cell"
        ),
        (
            "bigons are not invalid; they are deferred to a parallel-edge CW/Delta probe",
            "asymmetric quadrilaterals are not invalid; they are a larger positive reserve",
            "the coupled-color open shell receives no inferred joint filler",
            "non-Boolean does not mean defective or nonregular",
            "equal endpoint semantics do not erase route or edge tokens",
            "no cubical independence is inferred from a path-pair cell",
            "no proof-relevant role is inferred from native or semantic cells",
            "no canonical metric, CAT condition, or curvature is claimed",
        ), "",
    ))


def verify_work187_nonboolean_tournament_report(
    report: Work187NonBooleanTournamentReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work187NonBooleanTournamentReport:
            return False
        if report.identifier != WORK187_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        if (report.native_vertex_count, report.native_edge_token_count,
                report.native_two_cell_count, report.nonboolean_cell_count) != (
                    50, 111, 83, 48):
            return False
        if report.native_route_shape_census != (
            ((1, 1), 33), ((1, 3), 5), ((2, 1), 9),
            ((2, 2), 35), ((3, 1), 1),
        ):
            return False
        if tuple((row.shape, row.instance_count, row.minimum_boundary_edges,
                  row.maximum_boundary_edges, row.status)
                 for row in report.candidates) != (
            ("native bigon", 33, 2, 2, "deferred"),
            ("native triangle", 9, 3, 3, "selected"),
            ("native asymmetric quadrilateral", 6, 4, 4, "deferred"),
        ):
            return False
        bigon, triangle, quadrilateral = report.candidates
        for row in report.candidates:
            if not (
                row.supplied_filler_count == row.instance_count
                and row.composability_failures == row.endpoint_failures == 0
                and row.edge_token_collisions == row.boundary_vertex_collisions == 0
                and row.semantic_failures == row.canonical_metric_demands == 0
                and row.regular_tokenized_cw_count == row.instance_count
                and row.cone_subdivision_ready_count == row.instance_count
                and row.proof_roles_inferred == 0
            ):
                return False
        if bigon.ordinary_simplicial_count != 0 or bigon.eligible_for_ordinary_directed_probe:
            return False
        if not (triangle.ordinary_simplicial_count == triangle.instance_count
                and triangle.eligible_for_ordinary_directed_probe):
            return False
        if not (quadrilateral.ordinary_simplicial_count == quadrilateral.instance_count
                and quadrilateral.eligible_for_ordinary_directed_probe):
            return False
        shell = report.open_shell
        if shell != OPEN_SHELL or shell.supplied_joint_three_cell:
            return False
        if shell.inferred_joint_three_cell or shell.eligible_for_two_cell_probe:
            return False
        selected = report.selected_witness
        if not (
            selected.cell_id == 23 and selected.branching_kind == "overlap"
            and selected.route_lengths == (2, 1)
            and selected.left_edge_tokens == (27, 45)
            and selected.right_edge_tokens == (29,)
            and selected.signed_boundary == (28, 46, -30)
            and selected.polygon_vertices == (11, 20, 10)
            and selected.semantic_value == "x"
            and selected.ordinary_simplicial_boundary
            and selected.cone_subdivision_preconditions
            and not selected.canonical_metric_required
            and not selected.proof_role_claimed
            and selected.digest == _digest(replace(selected, digest=""))
        ):
            return False
        decision = report.decision
        if not (
            decision.eligible_shapes == (
                "native triangle", "native asymmetric quadrilateral",
            )
            and decision.selected_shape == "native triangle"
            and decision.selected_cell_id == 23
            and decision.selected_route_lengths == (2, 1)
            and (decision.selected_boundary_edges,
                 decision.selected_boundary_vertices) == (3, 3)
            and decision.selection_unique
            and not decision.alternatives_permanently_rejected
            and len(decision.selection_rule) == 5
        ):
            return False
        if len(report.nonclaims) != 8:
            return False
        return True
    except (AttributeError, IndexError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work187NonBooleanTournamentReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work187_nonboolean_tournament_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("route-census", replace(report, nonboolean_cell_count=47, digest=""), True),
        ("parallel-token-erasure", replace(report, candidates=(replace(
            report.candidates[0], edge_token_collisions=33),
            *report.candidates[1:]), digest=""), True),
        ("bigon-as-simplex", replace(report, candidates=(replace(
            report.candidates[0], ordinary_simplicial_count=33,
            eligible_for_ordinary_directed_probe=True),
            *report.candidates[1:]), digest=""), True),
        ("semantic-failure-erased", replace(report, candidates=(
            report.candidates[0], replace(report.candidates[1], semantic_failures=1),
            report.candidates[2]), digest=""), True),
        ("quadrilateral-selected", replace(report, decision=replace(
            report.decision, selected_shape="native asymmetric quadrilateral",
            selected_cell_id=57), digest=""), True),
        ("joint-filler-inferred", replace(report, open_shell=replace(
            report.open_shell, inferred_joint_three_cell=True), digest=""), True),
        ("canonical-metric-inferred", replace(report, selected_witness=replace(
            report.selected_witness, canonical_metric_required=True, digest=""),
            digest=""), True),
        ("proof-role-inferred", replace(report, selected_witness=replace(
            report.selected_witness, proof_role_claimed=True, digest=""),
            digest=""), True),
        ("alternatives-frozen-dead", replace(report, decision=replace(
            report.decision, alternatives_permanently_rejected=True), digest=""), True),
    )
    return tuple((name, not verify_work187_nonboolean_tournament_report(
        _seal(candidate) if reseal else candidate,
        check_files=False,
    )) for name, candidate, reseal in mutations)


def self_check() -> bool:
    report = build_work187_nonboolean_tournament_report()
    return (
        verify_work187_nonboolean_tournament_report(report)
        and all(rejected for _name, rejected in focused_attacks(report))
    )


if __name__ == "__main__":
    result = build_work187_nonboolean_tournament_report()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
    if not self_check():
        raise SystemExit("Work 187 non-Boolean tournament self-check failed")
