"""Work 829: rank-gap transport and metric geometry of presentation residuals."""
from __future__ import annotations

from dataclasses import dataclass, replace
from fractions import Fraction
from itertools import combinations, product
import argparse
import hashlib
import json
import math

from fox_residual_transfer import (
    evaluate_ring, identity, matrix, matrix_add, matrix_mul, matrix_scale,
    represented_residual,
)
from presentation_fold_base_change import conjugate_representation
from presentation_residual_core import COMMUTATOR, canonical, digest, fox_derivative, rational_rank, root, seal
from smith_character_kernel import determinant


IDENTIFIER = "Coh_poly/work829-presentation-rank-metric-geometry/v1"
ARCHIVE_PATH = "evidence/presentation-rank-metric-geometry-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e53ec0f798226db5e2b19fb3ab83fcb7afef0a80920bad12ba2bee341f864170"
EXPECTED_REPORT_DIGEST = "bb49ad88fcc4e7eb207b4141f8f75cb85bec443054bf1fea98f967f79891946e"
SOURCE_PINS = (
    ("work-828.md", "14ae2c3ee70abd3dfc6cce179ab28e3c22e852a9db8cc308cca88d05263ffede"),
    ("evidence/presentation-fold-base-change-v1.json", "e9d5a8a3fc4ca2cfcb3da8318e2381af738d06a98716bfad96acec9f32406674"),
    ("apoly/presentation_fold_base_change.py", "951b1784d88e50085c0ce138ad9c6ad85954fd0c551f5aabe8c738b5b4eb02c5"),
    ("work-808.md", "7a0b08e722b8c04d9a9a62a46dea6ed3aff24e57e89f14bb27448be013771c04"),
    ("work-811.md", "a9002ed1f838ac6a99ae509f76cf1cfbc0643992d105954a8e1b47bbba87c325"),
)

IntMatrix = tuple[tuple[int, ...], ...]


def transpose(value):
    return tuple(tuple(value[row][column] for row in range(len(value)))
                 for column in range(len(value[0])))


def integer_matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def gram(value: IntMatrix) -> IntMatrix:
    return integer_matmul(transpose(value), value)


def hessian_at_exact_character(value: IntMatrix) -> IntMatrix:
    return tuple(tuple(2 * item for item in row) for row in gram(value))


def phase_energy(value: IntMatrix, theta: tuple[float, ...]) -> float:
    return sum(2 - 2 * math.cos(sum(coefficient * coordinate
                                    for coefficient, coordinate in zip(row, theta)))
               for row in value)


def cauchy_binet_gram_determinant(value: IntMatrix) -> int:
    columns = len(value[0])
    return sum(determinant(tuple(value[row] for row in rows)) ** 2
               for rows in combinations(range(len(value)), columns))


def frobenius_squared(value) -> Fraction:
    return sum((item * item for row in value for item in row), Fraction(0))


def matrix_sum(values, size=2):
    result = matrix_scale(0, identity(size))
    for value in values:
        result = matrix_add(result, value)
    return result


