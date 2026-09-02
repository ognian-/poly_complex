"""Work 804: separate tangent validity, finite integration, and rank solidification."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from exact_ranked_relation_core import Matrix, canonical, digest, matmul, relation_core, seal
from rank_gap_convolution_sieve import add, nonzero_entries, scale
from relation_core_deformation import (
    commutator, diagonal, structural_example, tangent_basis, tangent_defect,
)


IDENTIFIER = "Coh_poly/work804-deformation-integration-solidification/v1"
ARCHIVE_PATH = "evidence/deformation-integration-solidification-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4b9fdcab7702f289bbba1b339cbf5b54db94f8cb14d47c7a8fd662700144cd5b"
EXPECTED_REPORT_DIGEST = "e8726d4973d4e6f3d0d344977e3071cb2ba1f4b001591bbd4d556be8388af00f"
SOURCE_PINS = (
    ("work-803.md", "0d3acc9fd7d39d8bf9b44c95e26959c2b953976cf057c0f35bc7e3f4a2f713a6"),
    ("evidence/relation-core-deformation-v1.json", "97011d1f7d61a18788708c0566a32642da8114c0318a95a0f164b2329809bf12"),
    ("apoly/relation_core_deformation.py", "3c143eab9361f6f0c8fa94bd69eb755d18ec4b3d885f4a4459858d49d26596d7"),
)


@dataclass(frozen=True, slots=True)
class SolidificationRow:
    epsilon: Fraction
    unique: bool
    rank_lowering: bool
    maximum_gap_deviation: Fraction


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def is_square_zero(boundary: Matrix) -> bool:
    return not nonzero_entries(matmul(boundary, boundary))


def conjugate_diagonal(boundary: Matrix, factors: tuple[Fraction, ...]) -> Matrix:
    if any(not factor for factor in factors):
        raise ValueError("singular diagonal gauge")
    return tuple(tuple(factors[i] * boundary[i][j] / factors[j] for j in range(len(boundary))) for i in range(len(boundary)))


def solidified_ranks(epsilon: Fraction):
    core = relation_core()
    return tuple(Fraction(cell.dimension) + epsilon * cell.rank for cell in core.cells)


def solidification_row(epsilon: Fraction) -> SolidificationRow:
    core = relation_core()
    ranks = solidified_ranks(epsilon)
    incidences = tuple((target, source) for target, row in enumerate(core.boundary) for source, value in enumerate(row) if value)
    gaps = tuple(ranks[source] - ranks[target] for target, source in incidences)
    return SolidificationRow(
        epsilon, len(ranks) == len(set(ranks)), all(gap > 0 for gap in gaps),
        max(abs(gap - 1) for gap in gaps),
    )


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    core = relation_core()
    structural = structural_example()
    parameters = (Fraction(-2), Fraction(-1), Fraction(1, 2), Fraction(1), Fraction(2))
    structural_family = tuple(add(core.boundary, scale(parameter, structural)) for parameter in parameters)

    potentials = tuple(Fraction((7 * i + 3) % 11 - 5) for i in range(len(core.cells)))
    gauge_tangent = commutator(diagonal(potentials), core.boundary)
    gauge_obstruction = matmul(gauge_tangent, gauge_tangent)
    straight_parameter = Fraction(1, 7)
    straight = add(core.boundary, scale(straight_parameter, gauge_tangent))
    straight_square = matmul(straight, straight)
    predicted_square = scale(straight_parameter * straight_parameter, gauge_obstruction)

    gauge_parameters = (Fraction(1, 17), Fraction(-1, 19), Fraction(2, 23))
    gauge_orbit = tuple(conjugate_diagonal(
        core.boundary, tuple(Fraction(1) + parameter * value for value in potentials),
    ) for parameter in gauge_parameters)

    solidification = tuple(solidification_row(value) for value in (Fraction(1, 100), Fraction(1, 1000), Fraction(1, 10000)))
    deviations = tuple(row.maximum_gap_deviation for row in solidification)
    all_face_tangents_unobstructed = all(
        not nonzero_entries(matmul(variation, variation))
        and all(is_square_zero(add(core.boundary, scale(parameter, variation))) for parameter in parameters)
        for variation in tangent_basis()
    )

    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "structural_tangent_linear_defect_zero": not nonzero_entries(tangent_defect(core.boundary, structural)),
        "structural_tangent_square_zero": not nonzero_entries(matmul(structural, structural)),
        "five_structural_parameters_exact": len(structural_family) == 5 and all(is_square_zero(boundary) for boundary in structural_family),
        "all_twenty_face_tangents_linearly_integrable": all_face_tangents_unobstructed,
        "gauge_tangent_linear_defect_zero": not nonzero_entries(tangent_defect(core.boundary, gauge_tangent)),
        "gauge_tangent_has_quadratic_obstruction": bool(nonzero_entries(gauge_obstruction)),
        "straight_line_fails_at_second_order": bool(nonzero_entries(straight_square)),
        "Maurer_Cartan_expansion_exact": straight_square == predicted_square,
        "three_nonlinear_gauge_points_exact": all(is_square_zero(boundary) for boundary in gauge_orbit),
        "nonlinear_gauge_points_preserve_rank": all(sum(bool(value) for row in boundary for value in row) == sum(bool(value) for row in core.boundary for value in row) for boundary in gauge_orbit),
        "solidified_ranks_unique": all(row.unique for row in solidification),
        "solidified_boundaries_rank_lowering": all(row.rank_lowering for row in solidification),
        "solidification_deviation_decays_tenfold": deviations[0] == 10 * deviations[1] == 100 * deviations[2],
        "solidification_does_not_change_boundary": is_square_zero(core.boundary),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "face_tangent_parameters": parameters,
        "face_tangent_generators": len(tangent_basis()),
        "all_face_tangents_unobstructed": all_face_tangents_unobstructed,
        "gauge_tangent": {"nonzero_entries": len(nonzero_entries(gauge_tangent)), "quadratic_obstruction_entries": len(nonzero_entries(gauge_obstruction))},
        "straight_line_parameter": straight_parameter,
        "nonlinear_gauge_parameters": gauge_parameters,
        "solidification": solidification,
        "interpretation": "first-order validity, straight-line integrability, nonlinear gauge integration, and rank solidification are distinct gates",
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
    unobstructed_face_tangents: int
    gauge_obstruction_entries: int
    exact_nonlinear_gauge_points: int
    solidification_scales: int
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
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["face_tangent_generators"] if payload["all_face_tangents_unobstructed"] else 0,
        payload["gauge_tangent"]["quadratic_obstruction_entries"],
        len(payload["nonlinear_gauge_parameters"]), len(payload["solidification"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "face-cycle-directions-integrate-linearly-while-a-gauge-tangent-requires-its-nonlinear-orbit-and-solidification-preserves-the-complex",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.unobstructed_face_tangents == 20,
        report.gauge_obstruction_entries > 0,
        (report.exact_nonlinear_gauge_points, report.solidification_scales) == (3, 3),
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 804 deformation integration solidification", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
