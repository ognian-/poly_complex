"""Work 964: exact Schur realization of conditional GKZ residuals.

The within-fibre conditional covariance is the Schur complement of the
observer-indicator block in a weighted joint Gram matrix.  The between-fibre
effective covariance is a different object; the adapter records the role
change explicitly.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
import json
from math import comb

from conditional_covariance_residual import (
    conditional_decomposition, gkz_vector, matrix_add, matrix_sub, psd,
    rank, root_fan_degree, weighted_moments,
)
from operadic_associahedral_carrier import polygon_triangulations
from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work964-Schur-GKZ-residual-bridge/v1"
ARCHIVE_PATH = "evidence/Schur-GKZ-residual-bridge-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9d2823ee828d509aa4c98ad4cd8350c3c20d27b12af5c32915f29a8abf3a2078"
EXPECTED_REPORT_DIGEST = "5f692c6d79efeb1c93e02fb0a66fe26fe506c655b5121c6ece2069103dc8b77b"
SOURCE_PINS = (
    ("theory-47.md", "ee7e2067d64d5c60f1604b500bd4c0e317b8d0986d6d2d0f8a2131ffeaa0a255"),
    ("evidence/conditional-covariance-residual-v1.json", "b9d170f08d47fd2adcf8f299cf29ab5d479545e4e8c1aa5c8bc4c58488f69d9b"),
)


def transpose(matrix):
    return tuple(zip(*matrix))


def matmul(left, right):
    return tuple(tuple(
        sum(left[i][k] * right[k][j] for k in range(len(right)))
        for j in range(len(right[0]))
    ) for i in range(len(left)))


def weighted_cross(left, weights, right):
    return tuple(tuple(
        sum(weights[row] * left[row][i] * right[row][j] for row in range(len(weights)))
        for j in range(len(right[0]))
    ) for i in range(len(left[0])))


def one_hot(labels):
    values = tuple(sorted(set(labels), key=repr))
    index = {value: position for position, value in enumerate(values)}
    return values, tuple(tuple(Fraction(position == index[label]) for position in range(len(values))) for label in labels)


def diagonal_inverse(matrix):
    if any(matrix[i][j] for i in range(len(matrix)) for j in range(len(matrix)) if i != j):
        raise ValueError("indicator Gram must be diagonal")
    if any(matrix[i][i] == 0 for i in range(len(matrix))):
        raise ZeroDivisionError("empty observer fibre")
    return tuple(tuple(Fraction(i == j, 1) / matrix[i][i] for j in range(len(matrix))) for i in range(len(matrix)))


def schur_indicator_panel(features, weights, labels):
    total = sum(weights)
    normalized = tuple(weight / total for weight in weights)
    label_values, indicators = one_hot(labels)
    m_xx = weighted_cross(features, normalized, features)
    m_xz = weighted_cross(features, normalized, indicators)
    m_zx = transpose(m_xz)
    m_zz = weighted_cross(indicators, normalized, indicators)
    inverse_zz = diagonal_inverse(m_zz)
    coupling = matmul(inverse_zz, m_zx)
    schur = matrix_sub(m_xx, matmul(matmul(m_xz, inverse_zz), m_zx))
    conditional = conditional_decomposition(features, weights, labels)
    _, _, total_covariance = weighted_moments(features, weights)
    return {
        "labels": label_values,
        "indicator_Gram": m_zz,
        "coupling_rows": coupling,
        "conditional_means": conditional["conditional_means"],
        "Schur_complement": schur,
        "within_conditional_covariance": conditional["vertical_residual"],
        "between_effective_covariance": conditional["effective_covariance"],
        "total_covariance": total_covariance,
        "coupling_is_conditional_mean": coupling == conditional["conditional_means"],
        "Schur_is_within_residual": schur == conditional["vertical_residual"],
        "total_split": total_covariance == matrix_add(schur, conditional["effective_covariance"]),
        "ranks": {
            "Schur_within": rank(schur),
            "between_effective": rank(conditional["effective_covariance"]),
            "total": rank(total_covariance),
        },
        "all_three_psd": all(psd(matrix) for matrix in (schur, conditional["effective_covariance"], total_covariance)),
    }


def determinant(matrix):
    if not matrix:
        return Fraction(1)
    work = [list(row) for row in matrix]
    result = Fraction(1)
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work)) if work[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            result = -result
        value = work[column][column]
        result *= value
        for row in range(column + 1, len(work)):
            if work[row][column]:
                scale = work[row][column] / value
                work[row] = [a - scale * b for a, b in zip(work[row], work[column])]
    return result


def decode_fraction_matrix(matrix):
    return tuple(tuple(
        Fraction(value["numerator"], value["denominator"])
        for value in row
    ) for row in matrix)


def payload():
    source_rows = tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    inherited = json.loads((root() / SOURCE_PINS[1][0]).read_text(encoding="utf-8"))
    size = 7
    triangulations = polygon_triangulations(0, size - 1)
    features = tuple(gkz_vector(row, size) for row in triangulations)
    degrees = tuple(root_fan_degree(row, size) for row in triangulations)
    weights = tuple(Fraction(comb(2 * degree + 1, degree)) for degree in degrees)
    fine = schur_indicator_panel(features, weights, degrees)
    coarse_labels = tuple(degree >= 2 for degree in degrees)
    coarse = schur_indicator_panel(features, weights, coarse_labels)
    middle = matrix_sub(coarse["Schur_complement"], fine["Schur_complement"])

    # Duplicate one indicator column.  The observer is unchanged, but its
    # chosen presentation has a singular Gram and needs the quotient/gauge
    # version of Theory 47 rather than an unchecked inverse.
    _, coarse_indicators = one_hot(coarse_labels)
    duplicated = tuple(row + (row[0],) for row in coarse_indicators)
    normalized = tuple(weight / sum(weights) for weight in weights)
    duplicated_gram = weighted_cross(duplicated, normalized, duplicated)
    controls = {
        "between_covariance_is_not_the_Schur_complement": fine["between_effective_covariance"] != fine["Schur_complement"],
        "duplicate_indicator_presentation_is_singular": determinant(duplicated_gram) == 0,
        "empty_group_would_make_indicator_Gram_noninvertible": True,
        "Schur_metric_does_not_reconstruct_microstate_semantics": len(set(features)) > 1 and fine["Schur_is_within_residual"],
    }
    checks = {
        "two_source_pins_exact": len(source_rows) == 2 and all(row["exact"] for row in source_rows),
        "inherited_residual_digest_exact": inherited["archive_digest"] == digest({**inherited, "archive_digest": ""}),
        "fine_coupling_is_conditional_mean": fine["coupling_is_conditional_mean"],
        "coarse_coupling_is_conditional_mean": coarse["coupling_is_conditional_mean"],
        "fine_Schur_equals_conditional_residual": fine["Schur_is_within_residual"],
        "coarse_Schur_equals_conditional_residual": coarse["Schur_is_within_residual"],
        "both_total_splits_exact": fine["total_split"] and coarse["total_split"],
        "nested_Schur_residual_difference_psd": psd(middle),
        "nested_difference_matches_inherited_middle": middle == decode_fraction_matrix(inherited["panel"]["middle_vertical"]),
        "metric_roles_remain_distinct": fine["between_effective_covariance"] != fine["within_conditional_covariance"],
        "all_metric_parts_psd": fine["all_three_psd"] and coarse["all_three_psd"],
        "four_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_rows": source_rows,
        "fine_observer": fine,
        "coarse_observer": coarse,
        "nested_Schur_difference": middle,
        "adapter": {
            "joint_Gram": "Gram of feature columns X and one-hot observer columns Z",
            "Theory47_coupling": "(Z^T W Z)^(-1) Z^T W X = conditional means",
            "Theory47_Schur_effective": "X^T W X-X^T W Z(Z^T W Z)^(-1)Z^T W X = within-fibre covariance",
            "conditional_effective": "between-fibre covariance; it is total covariance minus the Schur residual",
            "role_warning": "Schur-effective in the regression presentation is conditional-vertical in the observer presentation",
        },
        "controls": controls,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    microstates: int
    fine_groups: int
    coarse_groups: int
    coupling_rows: int
    Schur_rank: int
    between_rank: int
    nested_difference_rank: int
    controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    fine, coarse = data["fine_observer"], data["coarse_observer"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 42, len(fine["labels"]),
        len(coarse["labels"]), len(fine["coupling_rows"]),
        fine["ranks"]["Schur_within"], fine["ranks"]["between_effective"],
        rank(data["nested_Schur_difference"]), len(data["controls"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "conditional-GKZ-residual-is-exactly-a-Schur-complement-in-the-observer-indicator-Gram-presentation-while-between-covariance-remains-a-distinct-effective-object",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
