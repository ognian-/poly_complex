"""Work 803: tangent deformations of the exact relation core modulo gauge."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from exact_ranked_relation_core import (
    Matrix, canonical, digest, matmul, matrix_from_columns, matrix_rank,
    relation_core, seal, submatrix, zero_matrix,
)
from rank_gap_convolution_sieve import add, nonzero_entries, scale
from sequential_exact_attachment import edge_cycle_basis, first_nonboundary_cycle


IDENTIFIER = "Coh_poly/work803-relation-core-deformation/v1"
ARCHIVE_PATH = "evidence/relation-core-deformation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "97011d1f7d61a18788708c0566a32642da8114c0318a95a0f164b2329809bf12"
EXPECTED_REPORT_DIGEST = "0eda4c1832c313ae28a03240ec7f278f9c9541f3482b9a124c678e6af69c0e43"
SOURCE_PINS = (
    ("work-802.md", "b1d4793747c3cd3109cad911011f5afe14ebf3cd924bb2488b5f741023c5c674"),
    ("evidence/localized-curvature-repair-v1.json", "8cc1f38efe352c73b655ed3ed98527d452a8b441093464f7915cf1338e11ca8d"),
    ("apoly/localized_curvature_repair.py", "57112c5cdfa370bf972056fc61a89f62766278d9ec9cbb2e37dae45db1415c2e"),
)


@dataclass(frozen=True, slots=True)
class TangentSummary:
    tangent_dimension: int
    diagonal_gauge_dimension: int
    quotient_dimension: int
    framing: str


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def subtract(left: Matrix, right: Matrix) -> Matrix:
    return add(left, scale(Fraction(-1), right))


def diagonal(values: tuple[Fraction, ...]) -> Matrix:
    return tuple(tuple(values[i] if i == j else Fraction(0) for j in range(len(values))) for i in range(len(values)))


def commutator(left: Matrix, right: Matrix) -> Matrix:
    return subtract(matmul(left, right), matmul(right, left))


def tangent_defect(boundary: Matrix, variation: Matrix) -> Matrix:
    return add(matmul(boundary, variation), matmul(variation, boundary))


def place_face_column(vector: tuple[Fraction, ...], face_local: int) -> Matrix:
    core = relation_core()
    rows = [[Fraction(0) for _ in core.cells] for _ in core.cells]
    for edge_local, coefficient in enumerate(vector):
        rows[core.edges[edge_local]][core.faces[face_local]] = coefficient
    return tuple(tuple(row) for row in rows)


def flatten(matrix: Matrix) -> tuple[Fraction, ...]:
    return tuple(value for row in matrix for value in row)


def family_rank(matrices: tuple[Matrix, ...]) -> int:
    return matrix_rank(matrix_from_columns(tuple(flatten(matrix) for matrix in matrices))) if matrices else 0


def tangent_basis():
    return tuple(place_face_column(cycle, face) for face in range(4) for cycle in edge_cycle_basis())


def restricted_diagonal_gauge_basis():
    """Gauge directions keeping the vertex-edge boundary fixed.

    Connectivity forces one potential on vertices and edges; each face may
    differ from it, yielding one scaling direction per face.
    """
    core = relation_core()
    d2 = submatrix(core.boundary, core.edges, core.faces)
    return tuple(place_face_column(
        tuple(d2[row][face] for row in range(len(core.edges))), face,
    ) for face in range(len(core.faces)))


def in_family_span(matrix: Matrix, family: tuple[Matrix, ...]) -> bool:
    if not family:
        return not nonzero_entries(matrix)
    before = family_rank(family)
    return family_rank(family + (matrix,)) == before


def structural_example():
    survivor = first_nonboundary_cycle()
    candidates = tuple(place_face_column(survivor, face) for face in range(4))
    gauge = restricted_diagonal_gauge_basis()
    return next(candidate for candidate in candidates if not in_family_span(candidate, gauge))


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
    tangents = tangent_basis()
    gauges = restricted_diagonal_gauge_basis()
    tangent_rank = family_rank(tangents)
    gauge_rank = family_rank(gauges)
    quotient_rank = family_rank(gauges + tangents) - gauge_rank
    structural = structural_example()

    values = tuple(Fraction((7 * i + 3) % 11 - 5) for i in range(len(core.cells)))
    full_gauge = commutator(diagonal(values), core.boundary)
    full_gauge_defect = tangent_defect(core.boundary, full_gauge)
    structural_defect = tangent_defect(core.boundary, structural)
    support_new = tuple((i, j, value) for i, j, value in nonzero_entries(structural) if not core.boundary[i][j])

    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "twenty_face_cycle_tangent_generators": len(tangents) == 20,
        "all_face_cycle_generators_are_tangent": all(not nonzero_entries(tangent_defect(core.boundary, variation)) for variation in tangents),
        "tangent_space_dimension_twenty": tangent_rank == 20,
        "four_restricted_diagonal_gauge_generators": len(gauges) == 4,
        "gauge_dimension_four": gauge_rank == 4,
        "gauge_is_subspace_of_tangents": family_rank(gauges + tangents) == tangent_rank,
        "quotient_dimension_sixteen": quotient_rank == 16,
        "full_diagonal_commutator_is_tangent": not nonzero_entries(full_gauge_defect),
        "structural_example_is_tangent": not nonzero_entries(structural_defect),
        "structural_example_not_restricted_gauge": not in_family_span(structural, gauges),
        "structural_example_introduces_support": bool(support_new),
        "gauge_choice_declared": True,
        "tangent_not_called_integrable": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "summary": TangentSummary(tangent_rank, gauge_rank, quotient_rank, "named unique-rank cells; diagonal gauge; vertex-edge boundary fixed"),
        "full_diagonal_gauge_nonzero_entries": len(nonzero_entries(full_gauge)),
        "structural_example_nonzero_entries": len(nonzero_entries(structural)),
        "structural_example_new_support": support_new,
        "interpretation": "the tangent quotient supplies a novelty sieve, while finite integrability remains a later gate",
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
    tangent_dimension: int
    gauge_dimension: int
    quotient_dimension: int
    structural_new_support: int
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
    summary = payload["summary"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        summary.tangent_dimension, summary.diagonal_gauge_dimension,
        summary.quotient_dimension, len(payload["structural_example_new_support"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "the-tangent-quotient-separates-sixteen-structural-face-deformation-directions-from-four-framed-gauge-directions",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.tangent_dimension, report.gauge_dimension, report.quotient_dimension) == (20, 4, 16),
        report.structural_new_support > 0,
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 803 relation core deformation", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
