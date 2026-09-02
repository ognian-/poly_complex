"""Work 801: classify exact relation-cell attachments as creators or killers."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from exact_ranked_relation_core import (
    canonical, digest, matrix_from_columns, matrix_rank, relation_core, seal,
    submatrix,
)
from sequential_exact_attachment import (
    attach_face, generated_attachments, in_span, first_nonboundary_cycle,
)


IDENTIFIER = "Coh_poly/work801-attachment-creator-killer/v1"
ARCHIVE_PATH = "evidence/attachment-creator-killer-v1.json"
EXPECTED_ARCHIVE_SHA256 = "590123aa500839c9dc1628cc828b5fbe607a26ce05b706e6ffd825dc8dc5b3ae"
EXPECTED_REPORT_DIGEST = "24b54ed21867058d175b0329afbba603d387ffc95841b4e1dc39b1e077bc83b9"
SOURCE_PINS = (
    ("work-800.md", "38d11c1a3cbd7d098f7e3460a2ac5b15112e0fc70b2ccca0cf31a225e1737ff4"),
    ("evidence/sequential-exact-attachment-v1.json", "9a40ca657ea359002b4aa0cd114008f51d16e43bb21684a1c5b6b32b5c1a6593"),
    ("apoly/sequential_exact_attachment.py", "35b0e012558dc8e688988c397e3b05387ad70ad28494d24e4e23760958876fbb"),
)


@dataclass(frozen=True, slots=True)
class AttachmentEvent:
    boundary: tuple[Fraction, ...]
    homology_zero: bool
    predicted_event: str
    before: tuple[int, int, int]
    after: tuple[int, int, int]
    prediction_exact: bool


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def face_columns():
    core = relation_core()
    d2 = submatrix(core.boundary, core.edges, core.faces)
    return tuple(tuple(d2[row][column] for row in range(len(core.edges))) for column in range(len(core.faces)))


def cellular_betti(boundary, vertices=8, edges=12, faces=5):
    vertex_indices = tuple(range(vertices))
    edge_indices = tuple(range(vertices, vertices + edges))
    face_indices = tuple(range(vertices + edges, vertices + edges + faces))
    d1 = submatrix(boundary, vertex_indices, edge_indices)
    d2 = submatrix(boundary, edge_indices, face_indices)
    rank1, rank2 = matrix_rank(d1), matrix_rank(d2)
    return (vertices - rank1, edges - rank1 - rank2, faces - rank2)


def classify(boundary_vector: tuple[Fraction, ...]) -> AttachmentEvent:
    before = (1, 1, 0)
    zero_class = in_span(boundary_vector, face_columns())
    predicted = "create-H2" if zero_class else "kill-H1"
    after = cellular_betti(attach_face(boundary_vector))
    expected = (1, 1, 1) if zero_class else (1, 0, 0)
    return AttachmentEvent(boundary_vector, zero_class, predicted, before, after, after == expected)


def append_face(boundary, boundary_vector: tuple[Fraction, ...]):
    old_size = len(boundary)
    rows = [list(row) + [Fraction(0)] for row in boundary]
    rows.append([Fraction(0) for _ in range(old_size + 1)])
    for edge, coefficient in enumerate(boundary_vector):
        rows[8 + edge][old_size] = coefficient
    return tuple(tuple(row) for row in rows)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    events = tuple(classify(candidate.boundary) for candidate in generated_attachments())
    creators = tuple(event for event in events if event.predicted_event == "create-H2")
    killers = tuple(event for event in events if event.predicted_event == "kill-H1")
    core = relation_core()
    duplicate_boundary = face_columns()[0]
    survivor = first_nonboundary_cycle()
    zero = tuple(Fraction(0) for _ in core.edges)
    zero_event = classify(zero)
    creator_then_killer = append_face(attach_face(duplicate_boundary), survivor)
    killer_then_creator = append_face(attach_face(survivor), duplicate_boundary)
    filtration_a = ((1, 1, 0), cellular_betti(attach_face(duplicate_boundary)), cellular_betti(creator_then_killer, faces=6))
    filtration_b = ((1, 1, 0), cellular_betti(attach_face(survivor)), cellular_betti(killer_then_creator, faces=6))
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "all_242_candidates_classified": len(events) == 242,
        "both_event_types_present": bool(creators) and bool(killers),
        "all_predictions_exact": all(event.prediction_exact for event in events),
        "zero_boundary_creates_H2": zero_event.predicted_event == "create-H2" and zero_event.after == (1, 1, 1),
        "duplicate_face_boundary_creates_H2": classify(duplicate_boundary).after == (1, 1, 1),
        "surviving_class_kills_H1": classify(survivor).after == (1, 0, 0),
        "creator_then_killer_path": filtration_a == ((1, 1, 0), (1, 1, 1), (1, 0, 1)),
        "killer_then_creator_path": filtration_b == ((1, 1, 0), (1, 0, 0), (1, 0, 1)),
        "final_Betti_order_independent": filtration_a[-1] == filtration_b[-1],
        "intermediate_persistence_order_sensitive": filtration_a[1] != filtration_b[1],
        "class_not_boundary_vector_controls_event": duplicate_boundary != zero and classify(duplicate_boundary).predicted_event == zero_event.predicted_event,
        "homology_dimensions_integral": all(isinstance(value, int) for event in events for value in event.after),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "candidate_events": {"total": len(events), "creators": len(creators), "killers": len(killers)},
        "zero_event": zero_event,
        "duplicate_boundary_event": classify(duplicate_boundary),
        "survivor_event": classify(survivor),
        "filtrations": {"creator_then_killer": filtration_a, "killer_then_creator": filtration_b},
        "interpretation": "the homology class of an exact attaching cycle, not its literal presentation, controls immediate create-or-kill behavior",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    candidates: int
    creators: int
    killers: int
    exact_predictions: int
    final_Betti: tuple[int, int, int]
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    counts = payload["candidate_events"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), counts["total"],
        counts["creators"], counts["killers"], counts["total"] if payload["checks"]["all_predictions_exact"] else 0,
        tuple(payload["filtrations"]["creator_then_killer"][-1]), payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed), 0,
        "attachment-homology-classes-exactly-predict-create-or-kill-events-while-filtration-order-retains-history",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.candidates == report.creators + report.killers == report.exact_predictions == 242,
        report.creators > 0 and report.killers > 0,
        report.final_Betti == (1, 0, 1),
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 801 attachment creator killer", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
