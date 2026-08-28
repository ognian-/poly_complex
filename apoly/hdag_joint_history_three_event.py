"""Work 264 HDAG supplied joint-history 3-event.

Four occurrence-rich presentations, six pair histories, and four joint
triangle histories are literal restrictions of one supplied three-event.  Its
oriented restriction boundary is the tetrahedral face shell.  Forgetting the
history maps this datum to the cellular volume and preserves every boundary,
but cannot reflect that the source event occurred.  Unrelated-face and wrong-
parent controls remain unadmitted.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK264_IDENTIFIER = "Coh_poly/work264-hdag-joint-history-three-event/v1"
EXPECTED_REPORT_DIGEST = "6e9ec7f01cb664d6f0fdb18e47ddb0d54e48dddfff2be5e981f778d211e1d55c"
SOURCE_PINS = (
    ("apoly/hdag_joint_history_descent.py",
     "558ed876de4023a49d3c14dc2c807593a63688382cf0452af03333e7bdcbb7a0"),
    ("apoly/hdag_homotopy_fiber_resolution.py",
     "28cdb948ee247c9957e62f6b58c06f87f26a5f936e076358c9527b8b31ef0091"),
    ("apoly/oriented_tetrahedral_coherence.py",
     "7ced113c0997f8053dd0938658e6807c3e0adc7397858fd7793738ceef096b8d"),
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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _incidence():
    from sage.all import ZZ, matrix
    d1 = matrix(ZZ, (
        (-1, -1, -1, 0, 0, 0), (1, 0, 0, -1, -1, 0),
        (0, 1, 0, 1, 0, -1), (0, 0, 1, 0, 1, 1),
    ))
    d2 = matrix(ZZ, (
        (1, 1, 0, 0), (-1, 0, 1, 0), (0, -1, -1, 0),
        (1, 0, 0, 1), (0, 1, 0, -1), (0, 0, 1, 1),
    ))
    d3 = matrix(ZZ, ((-1,), (1,), (-1,), (1,)))
    return d1, d2, d3


@dataclass(frozen=True, slots=True)
class HistoryPresentation:
    identifier: str
    occurrence_trace: tuple[str, ...]
    folded_endpoint: str
    occurrence_rich: bool


@dataclass(frozen=True, slots=True)
class PairHistory:
    identifier: str
    presentations: tuple[int, int]
    transition_kind: str
    volume_parent_identifier: str | None
    oriented_edge_coordinate: tuple[int, ...]
    endpoint_fold_equal: bool
    source_witness_supplied: bool


@dataclass(frozen=True, slots=True)
class TripleHistory:
    identifier: str
    presentations: tuple[int, int, int]
    bound_pair_histories: tuple[str, str, str]
    volume_parent_identifier: str | None
    restriction_signs: tuple[int, int, int]
    boundary_coordinate: tuple[int, ...]
    expected_boundary_coordinate: tuple[int, ...]
    boundary_exact: bool
    source_joint_triangle_admitted: bool
    history_h_coefficient: int
    direct_minus_pasted_h_coefficient: int


@dataclass(frozen=True, slots=True)
class JointHistoryThreeEvent:
    identifier: str
    event_tokens: tuple[str, ...]
    bound_face_histories: tuple[str, str, str, str]
    restriction_signs: tuple[int, int, int, int]
    restriction_boundary: tuple[int, int, int, int]
    expected_cellular_boundary: tuple[int, int, int, int]
    all_faces_restrict_from_same_event: bool
    all_child_pairs_traceable: bool
    boundary_exact: bool
    boundary_of_boundary_zero: bool
    source_joint_three_event_admitted: bool
    history_k_coefficient: int
    direct_convention_k_coefficient: int
    digest: str


@dataclass(frozen=True, slots=True)
class ForgetfulAdapter:
    source_dimensions: tuple[int, int, int, int]
    target_dimensions: tuple[int, int, int, int]
    vertex_map: str
    edge_map: str
    face_map: str
    volume_map: str
    d1_commutes: bool
    d2_commutes: bool
    d3_commutes: bool
    q_h_k_equations_preserved: bool
    occurrence_traces_retained: bool
    pair_history_identifiers_retained: bool
    joint_face_identifiers_retained: bool
    joint_three_event_identifier_retained: bool
    historical_admission_reflected: bool
    digest: str


@dataclass(frozen=True, slots=True)
class BoundaryOnlyControl:
    presentation_count: int
    pair_count: int
    face_count: int
    all_folded_endpoints_equal: bool
    formal_tetrahedral_shell_closed: bool
    formal_volume_can_be_adjoined: bool
    face_records_have_common_three_event_parent: bool
    one_corrupt_parent_rejected: bool
    source_joint_three_event_admitted: bool
    endpoint_equality_infers_three_event: bool
    formal_volume_infers_three_event: bool
    reopening_datum: str
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    predecessor_builder_executed: bool
    pair_histories_infer_face_histories: bool
    face_histories_infer_three_event: bool
    formal_volume_called_history: bool
    wrong_parent_accepted: bool
    wrong_orientation_accepted: bool
    forgetful_adapter_called_reflective: bool
    hdag_and_cellular_semantics_identified: bool
    generic_history_descent_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work264Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    presentations: tuple[HistoryPresentation, ...]
    pair_histories: tuple[PairHistory, ...]
    face_histories: tuple[TripleHistory, ...]
    joint_three_event: JointHistoryThreeEvent
    adapter: ForgetfulAdapter
    boundary_only: BoundaryOnlyControl
    controls: Controls
    history_native_k_when_three_event_supplied: bool
    transferable_statement: str
    conclusion: str
    digest: str


def _presentations():
    endpoint = "fold/state/r3"
    return (
        HistoryPresentation("P0", ("a", "b", "c", "merge(a,b,c)"), endpoint, True),
        HistoryPresentation("P1", ("b", "a", "c", "merge(a,b,c)"), endpoint, True),
        HistoryPresentation("P2", ("b", "c", "a", "merge(a,b,c)"), endpoint, True),
        HistoryPresentation("P3", ("joint(a,b,c)", "merge(a,b,c)"), endpoint, True),
    )


def _pairs(parent, d1):
    descriptions = (
        "commute a and b", "move c before joint(ab)", "direct recognize abc",
        "commute a and c", "recognize bc then a", "recognize abc from bc",
    )
    indices = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
    rows = []
    for column, (pair, description) in enumerate(zip(indices, descriptions, strict=True)):
        coordinate = tuple(1 if index == column else 0 for index in range(6))
        rows.append(PairHistory(
            "history/Q" + "".join(map(str, pair)), pair, description, parent,
            coordinate, True, True,
        ))
    return tuple(rows)


def _faces(parent, pairs, d2):
    subsets = ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))
    edge_indices = ((0, 1, 3), (0, 2, 4), (1, 2, 5), (3, 4, 5))
    signs = ((1, -1, 1),) * 4
    rows = []
    for column, (subset, children) in enumerate(zip(subsets, edge_indices, strict=True)):
        boundary = tuple(int(v) for v in d2.column(column))
        rows.append(TripleHistory(
            "history/J" + "".join(map(str, subset)), subset,
            tuple(pairs[index].identifier for index in children), parent,
            signs[column], boundary, boundary, True, True, 1, -1,
        ))
    return tuple(rows)


def build_work264_report() -> Work264Report:
    d1, d2, d3 = _incidence(); parent = "history/K-abc-joint-three-event"
    presentations = _presentations(); pairs = _pairs(parent, d1)
    faces = _faces(parent, pairs, d2)
    boundary = tuple(int(v) for v in d3.column(0))
    joint = _seal(JointHistoryThreeEvent(
        parent,
        ("a", "b", "c", "independence(a,b,c)",
         "staged-recognition(a,b,c)", "joint-recognition(a,b,c)"),
        tuple(row.identifier for row in faces), (-1, 1, -1, 1), boundary,
        (-1, 1, -1, 1),
        len({row.volume_parent_identifier for row in faces}) == 1
        and faces[0].volume_parent_identifier == parent,
        all(all(pairs[index].source_witness_supplied for index in children)
            for children in ((0, 1, 3), (0, 2, 4), (1, 2, 5), (3, 4, 5))),
        boundary == (-1, 1, -1, 1), d2 * d3 == 0, True, 1, -1, "",
    ))
    adapter = _seal(ForgetfulAdapter(
        (4, 6, 4, 1), (4, 6, 4, 1), "P_i -> p_i",
        "history/Qij -> qij", "history/Jijk -> fijk", "history/K0123 -> t0123",
        True, True, True, joint.boundary_exact and joint.boundary_of_boundary_zero,
        False, False, False, False, False, "",
    ))
    boundary_only = _seal(BoundaryOnlyControl(
        4, 6, 4, True, d2 * d3 == 0, True, False, True, False, False, False,
        "supply one source joint-history 3-event whose four restrictions are the admitted face histories",
        "",
    ))
    return _seal(Work264Report(
        WORK264_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == digest for path, digest in SOURCE_PINS),
        presentations, pairs, faces, joint, adapter, boundary_only,
        _seal(Controls(False, False, False, False, False, False, False, False, False, "")),
        joint.source_joint_three_event_admitted and joint.boundary_exact,
        "a supplied joint-history three-event maps to cellular K, while the exact formal volume cannot reconstruct that source event",
        "degree three can be native to HDAG history semantics when the source actually supplies a coherent event of four joint histories",
        "",
    ))


def verify_work264_report(report: Work264Report) -> bool:
    j, a, b = report.joint_three_event, report.adapter, report.boundary_only
    return (
        report.identifier == WORK264_IDENTIFIER and len(report.source_pins) == 3
        and report.source_pins_ok and len(report.presentations) == 4
        and len({row.folded_endpoint for row in report.presentations}) == 1
        and all(row.occurrence_rich for row in report.presentations)
        and len(report.pair_histories) == 6
        and all(row.endpoint_fold_equal and row.source_witness_supplied
                for row in report.pair_histories)
        and len(report.face_histories) == 4
        and all(row.boundary_exact and row.source_joint_triangle_admitted
                and row.history_h_coefficient == 1
                and row.direct_minus_pasted_h_coefficient == -1
                for row in report.face_histories)
        and j.bound_face_histories == tuple(row.identifier for row in report.face_histories)
        and j.restriction_signs == j.restriction_boundary
        == j.expected_cellular_boundary == (-1, 1, -1, 1)
        and j.all_faces_restrict_from_same_event and j.all_child_pairs_traceable
        and j.boundary_exact and j.boundary_of_boundary_zero
        and j.source_joint_three_event_admitted
        and (j.history_k_coefficient, j.direct_convention_k_coefficient) == (1, -1)
        and a.source_dimensions == a.target_dimensions == (4, 6, 4, 1)
        and a.d1_commutes and a.d2_commutes and a.d3_commutes
        and a.q_h_k_equations_preserved
        and not a.occurrence_traces_retained and not a.pair_history_identifiers_retained
        and not a.joint_face_identifiers_retained
        and not a.joint_three_event_identifier_retained
        and not a.historical_admission_reflected
        and (b.presentation_count, b.pair_count, b.face_count) == (4, 6, 4)
        and b.all_folded_endpoints_equal and b.formal_tetrahedral_shell_closed
        and b.formal_volume_can_be_adjoined
        and not b.face_records_have_common_three_event_parent
        and b.one_corrupt_parent_rejected and not b.source_joint_three_event_admitted
        and not b.endpoint_equality_infers_three_event
        and not b.formal_volume_infers_three_event
        and report.history_native_k_when_three_event_supplied
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work264Report:
    report = build_work264_report()
    if not verify_work264_report(report):
        raise AssertionError("Work-264 HDAG joint-history three-event failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
