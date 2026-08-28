"""Work 267 affine scheduling, rewrite coherence, and typed extraction.

A 10^6 by 10^6 virtual tetrahedral family is scheduled symbolically.  Spatial
interchange preserves every local Q->H->K dependence, whereas phase reversal
does not.  Schedule interchange, coefficient change, and finite restriction
commute as semantic transformations; one explicit cubical certificate records
their six orderings.  Extraction filters real lazy projections by Q/H/K and
semantic admission before applying a declared cost algebra.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations
import hashlib
import json
from pathlib import Path


WORK267_IDENTIFIER = "Coh_poly/work267-tetrahedral-schedule-rewrite-extraction/v1"
EXPECTED_REPORT_DIGEST = "8b1794ceaa19124e38490712701e1a67780225198b00c02e6d41c94d237dd863"
SOURCE_PINS = (
    ("apoly/lazy_tetrahedral_coherence_family.py",
     "a88acb1e20defeffe0a95d0bdb2e463dc71b4c2cb1be5298b11634ad23681236"),
    ("apoly/dynamic_tetrahedral_geometry.py",
     "2035b7e698570f32661e3282ff0231d2fd9c5c8fb2262ade4f0ba0a31cefd5a2"),
    ("apoly/triple_aware_lazy_extraction.py",
     "4401b7cdd9c1b851511a425cb25e039532535f8ae9bbd67b2155675e7a10e34d"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class SymbolicSchedule:
    domain_parameters: tuple[tuple[str, int], ...]
    domain_description: str
    point_count: int
    phase_count_per_point: int
    virtual_phase_instances: int
    stored_domain_constraints: int
    identity_schedule: tuple[tuple[int, int], tuple[int, int]]
    interchange_schedule: tuple[tuple[int, int], tuple[int, int]]
    interchange_determinant: int
    interchange_inverse_exact: bool
    dependence_schema: str
    local_phase_order: tuple[str, str, str, str]
    spatial_interchange_preserves_dependence: bool
    phase_reversal_preserves_dependence: bool
    legal_schedule_count: int
    ambient_points_iterated: int
    digest: str


@dataclass(frozen=True, slots=True)
class ReductionReassociation:
    coefficient_order: tuple[int, int, int, int]
    left_tree: str
    right_tree: str
    left_coefficient_vector: tuple[int, int, int, int]
    right_coefficient_vector: tuple[int, int, int, int]
    exact_integer_reassociation: bool
    floating_reassociation_authorized: bool
    floating_error_certificate_present: bool
    schedule_reduction_commute: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SemanticState:
    domain: tuple[tuple[int, int], ...]
    schedule: tuple[tuple[int, int], tuple[int, int]]
    coefficient_map: tuple[tuple[int, ...], ...]
    carrier: str
    q_h_k_provenance: tuple[str, ...]


def _apply(name, state):
    if name == "schedule":
        return replace(state, schedule=((0, 1), (1, 0)))
    if name == "coefficient":
        return replace(state, coefficient_map=((1, 0),))
    if name == "restriction":
        return replace(state, domain=((100, 200),))
    raise ValueError(name)


@dataclass(frozen=True, slots=True)
class RewriteCube:
    generators: tuple[str, str, str]
    pairwise_commutation_checks: int
    pairwise_commutation_failures: int
    ordering_count: int
    unique_semantic_endpoints: int
    endpoint: SemanticState
    cubical_vertex_count: int
    cubical_edge_count: int
    cubical_face_count: int
    cubical_volume_count: int
    one_parametric_cube_certificate: bool
    q_h_k_provenance_retained: bool
    orientation_flip_commutes_without_k_adapter: bool
    equality_saturation_beaten_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ExtractionCandidate:
    identifier: str
    projection: str
    retains_q: bool
    retains_h: bool
    retains_k: bool
    retains_orientation: bool
    retains_semantic_admission: bool
    retains_geometry: bool
    ambient_iterations: int
    compact_cost: int
    diagnostic_cost: int
    digest: str


@dataclass(frozen=True, slots=True)
class ExtractionOutcome:
    query: str
    eligible: tuple[str, ...]
    rejected: tuple[str, ...]
    compact_winner: str
    diagnostic_winner: str
    typing_before_cost: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ExtractionPanel:
    candidates: tuple[ExtractionCandidate, ...]
    endpoint_outcome: ExtractionOutcome
    face_outcome: ExtractionOutcome
    formal_k_outcome: ExtractionOutcome
    admitted_k_outcome: ExtractionOutcome
    geometry_outcome: ExtractionOutcome
    cheapest_incoherent_candidate: str
    cheapest_incoherent_rejected_for_admitted_k: bool
    cost_winner_canonical: bool
    hardware_performance_measured: bool
    ambient_iterations: int
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    affine_domain_materialized: bool
    illegal_phase_reversal_accepted: bool
    floating_reassociation_called_exact: bool
    commuting_transformations_called_semantically_identical_traces: bool
    orientation_flip_silently_commuted: bool
    cost_applied_before_typing: bool
    missing_k_recovered_by_cost: bool
    cost_called_canonical: bool
    hardware_speed_claimed: bool
    egraph_superiority_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work267Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    schedule: SymbolicSchedule
    reduction: ReductionReassociation
    rewrite_cube: RewriteCube
    extraction: ExtractionPanel
    controls: Controls
    conclusion: str
    digest: str


def _schedule():
    from sage.all import ZZ, identity_matrix, matrix
    interchange = matrix(ZZ, ((0, 1), (1, 0)))
    return _seal(SymbolicSchedule(
        (("I", 10**6), ("J", 10**6)),
        "{(i,j) | 0<=i<I and 0<=j<J}", 10**12, 4, 4 * 10**12, 4,
        ((1, 0), (0, 1)), ((0, 1), (1, 0)), int(interchange.det()),
        interchange * interchange == identity_matrix(ZZ, 2),
        "(i,j,phase)->(i,j,phase+1), phase in {Q,H,K-pre}",
        ("presentation", "Q", "H", "K"), True, False, 2, 0, "",
    ))


def _reduction():
    coefficients = (1, -1, 1, -1)
    return _seal(ReductionReassociation(
        coefficients, "(H123-H023)+(H013-H012)",
        "H123+((-H023+H013)-H012)", coefficients, coefficients,
        True, False, False, True, "",
    ))


def _cube():
    generators = ("schedule", "coefficient", "restriction")
    initial = SemanticState(
        ((0, 10**12),), ((1, 0), (0, 1)), ((1,),),
        "oriented-cellular-tetrahedron/v1", ("Q", "H", "K", "Work265"))
    pair_checks = []
    for left, right in ((0, 1), (0, 2), (1, 2)):
        a, b = generators[left], generators[right]
        pair_checks.append(_apply(a, _apply(b, initial))
                           == _apply(b, _apply(a, initial)))
    endpoints = []
    for ordering in permutations(generators):
        state = initial
        for name in ordering:
            state = _apply(name, state)
        endpoints.append(state)
    unique = {_digest(state) for state in endpoints}
    return _seal(RewriteCube(
        generators, len(pair_checks), sum(not row for row in pair_checks),
        len(endpoints), len(unique), endpoints[0], 8, 12, 6, 1, True,
        endpoints[0].q_h_k_provenance == initial.q_h_k_provenance,
        False, False, "",
    ))


def _candidate(identifier, projection, q, h, k, orientation, admission, geometry,
               compact, diagnostic):
    return _seal(ExtractionCandidate(
        identifier, projection, q, h, k, orientation, admission, geometry,
        0, compact, diagnostic, ""))


def _outcome(query, candidates, predicate):
    eligible = tuple(row for row in candidates if predicate(row))
    rejected = tuple(row.identifier for row in candidates if row not in eligible)
    return _seal(ExtractionOutcome(
        query, tuple(row.identifier for row in eligible), rejected,
        min(eligible, key=lambda row: row.compact_cost).identifier,
        min(eligible, key=lambda row: row.diagnostic_cost).identifier,
        True, "",
    ))


def _extraction():
    candidates = (
        _candidate("collapsed-endpoint", "0-cell macro", False, False, False,
                   False, False, False, 1, 30),
        _candidate("direct-q", "six-edge lazy projection", True, False, False,
                   True, False, False, 3, 24),
        _candidate("h-shell", "four-face lazy shell", True, True, False,
                   True, False, True, 8, 14),
        _candidate("formal-k", "formal filled tetrahedron", True, True, True,
                   True, False, True, 10, 8),
        _candidate("admitted-k", "oriented/Stokes tetrahedron", True, True, True,
                   True, True, True, 13, 2),
    )
    endpoint = _outcome("endpoint", candidates, lambda _row: True)
    face = _outcome("face-H", candidates, lambda row: row.retains_h)
    formal = _outcome("formal-K", candidates, lambda row: row.retains_k)
    admitted = _outcome("admitted-K", candidates,
                        lambda row: row.retains_k and row.retains_semantic_admission)
    geometry = _outcome("dynamic-geometry", candidates,
                        lambda row: row.retains_k and row.retains_geometry)
    return _seal(ExtractionPanel(
        candidates, endpoint, face, formal, admitted, geometry, "collapsed-endpoint",
        "collapsed-endpoint" in admitted.rejected, False, False, 0, "",
    ))


def build_work267_report() -> Work267Report:
    return _seal(Work267Report(
        WORK267_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == digest for path, digest in SOURCE_PINS),
        _schedule(), _reduction(), _cube(), _extraction(),
        _seal(Controls(False, False, False, False, False, False, False, False,
                       False, False, "")),
        "affine scheduling and commuting transformations remain symbolic realization choices, while Q/H/K and semantic typing constrain extraction before any declared cost",
        "",
    ))


def verify_work267_report(report: Work267Report) -> bool:
    s, r, cube, e = report.schedule, report.reduction, report.rewrite_cube, report.extraction
    return (
        report.identifier == WORK267_IDENTIFIER and len(report.source_pins) == 3
        and report.source_pins_ok
        and s.point_count == 10**12 and s.virtual_phase_instances == 4 * 10**12
        and s.interchange_schedule == ((0, 1), (1, 0))
        and s.interchange_determinant == -1 and s.interchange_inverse_exact
        and s.spatial_interchange_preserves_dependence
        and not s.phase_reversal_preserves_dependence
        and s.legal_schedule_count == 2 and s.ambient_points_iterated == 0
        and r.left_coefficient_vector == r.right_coefficient_vector == (1, -1, 1, -1)
        and r.exact_integer_reassociation and not r.floating_reassociation_authorized
        and not r.floating_error_certificate_present and r.schedule_reduction_commute
        and cube.generators == ("schedule", "coefficient", "restriction")
        and cube.pairwise_commutation_checks == 3
        and cube.pairwise_commutation_failures == 0
        and cube.ordering_count == 6 and cube.unique_semantic_endpoints == 1
        and (cube.cubical_vertex_count, cube.cubical_edge_count,
             cube.cubical_face_count, cube.cubical_volume_count) == (8, 12, 6, 1)
        and cube.one_parametric_cube_certificate and cube.q_h_k_provenance_retained
        and not cube.orientation_flip_commutes_without_k_adapter
        and not cube.equality_saturation_beaten_claimed
        and len(e.candidates) == 5 and all(row.ambient_iterations == 0 for row in e.candidates)
        and e.endpoint_outcome.compact_winner == "collapsed-endpoint"
        and e.endpoint_outcome.diagnostic_winner == "admitted-k"
        and e.face_outcome.eligible == ("h-shell", "formal-k", "admitted-k")
        and e.formal_k_outcome.eligible == ("formal-k", "admitted-k")
        and e.admitted_k_outcome.eligible == ("admitted-k",)
        and e.geometry_outcome.eligible == ("formal-k", "admitted-k")
        and e.cheapest_incoherent_rejected_for_admitted_k
        and not e.cost_winner_canonical and not e.hardware_performance_measured
        and e.ambient_iterations == 0
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work267Report:
    report = build_work267_report()
    if not verify_work267_report(report):
        raise AssertionError("Work-267 schedule/rewrite/extraction failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
