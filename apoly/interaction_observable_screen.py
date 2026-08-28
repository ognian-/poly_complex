"""Work 200: orthogonal observables on the interacting carrier atlas.

The module deliberately applies several *declared* readings to the same
bounded panels: Jacobians, local error correlations, route lengths, quotient
distortion, weighted Hodge operators, Euclidean face-angle declarations, and
implementation costs.  It also includes a six-instance affine-schedule
control separating scheduling from distributive decomposition.

Agreement in one reading is never promoted to agreement in all the others.
In particular, the two EML realizations have the same function, derivative,
depth, and homotopy type while declared stability and cost models still see
different structure.
"""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from . import branch_semantic_transport as w196
from . import fold_chain_cones as w199
from . import hdag_typed_transfer as w166
from . import nonconstant_native_patch as w195


__all__ = [
    "WORK200_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "JacobianStabilityCensus", "BranchConditioningCensus",
    "DirectedPathCensus", "FoldDistortionCensus", "HodgeDegree",
    "HodgeDeclaration", "CurvatureDeclaration", "GeometryCensus",
    "CostCandidate", "CostModelCensus", "AffineScheduleRecord",
    "AffineScheduleComparison", "ObservableControls",
    "Work200InteractionObservableScreenReport",
    "build_work200_interaction_observable_screen_report",
    "verify_work200_interaction_observable_screen_report", "focused_attacks",
    "self_check",
]


