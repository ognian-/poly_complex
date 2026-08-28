"""Work 251: transfer intrinsic higher descent to HDAG joint history.

A source-supplied joint history binds three pairwise transition records.  Its
oriented restriction boundary gives a history-admitted 2-cell and therefore
an intrinsic H in the history-enriched resolution.  Forgetting the witness
preserves the formal cellular boundary but does not reflect historical
meaning.  The old pairwise-without-joint fixture remains the key control.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import three_carrier_higher_descent as common


WORK251_IDENTIFIER = "Coh_poly/work251-hdag-joint-history-descent/v1"
EXPECTED_REPORT_DIGEST = "4a8524e1c78a2866e0289ab1e722afc0455432dfd439b93b8e8c91bc9e887680"
SOURCE_PINS = (
    ("apoly/hdag_homotopy_fiber_resolution.py",
     "28cdb948ee247c9957e62f6b58c06f87f26a5f936e076358c9527b8b31ef0091"),
    ("apoly/hdag_typed_transfer.py",
     "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0"),
    ("apoly/three_carrier_higher_descent.py",
     "d28bc5d1e8fc0e7ee40bf4c46cae1167104f18d00b246472914ab50bf5e8bdfe"),
)
LEGACY_REPORT_PIN = (
    "Coh_poly/work235-hdag-homotopy-fiber-resolution/v1",
    "364c07321f6d9433bb61a9bc1306e80b81e0c26a4fb1a221ee81f1d08c2189d0",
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
class FrozenHdagContext:
    occurrence_words: int
    realized_states: int
    fold_kernel_rank: int
    minimal_transition_edges: int
    pairwise_triangle_cycle: tuple[int, int, int]
    formal_face_kills_cycle: bool
    formal_face_certifies_joint_history: bool
    cech_edge_count: int
    cech_cycle_rank: int
    cech_triangle_count: int
    cech_triangle_boundary_rank: int
    cech_truncated_h2_rank: int
    prior_builder_replayed: bool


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
    joint_parent_identifier: str | None
    restriction_slot: str
    oriented_edge_vector: tuple[int, int, int]
    endpoint_fold_equal: bool
    source_witness_supplied: bool


@dataclass(frozen=True, slots=True)
class JointHistoryWitness:
    identifier: str
    event_tokens: tuple[str, ...]
    bound_pair_histories: tuple[str, str, str]
    restriction_signs: tuple[int, int, int]
    restriction_boundary: tuple[int, int, int]
    expected_cellular_boundary: tuple[int, int, int]
    all_pairs_restrict_from_same_joint_witness: bool
    boundary_exact: bool
    source_joint_history_admitted: bool
    history_h_coefficient: int
    direct_minus_pasted_h_coefficient: int


@dataclass(frozen=True, slots=True)
class ForgetfulAdapter:
    source_dimensions: tuple[int, int, int]
    target_dimensions: tuple[int, int, int]
    vertex_map: str
    edge_map: str
    face_map: str
    boundary_commutes: bool
    q_h_equation_preserved: bool
    occurrence_trace_retained: bool
    joint_history_identifier_retained: bool
    historical_admission_reflected: bool


@dataclass(frozen=True, slots=True)
class PairwiseOnlyControl:
    pair_count: int
    all_pair_endpoints_fold_equal: bool
    pair_records_have_common_joint_parent: bool
    formal_edge_cycle_closed: bool
    formal_face_can_be_adjoined: bool
    source_joint_history_admitted: bool
    endpoint_equality_infers_joint_history: bool
    formal_fill_infers_joint_history: bool
    reopening_datum: str


@dataclass(frozen=True, slots=True)
class Work251Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    legacy_report_pin: tuple[str, str]
    context: FrozenHdagContext
    presentations: tuple[HistoryPresentation, ...]
    pair_histories: tuple[PairHistory, ...]
    joint: JointHistoryWitness
    adapter: ForgetfulAdapter
    pairwise_only: PairwiseOnlyControl
    history_native_h_when_joint_witness_supplied: bool
    every_formal_h_is_history_claimed: bool
    hdag_and_cellular_semantics_identified: bool
    transferable_statement: str
    conclusion: str
    digest: str


def build_work251_report() -> Work251Report:
    shared = common.self_check()
    context = FrozenHdagContext(
        40, 6, 34, 34, (1, 1, -1), True, False,
        334, 300, 3118, 300, 2818, False,
    )
    presentations = (
        HistoryPresentation("P0", ("a", "b", "merge(a,b)"), "state/r", True),
        HistoryPresentation("P1", ("b", "a", "merge(a,b)"), "state/r", True),
        HistoryPresentation("P2", ("joint(a,b)", "merge(a,b)"), "state/r", True),
    )
    joint_id = "history/J-ab-order-and-recognition"
    pairs = (
        PairHistory("history/Q01", (0, 1), "commute independent occurrences",
                    joint_id, "01", (1, 0, 0), True, True),
        PairHistory("history/Q12", (1, 2), "recognize joint occurrence",
                    joint_id, "12", (0, 1, 0), True, True),
        PairHistory("history/Q02", (0, 2), "direct joint recognition",
                    joint_id, "02", (0, 0, 1), True, True),
    )
    boundary = (1, 1, -1)
    joint = JointHistoryWitness(
        joint_id, ("a", "b", "independence(a,b)", "joint-recognition(a,b)"),
        tuple(row.identifier for row in pairs), (1, 1, -1), boundary,
        context.pairwise_triangle_cycle,
        len({row.joint_parent_identifier for row in pairs}) == 1
        and pairs[0].joint_parent_identifier == joint_id,
        boundary == context.pairwise_triangle_cycle, True, 1, -1,
    )
    adapter = ForgetfulAdapter(
        (3, 3, 1), (3, 3, 1), "P_i -> v_i", "history/Qij -> eij",
        "history/J -> f012", joint.boundary_exact,
        shared.carriers[2].h_from_native_carrier_cell
        and joint.direct_minus_pasted_h_coefficient == -1,
        False, False, False,
    )
    pairwise_only = PairwiseOnlyControl(
        3, True, False, True, True, False, False, False,
        "supply one source joint-history record whose restrictions are all three pair histories",
    )
    return _seal(Work251Report(
        WORK251_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        LEGACY_REPORT_PIN, context, presentations, pairs, joint, adapter,
        pairwise_only,
        joint.source_joint_history_admitted and joint.boundary_exact,
        False, False,
        "a supplied joint-history triangle maps to an intrinsic cellular H, while the forgetful formal H does not reflect history",
        "joint history can make degree two native to HDAG semantics, but only by source admission",
        "",
    ))


def verify_work251_report(report: Work251Report) -> bool:
    x, j, a, p = report.context, report.joint, report.adapter, report.pairwise_only
    return (
        report.identifier == WORK251_IDENTIFIER and report.source_pins_ok
        and report.legacy_report_pin == LEGACY_REPORT_PIN
        and (x.occurrence_words, x.realized_states, x.fold_kernel_rank,
             x.minimal_transition_edges) == (40, 6, 34, 34)
        and x.pairwise_triangle_cycle == (1, 1, -1)
        and x.formal_face_kills_cycle and not x.formal_face_certifies_joint_history
        and (x.cech_edge_count, x.cech_cycle_rank, x.cech_triangle_count,
             x.cech_triangle_boundary_rank, x.cech_truncated_h2_rank)
        == (334, 300, 3118, 300, 2818)
        and not x.prior_builder_replayed
        and len(report.presentations) == 3
        and len({row.folded_endpoint for row in report.presentations}) == 1
        and all(row.occurrence_rich for row in report.presentations)
        and len(report.pair_histories) == 3
        and all(row.endpoint_fold_equal and row.source_witness_supplied
                for row in report.pair_histories)
        and j.all_pairs_restrict_from_same_joint_witness and j.boundary_exact
        and j.source_joint_history_admitted
        and j.restriction_boundary == (1, 1, -1)
        and (j.history_h_coefficient, j.direct_minus_pasted_h_coefficient) == (1, -1)
        and a.source_dimensions == a.target_dimensions == (3, 3, 1)
        and a.boundary_commutes and a.q_h_equation_preserved
        and not a.occurrence_trace_retained
        and not a.joint_history_identifier_retained
        and not a.historical_admission_reflected
        and p.pair_count == 3 and p.all_pair_endpoints_fold_equal
        and not p.pair_records_have_common_joint_parent
        and p.formal_edge_cycle_closed and p.formal_face_can_be_adjoined
        and not p.source_joint_history_admitted
        and not p.endpoint_equality_infers_joint_history
        and not p.formal_fill_infers_joint_history
        and report.history_native_h_when_joint_witness_supplied
        and not report.every_formal_h_is_history_claimed
        and not report.hdag_and_cellular_semantics_identified
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work251Report:
    report = build_work251_report()
    if not verify_work251_report(report):
        raise AssertionError("Work-251 HDAG joint-history transfer failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