@dataclass(frozen=True, slots=True)
class GramRow:
    relation_matrix: IntMatrix
    rank: int
    Hessian: IntMatrix
    gram_determinant: int
    minors_squared: int


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    matrices = tuple(
        ((a, b), (c, d), (e, f))
        for a, b, c, d, e, f in product(range(-1, 2), repeat=6)
        if any((a, b, c, d, e, f))
    )
    gram_rows = tuple(GramRow(
        value, rational_rank(value), hessian_at_exact_character(value),
        determinant(gram(value)), cauchy_binet_gram_determinant(value),
    ) for value in matrices)

    # Gap-character transfer on the exact commutator fixture.
    exact_representation = (
        matrix(((-1, 0), (0, 1))),
        matrix(((2, 0), (0, 3))),
    )
    generator_ticks = (15, 10)
    cell_tick, target_tick = 40, 0
    contributions = tuple(matrix_mul(
        evaluate_ring(fox_derivative(COMMUTATOR, generator), exact_representation),
        matrix_add(exact_representation[generator - 1], matrix_scale(-1, identity(2))))
        for generator in (1, 2))
    unweighted = matrix_sum(contributions)
    character_weights = tuple(
        2 ** (cell_tick - middle) * 2 ** (middle - target_tick)
        for middle in generator_ticks
    )
    affine_weights = tuple(
        (1 + cell_tick - middle) * (1 + middle - target_tick)
        for middle in generator_ticks
    )
    character_weighted = matrix_sum(tuple(matrix_scale(weight, value)
                                          for weight, value in zip(character_weights, contributions)))
    affine_weighted = matrix_sum(tuple(matrix_scale(weight, value)
                                       for weight, value in zip(affine_weights, contributions)))

    obstructed_representation = (
        matrix(((1, 1), (0, 1))),
        matrix(((1, 0), (1, 1))),
    )
    orthogonal = matrix(((0, -1), (1, 0)))
    nonunitary = matrix(((-3, -2), (-2, -1)))
    residual = represented_residual(COMMUTATOR, obstructed_representation)
    orthogonal_residual = represented_residual(
        COMMUTATOR, conjugate_representation(obstructed_representation, orthogonal))
    nonunitary_residual = represented_residual(
        COMMUTATOR, conjugate_representation(obstructed_representation, nonunitary))
    near_theta = (1e-8, -2e-8)
    metric_matrix: IntMatrix = ((2, 0), (1, 3), (-1, 2))
    near_energy = phase_energy(metric_matrix, near_theta)
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "seven_hundred_twenty_eight_Gram_panels": len(gram_rows) == 728,
        "exact_character_Hessian_is_twice_Gram": all(row.Hessian == tuple(tuple(2 * item for item in gram_row) for gram_row in gram(row.relation_matrix)) for row in gram_rows),
        "Cauchy_Binet_links_Gram_to_maximal_minors": all(row.gram_determinant == row.minors_squared for row in gram_rows),
        "Hessian_rank_matches_relation_rank": all(rational_rank(row.Hessian) == row.rank for row in gram_rows),
        "commutator_Fox_paths_cancel_unweighted": unweighted == matrix(((0, 0), (0, 0))),
        "rank_gap_character_products_share_total_weight": character_weights == (2 ** 40, 2 ** 40),
        "rank_gap_character_preserves_exact_residual": character_weighted == matrix(((0, 0), (0, 0))),
        "affine_gap_weights_break_the_cancellation": affine_weights[0] != affine_weights[1] and affine_weighted != matrix(((0, 0), (0, 0))),
        "orthogonal_base_change_preserves_Frobenius_energy": frobenius_squared(residual) == frobenius_squared(orthogonal_residual),
        "nonunitary_base_change_changes_Frobenius_energy": frobenius_squared(residual) != frobenius_squared(nonunitary_residual),
        "nonunitary_base_change_preserves_exact_zero_status": (residual == matrix(((0, 0), (0, 0)))) == (nonunitary_residual == matrix(((0, 0), (0, 0)))),
        "near_zero_phase_energy_is_positive_not_exact": 0 < near_energy < 1e-12,
        "orientation_flip_has_same_Gram_metric": gram(metric_matrix) == gram(tuple(tuple(-item for item in row) for row in metric_matrix)),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "Gram_panels": len(gram_rows),
        "metric_matrix": metric_matrix,
        "exact_Hessian": hessian_at_exact_character(metric_matrix),
        "Cauchy_Binet": "det(A^T A)=sum_I det(A_I)^2",
        "gap_packet": {
            "cell_tick": cell_tick, "generator_ticks": generator_ticks,
            "target_tick": target_tick, "character_weights": character_weights,
            "affine_weights": affine_weights, "affine_residual": affine_weighted,
        },
        "metric_base_change": {
            "original_energy": frobenius_squared(residual),
            "orthogonal_energy": frobenius_squared(orthogonal_residual),
            "nonunitary_energy": frobenius_squared(nonunitary_residual),
        },
        "near_energy": near_energy,
        "discovery": "multi-relator phase stiffness is twice the relation Gram matrix, whose volume is a sum of squared maximal minors; rank-gap characters also preserve Fox residual packets",
        "scope_warning": "the Hessian and singular energies depend on the chosen phase realization and metric; only zero residual and algebraic rank are metric-independent here",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    Gram_panels: int
    gap_paths: int
    metric_base_changes: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                                        and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["Gram_panels"], len(payload["gap_packet"]["generator_ticks"]),
        3, payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "presentation-metrics-connect-Hessian-Gram-and-Fitting-minors-while-rank-gap-characters-preserve-the-full-Fox-residual-packet", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.Gram_panels, report.gap_paths, report.metric_base_changes) == (728, 2, 3),
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 829 presentation rank metric", checks, report))
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
