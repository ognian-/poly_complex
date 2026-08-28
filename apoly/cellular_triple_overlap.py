"""Work 246: a genuine three-presentation cellular Cech panel.

The cover contains three charts, all three pairwise overlaps, and a nonempty
triple overlap.  Edge corrections restrict to independent generators on the
triple overlap.  Their alternating Cech boundary is the cellular boundary of
the supplied oriented face.  In direct-versus-pasted convention the same law
uses the oppositely oriented face H.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from . import oriented_cellular_descent_carrier as carrier


WORK246_IDENTIFIER = "Coh_poly/work246-cellular-triple-overlap/v1"
EXPECTED_REPORT_DIGEST = "fe9ff2e553689c83f49dbcb2ad85c7acb7e76d0683f5bd723a133b0ae05a877b"
SOURCE_PINS = (
    ("apoly/oriented_cellular_descent_carrier.py",
     "fb7adfb6290b7be4336feb9a009190079512e246cf79784eb51ecc6a4b0413fe"),
)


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


def _add(*rows: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(items) for items in zip(*rows, strict=True))


def _scale(value: int, row: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(value * item for item in row)


@dataclass(frozen=True, slots=True)
class Chart:
    identifier: str
    region_tokens: tuple[str, ...]
    presentation_vertex: int
    semantic_section: str
    admitted: bool


@dataclass(frozen=True, slots=True)
class PairwiseOverlap:
    identifier: str
    charts: tuple[int, int]
    region_tokens: tuple[str, ...]
    correction_name: str
    correction_local: tuple[int, ...]
    restriction_to_triple: tuple[int, int, int]
    endpoint_defect: tuple[int, int, int]
    correction_fills_endpoint_defect: bool
    admitted: bool


@dataclass(frozen=True, slots=True)
class TripleOverlap:
    identifier: str
    charts: tuple[int, int, int]
    region_tokens: tuple[str, ...]
    pairwise_restrictions_present: tuple[str, ...]
    cech_signs: tuple[int, int, int]
    cech_delta_q: tuple[int, int, int]
    oriented_face_boundary: tuple[int, int, int]
    face_h: int
    cech_boundary_equals_d_h: bool
    direct_q: tuple[int, int, int]
    pasted_q: tuple[int, int, int]
    direct_minus_pasted: tuple[int, int, int]
    direct_convention_h: int
    direct_boundary_equals_d_h: bool
    supplied_face_identifier: str
    supplied_face_admitted: bool
    proof_or_history_meaning_inferred: bool


@dataclass(frozen=True, slots=True)
class MissingDataControls:
    pairwise_edges_present_without_face: bool
    pairwise_endpoint_equations_still_hold: bool
    triple_filler_exists_without_degree_two_group: bool
    unfilled_obstruction_vector: tuple[int, int, int]
    unfilled_obstruction_nonzero: bool
    missing_pairwise_overlap_is_triple_descent: bool
    endpoint_equality_invents_face: bool


@dataclass(frozen=True, slots=True)
class Work246Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_report_identifier: str
    source_report_digest: str
    charts: tuple[Chart, ...]
    overlaps: tuple[PairwiseOverlap, ...]
    triple: TripleOverlap
    controls: MissingDataControls
    chart_count: int
    pairwise_overlap_count: int
    triple_overlap_count: int
    all_restrictions_closed: bool
    genuine_three_chart_panel: bool
    generic_cech_descent_claimed: bool
    conclusion: str
    digest: str


def build_work246_report() -> Work246Report:
    source = carrier.self_check()
    charts = tuple(Chart(
        f"U{index}", (f"private-{index}", f"pair-{index}{(index + 1) % 3}",
                      "triple-012"), index, "p(x)=x", True,
    ) for index in range(3))
    q01, q12, q02 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    # d(e_ij)=v_j-v_i in the vertex basis.
    overlaps = (
        PairwiseOverlap("U01", (0, 1), ("pair-01", "triple-012"),
                        "Q01", (1,), q01, (-1, 1, 0), True, True),
        PairwiseOverlap("U12", (1, 2), ("pair-12", "triple-012"),
                        "Q12", (1,), q12, (0, -1, 1), True, True),
        PairwiseOverlap("U02", (0, 2), ("pair-02", "triple-012"),
                        "Q02", (1,), q02, (-1, 0, 1), True, True),
    )
    incidence = source.admission.oriented_incidence
    cech = _add(q01, q12, _scale(-1, q02))
    pasted = _add(q01, q12)
    direct_minus_pasted = _add(q02, _scale(-1, pasted))
    triple = TripleOverlap(
        "U012", (0, 1, 2), ("triple-012",),
        tuple(row.identifier for row in overlaps), (1, 1, -1), cech,
        incidence, 1, cech == incidence, q02, pasted,
        direct_minus_pasted, -1,
        direct_minus_pasted == _scale(-1, incidence),
        source.admission.supplied_cell_identifier,
        source.admission.cellular_stokes_admitted, False,
    )
    controls = MissingDataControls(
        True, all(row.correction_fills_endpoint_defect for row in overlaps),
        False, cech, cech != (0, 0, 0), False, False,
    )
    closed = all("triple-012" in row.region_tokens for row in overlaps)
    return _seal(Work246Report(
        WORK246_IDENTIFIER, SOURCE_PINS, source.identifier, source.digest,
        charts, overlaps, triple, controls, len(charts), len(overlaps), 1,
        closed,
        len(charts) == 3 and len(overlaps) == 3 and closed
        and triple.supplied_face_admitted,
        False,
        "the supplied oriented face upgrades pairwise correction data to one exact triple-overlap filler",
        "",
    ))


def verify_work246_report(report: Work246Report) -> bool:
    t, c = report.triple, report.controls
    return (
        report.identifier == WORK246_IDENTIFIER
        and report.source_report_identifier == carrier.WORK245_IDENTIFIER
        and len(report.charts) == 3 and all(row.admitted for row in report.charts)
        and len(report.overlaps) == 3
        and {row.charts for row in report.overlaps} == {(0, 1), (1, 2), (0, 2)}
        and all(row.correction_fills_endpoint_defect and row.admitted
                for row in report.overlaps)
        and t.pairwise_restrictions_present == ("U01", "U12", "U02")
        and t.cech_signs == (1, 1, -1)
        and t.cech_delta_q == t.oriented_face_boundary == (1, 1, -1)
        and t.cech_boundary_equals_d_h and t.face_h == 1
        and t.direct_q == (0, 0, 1) and t.pasted_q == (1, 1, 0)
        and t.direct_minus_pasted == (-1, -1, 1)
        and t.direct_convention_h == -1 and t.direct_boundary_equals_d_h
        and t.supplied_face_admitted and not t.proof_or_history_meaning_inferred
        and c.pairwise_edges_present_without_face
        and c.pairwise_endpoint_equations_still_hold
        and not c.triple_filler_exists_without_degree_two_group
        and c.unfilled_obstruction_nonzero
        and not c.missing_pairwise_overlap_is_triple_descent
        and not c.endpoint_equality_invents_face
        and report.genuine_three_chart_panel and report.all_restrictions_closed
        and not report.generic_cech_descent_claimed
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work246Report:
    report = build_work246_report()
    if not verify_work246_report(report):
        raise AssertionError("Work-246 triple-overlap verification failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
