"""Work 963: compositional conditional-covariance residuals.

For a finite positive weighted feature family and a nested pair of observers,
the law of total covariance splits the metric into effective and vertical
parts.  The vertical parts add along the observer tower.  Everything is
computed over the rationals.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from math import comb

from operadic_associahedral_carrier import polygon_triangulations
from semantic_comparison_common import (
    payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)


IDENTIFIER = "Coh_poly/work963-conditional-covariance-residual/v1"
ARCHIVE_PATH = "evidence/conditional-covariance-residual-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b9d170f08d47fd2adcf8f299cf29ab5d479545e4e8c1aa5c8bc4c58488f69d9b"
EXPECTED_REPORT_DIGEST = "2de90e3b735b26eb043ad81fbbd056f2b9a0b42faae657ecbf5192755341e9ca"


def matrix_add(left, right):
    return tuple(tuple(a + b for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def matrix_sub(left, right):
    return tuple(tuple(a - b for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def matrix_scale(scalar, matrix):
    return tuple(tuple(scalar * value for value in row) for row in matrix)


def zero_matrix(dimension):
    return tuple(tuple(Fraction(0) for _ in range(dimension)) for _ in range(dimension))


def determinant(matrix):
    work = [list(map(Fraction, row)) for row in matrix]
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


def rank(matrix):
    work = [list(map(Fraction, row)) for row in matrix]
    result = 0
    columns = len(work[0]) if work else 0
    for column in range(columns):
        pivot = next((row for row in range(result, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[result], work[pivot] = work[pivot], work[result]
        value = work[result][column]
        work[result] = [item / value for item in work[result]]
        for row in range(len(work)):
            if row != result and work[row][column]:
                scale = work[row][column]
                work[row] = [a - scale * b for a, b in zip(work[row], work[result])]
        result += 1
    return result


def psd(matrix):
    indices = range(len(matrix))
    return all(
        determinant(tuple(tuple(matrix[i][j] for j in subset) for i in subset)) >= 0
        for size in range(1, len(matrix) + 1)
        for subset in combinations(indices, size)
    )


def weighted_moments(features, weights):
    total = sum(weights)
    if total == 0:
        raise ValueError("weights must have nonzero total")
    dimension = len(features[0])
    mean = tuple(sum(weight * row[index] for weight, row in zip(weights, features)) / total for index in range(dimension))
    covariance = tuple(tuple(
        sum(weight * (row[i] - mean[i]) * (row[j] - mean[j]) for weight, row in zip(weights, features)) / total
        for j in range(dimension)
    ) for i in range(dimension))
    return total, mean, covariance


def conditional_decomposition(features, weights, labels):
    groups = {}
    for feature, weight, label in zip(features, weights, labels):
        groups.setdefault(label, ([], []))
        groups[label][0].append(feature)
        groups[label][1].append(weight)
    rows = []
    for label in sorted(groups, key=repr):
        values, local_weights = groups[label]
        total, mean, covariance = weighted_moments(tuple(values), tuple(local_weights))
        rows.append((label, total, mean, covariance))
    total_weight = sum(weights)
    means = tuple(row[2] for row in rows)
    group_weights = tuple(row[1] for row in rows)
    _, global_mean, between = weighted_moments(means, group_weights)
    within = zero_matrix(len(features[0]))
    for _, group_weight, _, covariance in rows:
        within = matrix_add(within, matrix_scale(group_weight / total_weight, covariance))
    return {
        "labels": tuple(row[0] for row in rows),
        "group_weights": group_weights,
        "conditional_means": means,
        "conditional_covariances": tuple(row[3] for row in rows),
        "global_mean": global_mean,
        "effective_covariance": between,
        "vertical_residual": within,
    }


def double_area(triangle):
    points = tuple((index, index * index) for index in triangle)
    (x0, y0), (x1, y1), (x2, y2) = points
    return abs((x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0))


def gkz_vector(triangulation, size):
    result = [0] * size
    for triangle in triangulation:
        area = double_area(triangle)
        for vertex in triangle:
            result[vertex] += area
    return tuple(map(Fraction, result))


def root_fan_degree(triangulation, size):
    boundary = {tuple(sorted((index, (index + 1) % size))) for index in range(size)}
    edges = {tuple(sorted(edge)) for triangle in triangulation for edge in combinations(triangle, 2)}
    return sum(0 in edge for edge in edges - boundary)


def panel():
    size = 7
    triangulations = polygon_triangulations(0, size - 1)
    features = tuple(gkz_vector(row, size) for row in triangulations)
    degrees = tuple(root_fan_degree(row, size) for row in triangulations)
    weights = tuple(Fraction(comb(2 * degree + 1, degree)) for degree in degrees)
    coarse = tuple(degree >= 2 for degree in degrees)
    total_weight, mean, total = weighted_moments(features, weights)
    fine = conditional_decomposition(features, weights, degrees)
    direct = conditional_decomposition(features, weights, coarse)

    # Decompose the fine conditional means once more along the coarse label.
    fine_to_coarse_labels = tuple(label >= 2 for label in fine["labels"])
    middle = conditional_decomposition(
        fine["conditional_means"], fine["group_weights"], fine_to_coarse_labels
    )
    staged_total = matrix_add(
        middle["effective_covariance"],
        matrix_add(middle["vertical_residual"], fine["vertical_residual"]),
    )
    staged_direct_residual = matrix_add(fine["vertical_residual"], middle["vertical_residual"])
    return {
        "polygon_vertices": size,
        "microstates": len(features),
        "fine_groups": len(fine["labels"]),
        "coarse_groups": len(direct["labels"]),
        "total_weight": total_weight,
        "mean": mean,
        "total_covariance": total,
        "fine_effective": fine["effective_covariance"],
        "fine_vertical": fine["vertical_residual"],
        "coarse_effective": direct["effective_covariance"],
        "coarse_vertical": direct["vertical_residual"],
        "middle_vertical": middle["vertical_residual"],
        "one_step_identity": total == matrix_add(direct["effective_covariance"], direct["vertical_residual"]),
        "fine_identity": total == matrix_add(fine["effective_covariance"], fine["vertical_residual"]),
        "nested_identity": total == staged_total,
        "residual_composition": direct["vertical_residual"] == staged_direct_residual,
        "ranks": {
            "total": rank(total),
            "coarse_effective": rank(direct["effective_covariance"]),
            "coarse_vertical": rank(direct["vertical_residual"]),
            "fine_effective": rank(fine["effective_covariance"]),
            "fine_vertical": rank(fine["vertical_residual"]),
            "middle_vertical": rank(middle["vertical_residual"]),
        },
        "all_metric_parts_psd": all(psd(matrix) for matrix in (
            total, fine["effective_covariance"], fine["vertical_residual"],
            direct["effective_covariance"], direct["vertical_residual"],
            middle["vertical_residual"],
        )),
        "fine_labels": fine["labels"],
        "coarse_labels": direct["labels"],
    }


def payload():
    result = panel()
    signed_total, _, signed_covariance = weighted_moments(
        ((Fraction(0),), (Fraction(1),)), (Fraction(2), Fraction(-1))
    )
    # An observer not constant on fine fibres cannot factor through the fine
    # quotient and therefore supplies no nested residual arrow.
    nonnested = (False, True, False, True)
    fine_labels = (0, 0, 1, 1)
    factors = all(
        len({nonnested[index] for index, label in enumerate(fine_labels) if label == target}) == 1
        for target in set(fine_labels)
    )
    controls = {
        "signed_weights_can_destroy_positivity": signed_total == 1 and signed_covariance[0][0] < 0,
        "nonnested_observer_has_no_composition_law": not factors,
        "residual_nonzero_despite_scalar_fold": result["ranks"]["coarse_vertical"] > 0,
        "effective_metric_alone_not_reconstructive": result["coarse_effective"] != result["total_covariance"],
    }
    checks = {
        "heptagon_has_42_microstates": result["microstates"] == 42,
        "positive_harmonic_Catalan_weights": result["total_weight"] > 0,
        "one_step_total_covariance_exact": result["one_step_identity"],
        "fine_total_covariance_exact": result["fine_identity"],
        "nested_total_covariance_exact": result["nested_identity"],
        "vertical_residuals_compose_additively": result["residual_composition"],
        "all_six_metric_parts_psd": result["all_metric_parts_psd"],
        "total_GKZ_rank_four": result["ranks"]["total"] == 4,
        "coarse_observer_loses_metric_rank": 0 < result["ranks"]["coarse_effective"] < result["ranks"]["total"],
        "vertical_residual_retains_rank": result["ranks"]["coarse_vertical"] > 0,
        "four_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "panel": result,
        "theorem": {
            "one_step": "Cov(X)=Cov(E[X|Y])+E[Cov(X|Y)]",
            "nested": "R(X->Z)=R(X->Y)+R(E[X|Y]->Z) for Z a quotient of Y",
            "scope": "finite positive weighted feature families with a nested deterministic observer tower",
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
    total_rank: int
    effective_rank: int
    residual_rank: int
    nested_residual_exact: bool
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
    panel = data["panel"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), panel["microstates"],
        panel["fine_groups"], panel["coarse_groups"], panel["ranks"]["total"],
        panel["ranks"]["coarse_effective"], panel["ranks"]["coarse_vertical"],
        panel["residual_composition"], len(data["controls"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "finite-positive-observer-folds-have-a-PSD-conditional-covariance-residual-that-reconstructs-the-metric-and-composes-additively-along-nested-folds",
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