WORK200_IDENTIFIER = "Coh_poly/work200-interaction-observable-screen/v1"
EXPECTED_REPORT_DIGEST = "715430b2acfe93a478046b867bb2419b66b500ae1f30c8fad38e85f44e763cd5"
SOURCE_PINS = (
    ("apoly/interaction_atlas_charter.py",
     "db26e012ec32eee889ff0f91b3cc9edd3e95ea931ca591f5b0d3b66227ddf8f4"),
    ("apoly/nonconstant_native_patch.py",
     "1bde5e47f7833ebe3004f58dbd037fd1b74c4eedca1ae8094da9a27b35246c71"),
    ("apoly/branch_semantic_transport.py",
     "72449c80fd76e62f012f674f8be01112f146492064d113dbac3ba5a87311c1d2"),
    ("apoly/factor_observable_probe.py",
     "cb1c409fae4b1335b44fa7aca98af95da421aadfd5af903680d7181b28267c62"),
    ("apoly/fold_chain_cones.py",
     "d62aada1c16b1b44e59d65295117e59c1e026da5c27f312561653c89e7e8efd6"),
    ("apoly/hdag_typed_transfer.py",
     "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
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


@dataclass(frozen=True, slots=True)
class JacobianStabilityCensus:
    eml_input: int
    eml_shared_value: str
    eml_expanded_derivative: str
    eml_shared_derivative: str
    eml_chain_rule_exact: bool
    eml_expanded_independent_error_coefficient: str
    eml_shared_correlated_error_coefficient: str
    eml_shared_error_advantage: int
    factor_sample: tuple[int, int, int]
    factor_named_gradient: tuple[int, int, int]
    factor_fresh_gradient: tuple[int, int, int, int]
    copy_tangent_matrix: tuple[tuple[int, ...], ...]
    copy_pullback_gradient: tuple[int, int, int]
    copy_chain_rule_exact: bool
    factor_independent_error_coefficient: int
    factor_copy_correlated_error_coefficient: int
    factor_copy_error_advantage: int
    equal_function_forces_equal_error_model: bool
    digest: str


def _jacobian_stability() -> JacobianStabilityCensus:
    # At x=0, u=exp(x)=1 and z=exp(u)-log(u)=e.  Coefficients are
    # retained symbolically in the basis {e,1}; no floating identity is used.
    # Expanded: e*duL - duR + local error.  Shared: (e-1)*du + local error.
    named_gradient = (0, 2, 2)  # p=x(y+z), at (x,y,z)=(2,1,-1)
    fresh_gradient = (1, 2, -1, 2)  # coordinates (xL,y,xR,z)
    copy_tangent = (
        (1, 0, 0),
        (0, 1, 0),
        (1, 0, 0),
        (0, 0, 1),
    )
    pullback = tuple(sum(fresh_gradient[row] * copy_tangent[row][column]
                         for row in range(4)) for column in range(3))
    independent = sum(abs(value) for value in fresh_gradient)
    correlated = sum(abs(value) for value in named_gradient)
    return _seal(JacobianStabilityCensus(
        0, "e", "e-1", "e-1", True,
        "e+2", "e", 2, (2, 1, -1), named_gradient, fresh_gradient,
        copy_tangent, pullback, pullback == named_gradient,
        independent, correlated, independent - correlated, False, "",
    ))


@dataclass(frozen=True, slots=True)
class BranchConditioningCensus:
    jet_formula: str
    base_radii: tuple[Fraction, ...]
    root_magnitudes: tuple[Fraction, ...]
    derivative_magnitudes: tuple[Fraction, ...]
    strictly_worsens_toward_discriminant: bool
    work196_jet_transport_failures: int
    work196_deck_jet_partner: bool
    derivative_defined_at_discriminant: bool
    bounded_conditioning_near_discriminant_claimed: bool
    digest: str


def _branch_conditioning() -> BranchConditioningCensus:
    report = w196.build_work196_branch_semantic_transport_report()
    radii = (Fraction(1), Fraction(1, 4), Fraction(1, 16), Fraction(1, 64))
    roots = (Fraction(1), Fraction(1, 2), Fraction(1, 4), Fraction(1, 8))
    derivatives = tuple(Fraction(1, 2) / value for value in roots)
    failures = (report.jets.relation_macro_failures
                + report.jets.macro_germ_failures
                + report.jets.edge_transport_failures
                + report.jets.deck_failures)
    return _seal(BranchConditioningCensus(
        report.jets.jet_formula, radii, roots, derivatives,
        all(left < right for left, right in zip(derivatives, derivatives[1:])),
        failures, report.jets.one_loop_jet_is_deck_partner,
        report.discriminant.first_jet_defined, False, "",
    ))


@dataclass(frozen=True, slots=True)
class DirectedPathCensus:
    triangle_cell: int
    triangle_route_lengths: tuple[int, int]
    triangle_path_excess: int
    square_cell: int
    square_route_lengths: tuple[int, int]
    square_path_excess: int
    eml_expanded_primitive_count: int
    eml_shared_primitive_count: int
    eml_expanded_depth: int
    eml_shared_depth: int
    hdag_word_count: int
    hdag_target_count: int
    hdag_minimum_length_profile: tuple[tuple[int, int], ...]
    hdag_excess_profile: tuple[tuple[int, int], ...]
    hdag_total_excess: int
    hdag_maximum_excess: int
    equal_endpoints_force_equal_path_cost: bool
    digest: str


def _directed_paths() -> DirectedPathCensus:
    patch = w195.build_work195_nonconstant_native_patch_report()
    triangle, square = patch.faces
    lineage = w166._lineage_panel()
    minima: dict[tuple[int, ...], int] = {}
    for word in lineage.words:
        minima[word.realization] = min(minima.get(word.realization, 99), word.length)
    minimum_profile = Counter(minima.values())
    excesses = tuple(word.length - minima[word.realization] for word in lineage.words)
    excess_profile = Counter(excesses)
    return _seal(DirectedPathCensus(
        triangle.cell_id, triangle.route_lengths,
        max(triangle.route_lengths) - min(triangle.route_lengths),
        square.cell_id, square.route_lengths,
        max(square.route_lengths) - min(square.route_lengths),
        3, 2, 2, 2, len(lineage.words), lineage.target_count,
        tuple(sorted(minimum_profile.items())), tuple(sorted(excess_profile.items())),
        sum(excesses), max(excesses), False, "",
    ))


@dataclass(frozen=True, slots=True)
class FoldDistortionCensus:
    identifier: str
    source_vertices: int
    target_vertices: int
    connected_unordered_pair_checks: int
    release_nonexpanding_failures: int
    distance_decrease_profile: tuple[tuple[int, int], ...]
    maximum_additive_distance_decrease: int
    identified_unordered_pairs: int
    source_diameter: int
    target_diameter: int
    cone_acyclic: bool
    zero_distortion_forced_by_acyclic_cone: bool
    digest: str


def _graph_distortion(data, cone_acyclic: bool) -> FoldDistortionCensus:
    d_source = data.source_boundaries[0]
    d_target = data.target_boundaries[0]

    def distances(boundary, vertices: int):
        adjacency = {index: set() for index in range(vertices)}
        for column in range(boundary.ncols()):
            ends = [row for row in range(vertices) if boundary[row, column]]
            if len(ends) != 2:
                raise AssertionError("unit graph edge must have two endpoints")
            left, right = ends
            adjacency[left].add(right); adjacency[right].add(left)
        result = {}
        for start in range(vertices):
            known = {start: 0}; queue = deque((start,))
            while queue:
                current = queue.popleft()
                for neighbor in adjacency[current]:
                    if neighbor not in known:
                        known[neighbor] = known[current] + 1
                        queue.append(neighbor)
            result.update(((start, target), value) for target, value in known.items())
        return result

    source_distance = distances(d_source, data.source_ranks[0])
    target_distance = distances(d_target, data.target_ranks[0])
    decreases = []
    failures = identified = 0
    source_diameter = target_diameter = 0
    for left in range(data.source_ranks[0]):
        for right in range(left + 1, data.source_ranks[0]):
            if (left, right) not in source_distance:
                continue
            source_value = source_distance[(left, right)]
            target_left, target_right = data.object_images[left], data.object_images[right]
            target_value = target_distance[(target_left, target_right)]
            source_diameter = max(source_diameter, source_value)
            target_diameter = max(target_diameter, target_value)
            failures += target_value > source_value
            decreases.append(source_value - target_value)
            identified += target_left == target_right
    profile = Counter(decreases)
    return _seal(FoldDistortionCensus(
        data.identifier, data.source_ranks[0], data.target_ranks[0],
        len(decreases), failures, tuple(sorted(profile.items())), max(decreases),
        identified, source_diameter, target_diameter, cone_acyclic, False, "",
    ))


@dataclass(frozen=True, slots=True)
class HodgeDegree:
    degree: int
    rank: int
    nullity: int
    trace: Fraction
    characteristic_polynomial: str


@dataclass(frozen=True, slots=True)
class HodgeDeclaration:
    identifier: str
    vertex_metric: tuple[int, ...]
    edge_metric: tuple[int, ...]
    face_metric: tuple[int, ...]
    degrees: tuple[HodgeDegree, ...]
    nullities_match_betti: bool


@dataclass(frozen=True, slots=True)
class CurvatureDeclaration:
    identifier: str
    edge_squared_lengths: tuple[int, ...]
    triangle_angles_over_pi: tuple[Fraction, Fraction, Fraction]
    square_angles_over_pi: tuple[Fraction, Fraction, Fraction, Fraction]
    boundary_curvature_over_pi: tuple[tuple[int, Fraction], ...]
    total_curvature_over_pi: Fraction
    gauss_bonnet_disk_exact: bool
    all_face_triangle_inequalities_strict: bool


@dataclass(frozen=True, slots=True)
class GeometryCensus:
    native_patch_digest: str
    chain_ranks: tuple[int, int, int]
    betti_numbers: tuple[int, int, int]
    hodge_declarations: tuple[HodgeDeclaration, ...]
    hodge_nullities_agree: bool
    hodge_traces_differ: bool
    curvature_declarations: tuple[CurvatureDeclaration, ...]
    same_unit_edge_lengths: bool
    curvature_distributions_differ: bool
    total_curvature_agrees: bool
    incidence_selects_unique_hodge_metric: bool
    unit_lengths_select_unique_face_angles: bool
    digest: str


def _hodge_declaration(identifier: str, edge_metric: tuple[int, ...], b1, b2):
    from sage.all import QQ, diagonal_matrix, identity_matrix

    g0 = identity_matrix(QQ, b1.nrows())
    g1 = diagonal_matrix(QQ, edge_metric)
    g2 = identity_matrix(QQ, b2.ncols())
    laplacians = (
        b1 * g1.inverse() * b1.transpose() * g0,
        b2 * g2.inverse() * b2.transpose() * g1
        + g1.inverse() * b1.transpose() * g0 * b1,
        g2.inverse() * b2.transpose() * g1 * b2,
    )
    degrees = tuple(HodgeDegree(
        degree, int(laplacian.rank()), int(laplacian.nullity()),
        Fraction(int(laplacian.trace().numerator()),
                 int(laplacian.trace().denominator())),
        str(laplacian.charpoly().factor()),
    ) for degree, laplacian in enumerate(laplacians))
    return HodgeDeclaration(
        identifier, (1,) * b1.nrows(), edge_metric, (1,) * b2.ncols(),
        degrees, tuple(row.nullity for row in degrees) == (1, 0, 0),
    )


def _geometry() -> GeometryCensus:
    from sage.all import QQ, matrix

    patch = w195.build_work195_nonconstant_native_patch_report()
    b1 = matrix(QQ, patch.patch.boundaries[0])
    b2 = matrix(QQ, patch.patch.boundaries[1])
    unit = _hodge_declaration("unit-chain", (1, 1, 1, 1, 1, 1), b1, b2)
    weighted = _hodge_declaration("shared-edge-weight-four", (1, 1, 1, 1, 1, 4), b1, b2)
    vertex_order = patch.patch.vertex_ids
    square_curvature = dict((
        (9, Fraction(1, 2)), (10, Fraction(1, 6)), (11, Fraction(2, 3)),
        (19, Fraction(1, 2)), (20, Fraction(1, 6)),
    ))
    rhombus_curvature = dict((
        (9, Fraction(2, 3)), (10, Fraction(0)), (11, Fraction(2, 3)),
        (19, Fraction(1, 3)), (20, Fraction(1, 3)),
    ))
    curvatures = (
        CurvatureDeclaration(
            "equilateral-triangle-plus-square", (1,) * 6,
            (Fraction(1, 3),) * 3, (Fraction(1, 2),) * 4,
            tuple((vertex, square_curvature[vertex]) for vertex in vertex_order),
            sum(square_curvature.values(), Fraction()), True, True,
        ),
        CurvatureDeclaration(
            "equilateral-triangle-plus-sixty-degree-rhombus", (1,) * 6,
            (Fraction(1, 3),) * 3,
            (Fraction(2, 3), Fraction(1, 3), Fraction(2, 3), Fraction(1, 3)),
            tuple((vertex, rhombus_curvature[vertex]) for vertex in vertex_order),
            sum(rhombus_curvature.values(), Fraction()), True, True,
        ),
    )
    return _seal(GeometryCensus(
        patch.digest, patch.patch.chain_ranks, patch.patch.homology_free_ranks,
        (unit, weighted), all(row.nullities_match_betti for row in (unit, weighted)),
        tuple(row.trace for row in unit.degrees)
        != tuple(row.trace for row in weighted.degrees), curvatures,
        curvatures[0].edge_squared_lengths == curvatures[1].edge_squared_lengths,
        curvatures[0].boundary_curvature_over_pi
        != curvatures[1].boundary_curvature_over_pi,
        curvatures[0].total_curvature_over_pi
        == curvatures[1].total_curvature_over_pi == 2,
        False, False, "",
    ))


@dataclass(frozen=True, slots=True)
class CostCandidate:
    identifier: str
    primitive_cells: int
    fanout_materializations: int
    critical_path: int
    score: int


@dataclass(frozen=True, slots=True)
class CostModelCensus:
    identifier: str
    primitive_weight: int
    fanout_weight: int
    candidates: tuple[CostCandidate, CostCandidate]
    winner: str
    semantic_function: str
    derivative: str
    same_semantics_and_derivative: bool
    cost_is_declared_not_intrinsic: bool


def _cost_models() -> tuple[CostModelCensus, CostModelCensus]:
    features = (("eml-expanded", 3, 0, 2), ("eml-shared", 2, 1, 2))
    rows = []
    for identifier, primitive_weight, fanout_weight in (
        ("compute-dominant", 10, 1), ("fanout-dominant", 1, 4),
    ):
        candidates = tuple(CostCandidate(
            name, primitive, fanout, depth,
            primitive_weight * primitive + fanout_weight * fanout,
        ) for name, primitive, fanout, depth in features)
        winner = min(candidates, key=lambda row: (row.score, row.identifier)).identifier
        rows.append(CostModelCensus(
            identifier, primitive_weight, fanout_weight, candidates, winner,
            "exp(exp(x))-x", "exp(exp(x))*exp(x)-1", True, True,
        ))
    return tuple(rows)  # type: ignore[return-value]


@dataclass(frozen=True, slots=True)
class AffineScheduleRecord:
    identifier: str
    formula: str
    execution_order: tuple[tuple[int, int], ...]
    dependence_checks: int
    dependence_failures: int
    legal: bool


@dataclass(frozen=True, slots=True)
class AffineScheduleComparison:
    iteration_domain: tuple[tuple[int, int], ...]
    dependence_relation: tuple[tuple[tuple[int, int], tuple[int, int]], ...]
    schedules: tuple[AffineScheduleRecord, ...]
    legal_schedule_count: int
    operation_instance_count: int
    legal_schedules_retain_instance_set: bool
    compact_term: str
    distributed_term: str
    compact_operation_multiset: tuple[tuple[str, int], ...]
    distributed_operation_multiset: tuple[tuple[str, int], ...]
    exact_polynomial_equality: bool
    decomposition_changes_operation_instances: bool
    distributivity_is_affine_schedule_change: bool
    bounded_existing_technique_comparison: bool
    digest: str


def _affine_comparison() -> AffineScheduleComparison:
    from sage.all import PolynomialRing, ZZ

    domain = tuple((i, j) for i in range(2) for j in range(3))
    dependencies = tuple(((i, j), (i, j + 1)) for i in range(2) for j in range(2))
    schedule_specs = (
        ("row-major", "theta(i,j)=(i,j)", lambda point: (point[0], point[1])),
        ("interchanged", "theta(i,j)=(j,i)", lambda point: (point[1], point[0])),
        ("reverse-reduction", "theta(i,j)=(i,-j)", lambda point: (point[0], -point[1])),
    )
    schedules = []
    for identifier, formula, key in schedule_specs:
        failures = sum(not key(source) < key(target) for source, target in dependencies)
        schedules.append(AffineScheduleRecord(
            identifier, formula, tuple(sorted(domain, key=key)), len(dependencies),
            failures, failures == 0,
        ))
    ring = PolynomialRing(ZZ, names=("x", "y", "z")); x, y, z = ring.gens()
    compact = x * (y + z); distributed = x * y + x * z
    return _seal(AffineScheduleComparison(
        domain, dependencies, tuple(schedules), sum(row.legal for row in schedules),
        len(domain), True, "x*(y+z)", "x*y+x*z",
        (("add", 1), ("mul", 1)), (("add", 1), ("mul", 2)),
        compact == distributed, True, False, True, "",
    ))


@dataclass(frozen=True, slots=True)
class ObservableControls:
    canonical_metric_inferred_from_incidence: bool
    canonical_cost_inferred_from_semantics: bool
    equal_jacobian_implies_equal_numerical_stability: bool
    acyclic_cone_implies_isometric_fold: bool
    hodge_trace_is_topological_invariant: bool
    unit_edge_lengths_determine_face_angles: bool
    legal_schedule_can_change_algebraic_decomposition: bool
    branch_conditioning_extended_through_discriminant: bool
    universal_observable_ontology_claimed: bool


@dataclass(frozen=True, slots=True)
class Work200InteractionObservableScreenReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    jacobian_stability: JacobianStabilityCensus
    branch_conditioning: BranchConditioningCensus
    paths: DirectedPathCensus
    eml_distortion: FoldDistortionCensus
    factor_distortion: FoldDistortionCensus
    geometry: GeometryCensus
    cost_models: tuple[CostModelCensus, CostModelCensus]
    affine_comparison: AffineScheduleComparison
    controls: ObservableControls
    surviving_relations: tuple[str, ...]
    counterexamples: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
        for path, expected in SOURCE_PINS
    )


def build_work200_interaction_observable_screen_report(
) -> Work200InteractionObservableScreenReport:
    eml_map = w199._eml_chain_map()
    factor_map = w199._factor_coordinate_chain_map()
    costs = _cost_models()
    return _seal(Work200InteractionObservableScreenReport(
        WORK200_IDENTIFIER, SOURCE_PINS, _jacobian_stability(),
        _branch_conditioning(), _directed_paths(),
        _graph_distortion(eml_map, True), _graph_distortion(factor_map, True),
        _geometry(), costs, _affine_comparison(), ObservableControls(
            False, False, False, False, False, False, False, False, False,
        ),
        (
            "COPY is the tangent diagonal: pulling the fresh factor Jacobian back along COPY gives the named Jacobian",
            "EML sharing is the same diagonal mechanism for both values and first derivatives",
            "branch jets transport with the sheet local system while conditioning worsens toward the excluded discriminant",
            "acyclic fold cones coexist with positive unit-metric distortion",
            "Hodge nullities retain homology while traces depend on the declared chain metric",
            "Gauss--Bonnet total curvature survives two declared unit-edge face geometries while local curvature moves",
            "affine schedules reorder a fixed operation family whereas distributivity changes the decomposition",
        ),
        (
            "equal functions and Jacobians have different declared local-error coefficients under independent versus correlated occurrence noise",
            "the two EML cost models select opposite winners",
            "the overlap triangle has path excess one while the disjoint square has zero",
            "both acyclic-cone folds have nonzero metric distance decrease",
            "unit-chain and weighted Hodge traces differ on the same integral disk",
            "unit edge lengths admit different square/rhombus angle and curvature distributions",
            "the illegal reverse reduction schedule violates every declared dependence",
        ),
        (
            "the local error coefficients are declared first-order models, not IEEE error proofs",
            "no metric, Hodge star, angle, curvature, or hardware cost is inferred from incidence alone",
            "local boundary curvature does not imply a global CAT statement",
            "Hodge trace is not promoted as a topological invariant",
            "affine schedule legality does not certify algebraic decomposition rewrites",
            "the bounded schedule panel is not a performance benchmark or full e-graph comparison",
            "conditioning is not extended through the root discriminant",
            "no universal observable or cost ontology is frozen",
        ), "",
    ))


def verify_work200_interaction_observable_screen_report(
    report: Work200InteractionObservableScreenReport, *, check_files: bool = True,
    check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work200InteractionObservableScreenReport:
            return False
        if report.identifier != WORK200_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if check_files and not _pins_valid():
            return False
        jacobian = report.jacobian_stability
        if not (
            jacobian.eml_input == 0 and jacobian.eml_shared_value == "e"
            and jacobian.eml_expanded_derivative == jacobian.eml_shared_derivative == "e-1"
            and jacobian.eml_chain_rule_exact
            and jacobian.eml_expanded_independent_error_coefficient == "e+2"
            and jacobian.eml_shared_correlated_error_coefficient == "e"
            and jacobian.eml_shared_error_advantage == 2
            and jacobian.factor_sample == (2, 1, -1)
            and jacobian.factor_named_gradient == (0, 2, 2)
            and jacobian.factor_fresh_gradient == (1, 2, -1, 2)
            and jacobian.copy_pullback_gradient == jacobian.factor_named_gradient
            and jacobian.copy_chain_rule_exact
            and (jacobian.factor_independent_error_coefficient,
                 jacobian.factor_copy_correlated_error_coefficient,
                 jacobian.factor_copy_error_advantage) == (6, 4, 2)
            and not jacobian.equal_function_forces_equal_error_model
        ):
            return False
        branch = report.branch_conditioning
        if not (
            branch.jet_formula == "dy/dx=1/(2y)"
            and branch.base_radii == (1, Fraction(1, 4), Fraction(1, 16), Fraction(1, 64))
            and branch.root_magnitudes == (1, Fraction(1, 2), Fraction(1, 4), Fraction(1, 8))
            and branch.derivative_magnitudes == (Fraction(1, 2), 1, 2, 4)
            and branch.strictly_worsens_toward_discriminant
            and branch.work196_jet_transport_failures == 0
            and branch.work196_deck_jet_partner
            and not branch.derivative_defined_at_discriminant
            and not branch.bounded_conditioning_near_discriminant_claimed
        ):
            return False
        paths = report.paths
        if not (
            (paths.triangle_cell, paths.triangle_route_lengths,
             paths.triangle_path_excess) == (23, (2, 1), 1)
            and (paths.square_cell, paths.square_route_lengths,
                 paths.square_path_excess) == (31, (2, 2), 0)
            and (paths.eml_expanded_primitive_count, paths.eml_shared_primitive_count,
                 paths.eml_expanded_depth, paths.eml_shared_depth) == (3, 2, 2, 2)
            and (paths.hdag_word_count, paths.hdag_target_count) == (40, 6)
            and paths.hdag_minimum_length_profile == ((0, 1), (1, 3), (2, 2))
            and paths.hdag_excess_profile == ((0, 10), (2, 30))
            and (paths.hdag_total_excess, paths.hdag_maximum_excess) == (60, 2)
            and not paths.equal_endpoints_force_equal_path_cost
        ):
            return False
        eml, factor = report.eml_distortion, report.factor_distortion
        if not (
            (eml.source_vertices, eml.target_vertices,
             eml.connected_unordered_pair_checks) == (35, 21, 70)
            and eml.distance_decrease_profile == ((0, 21), (1, 42), (2, 7))
            and (eml.maximum_additive_distance_decrease,
                 eml.identified_unordered_pairs) == (2, 21)
            and (eml.source_diameter, eml.target_diameter) == (3, 2)
            and eml.release_nonexpanding_failures == 0 and eml.cone_acyclic
            and not eml.zero_distortion_forced_by_acyclic_cone
            and (factor.source_vertices, factor.target_vertices,
                 factor.connected_unordered_pair_checks) == (4, 2, 6)
            and factor.distance_decrease_profile == ((0, 3), (2, 3))
            and (factor.maximum_additive_distance_decrease,
                 factor.identified_unordered_pairs) == (2, 3)
            and (factor.source_diameter, factor.target_diameter) == (2, 1)
            and factor.release_nonexpanding_failures == 0 and factor.cone_acyclic
            and not factor.zero_distortion_forced_by_acyclic_cone
        ):
            return False
        geometry = report.geometry
        if not (
            geometry.chain_ranks == (5, 6, 2) and geometry.betti_numbers == (1, 0, 0)
            and len(geometry.hodge_declarations) == 2
            and geometry.hodge_nullities_agree and geometry.hodge_traces_differ
            and tuple(tuple(row.nullity for row in declaration.degrees)
                      for declaration in geometry.hodge_declarations)
                == ((1, 0, 0), (1, 0, 0))
            and tuple(tuple(row.trace for row in declaration.degrees)
                      for declaration in geometry.hodge_declarations)
                == ((12, 19, 7), (Fraction(21, 2), Fraction(47, 2), 13))
            and len(geometry.curvature_declarations) == 2
            and geometry.same_unit_edge_lengths
            and geometry.curvature_distributions_differ
            and geometry.total_curvature_agrees
            and all(row.total_curvature_over_pi == 2
                    and row.gauss_bonnet_disk_exact
                    and row.all_face_triangle_inequalities_strict
                    for row in geometry.curvature_declarations)
            and not geometry.incidence_selects_unique_hodge_metric
            and not geometry.unit_lengths_select_unique_face_angles
        ):
            return False
        costs = report.cost_models
        if not (
            len(costs) == 2 and costs[0].winner == "eml-shared"
            and costs[1].winner == "eml-expanded"
            and tuple(tuple(row.score for row in cost.candidates) for cost in costs)
                == ((30, 21), (3, 6))
            and all(cost.same_semantics_and_derivative and cost.cost_is_declared_not_intrinsic
                    for cost in costs)
        ):
            return False
        affine = report.affine_comparison
        if not (
            len(affine.iteration_domain) == 6 and len(affine.dependence_relation) == 4
            and len(affine.schedules) == 3 and affine.legal_schedule_count == 2
            and tuple(row.dependence_failures for row in affine.schedules) == (0, 0, 4)
            and affine.operation_instance_count == 6
            and affine.legal_schedules_retain_instance_set
            and affine.compact_operation_multiset == (("add", 1), ("mul", 1))
            and affine.distributed_operation_multiset == (("add", 1), ("mul", 2))
            and affine.exact_polynomial_equality
            and affine.decomposition_changes_operation_instances
            and not affine.distributivity_is_affine_schedule_change
            and affine.bounded_existing_technique_comparison
        ):
            return False
        if any(asdict(report.controls).values()):
            return False
        return (len(report.surviving_relations), len(report.counterexamples),
                len(report.nonclaims)) == (7, 7, 8)
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work200InteractionObservableScreenReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work200_interaction_observable_screen_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("copy-chain-broken", replace(report, jacobian_stability=replace(
            report.jacobian_stability, copy_chain_rule_exact=False), digest=""), True),
        ("stability-conflated", replace(report, jacobian_stability=replace(
            report.jacobian_stability, equal_function_forces_equal_error_model=True),
            digest=""), True),
        ("discriminant-crossed", replace(report, branch_conditioning=replace(
            report.branch_conditioning, derivative_defined_at_discriminant=True),
            digest=""), True),
        ("triangle-excess-erased", replace(report, paths=replace(
            report.paths, triangle_path_excess=0), digest=""), True),
        ("eml-distortion-erased", replace(report, eml_distortion=replace(
            report.eml_distortion, maximum_additive_distance_decrease=0), digest=""), True),
        ("cone-made-isometry", replace(report, controls=replace(
            report.controls, acyclic_cone_implies_isometric_fold=True), digest=""), True),
        ("hodge-traces-conflated", replace(report, geometry=replace(
            report.geometry, hodge_traces_differ=False), digest=""), True),
        ("curvature-made-unique", replace(report, geometry=replace(
            report.geometry, curvature_distributions_differ=False), digest=""), True),
        ("cost-winner-frozen", replace(report, cost_models=(
            report.cost_models[0], replace(report.cost_models[1], winner="eml-shared")),
            digest=""), True),
        ("illegal-schedule-admitted", replace(report, affine_comparison=replace(
            report.affine_comparison, legal_schedule_count=3), digest=""), True),
        ("schedule-is-decomposition", replace(report, affine_comparison=replace(
            report.affine_comparison, distributivity_is_affine_schedule_change=True),
            digest=""), True),
        ("metric-ontology", replace(report, controls=replace(
            report.controls, canonical_metric_inferred_from_incidence=True), digest=""), True),
        ("observable-ontology", replace(report, controls=replace(
            report.controls, universal_observable_ontology_claimed=True), digest=""), True),
    )
    return tuple((label, not verify_work200_interaction_observable_screen_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check() -> Work200InteractionObservableScreenReport:
    report = build_work200_interaction_observable_screen_report()
    if not verify_work200_interaction_observable_screen_report(report):
        raise AssertionError("Work200 verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work200 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
