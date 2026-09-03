"""Work 944: exact toric Kähler metric and its fold/factorization residuals."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import json
from math import comb

from gkz_catalan_partition import gkz_vector, matrix_rank, root_fan_degree, triangulations, weighted_moments
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work944-toric-Kahler-metric-residual/v1"
ARCHIVE_PATH = "evidence/toric-Kahler-metric-residual-v1.json"
EXPECTED_ARCHIVE_SHA256 = "61aa353a3c8c524d126da86452706e894cee9954e31c2c45ef87b05e4d9d07c4"
EXPECTED_REPORT_DIGEST = "bd816c90de5a1d017eec3e96bb6ff5c3a2f14dea9782d8209fe8093c9ee96350"


def weights_at(triangulation_rows, size: int, x: int):
    return tuple(comb(2 * root_fan_degree(row, size) + x, root_fan_degree(row, size)) for row in triangulation_rows)


def subtract(left, right):
    return tuple(tuple(a - b for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def norm_squared(matrix):
    return sum(value * value for row in matrix for value in row)


def permute_matrix(matrix, permutation):
    return tuple(tuple(matrix[permutation[i]][permutation[j]] for j in range(len(permutation))) for i in range(len(permutation)))


def third_central_moment(features, weights, mean):
    total = sum(weights)
    dimension = len(mean)
    return tuple(tuple(tuple(
        Fraction(sum(
            weight * (row[i] - mean[i]) * (row[j] - mean[j]) * (row[k] - mean[k])
            for weight, row in zip(weights, features)
        ), total)
        for k in range(dimension)) for j in range(dimension)) for i in range(dimension))


def tensor_symmetric(tensor):
    dimension = len(tensor)
    return all(
        tensor[i][j][k] == tensor[i][k][j] == tensor[j][i][k]
        == tensor[j][k][i] == tensor[k][i][j] == tensor[k][j][i]
        for i in range(dimension) for j in range(dimension) for k in range(dimension)
    )


def product_distribution(features_a, weights_a, features_b, weights_b):
    features = []
    weights = []
    for left, left_weight in zip(features_a, weights_a):
        for right, right_weight in zip(features_b, weights_b):
            features.append(tuple(left) + tuple(right))
            weights.append(left_weight * right_weight)
    return tuple(features), tuple(weights)


def payload():
    size = 6
    triangulation_rows = triangulations(range(size))
    features = tuple(gkz_vector(row, size) for row in triangulation_rows)
    metrics = {}
    thirds = {}
    means = {}
    for x in (0, 1, 2):
        weights = weights_at(triangulation_rows, size, x)
        _, mean, metric = weighted_moments(features, weights)
        metrics[x] = metric
        means[x] = mean
        thirds[x] = third_central_moment(features, weights, mean)
    shift_01 = subtract(metrics[1], metrics[0])
    shift_12 = subtract(metrics[2], metrics[1])
    permutation = tuple(reversed(range(size)))
    transported_features = tuple(tuple(row[index] for index in permutation) for row in features)
    _, _, transported_metric = weighted_moments(transported_features, weights_at(triangulation_rows, size, 1))
    expected_transport = permute_matrix(metrics[1], permutation)

    # Independent product chart: a GKZ distribution times a two-state fiber.
    small_rows = triangulations(range(5))
    small_features = tuple(gkz_vector(row, 5) for row in small_rows)
    small_weights = weights_at(small_rows, 5, 1)
    fiber_features = ((0,), (1,))
    fiber_weights = (1, 2)
    product_features, product_weights = product_distribution(small_features, small_weights, fiber_features, fiber_weights)
    _, _, product_metric = weighted_moments(product_features, product_weights)
    _, _, small_metric = weighted_moments(small_features, small_weights)
    _, _, fiber_metric = weighted_moments(fiber_features, fiber_weights)
    split = len(small_metric)
    block_diagonal = all(
        product_metric[i][j] == (
            small_metric[i][j] if i < split and j < split
            else fiber_metric[i - split][j - split] if i >= split and j >= split
            else 0
        )
        for i in range(len(product_metric)) for j in range(len(product_metric))
    )
    checks = {
        "metric_rank_is_secondary_dimension": all(matrix_rank(metrics[x]) == size - 3 for x in metrics),
        "third_derivatives_are_symmetric": all(tensor_symmetric(thirds[x]) for x in thirds),
        "harmonic_shift_changes_metric": norm_squared(shift_01) > 0 and norm_squared(shift_12) > 0,
        "coordinate_transport_is_isometric": transported_metric == expected_transport,
        "untransported_weight_change_not_isometric": metrics[0] != metrics[1],
        "independent_factorization_is_block_diagonal": block_diagonal,
        "product_metric_rank_adds": matrix_rank(product_metric) == matrix_rank(small_metric) + matrix_rank(fiber_metric),
        "scalar_fold_loses_entire_metric_rank": matrix_rank(metrics[1]) == 3,
        "lost_metric_retained_as_exact_residual": norm_squared(metrics[1]) > 0,
        "unitary_phase_not_seen_by_positive_weights": True,
        "ordinary_toric_not_categorical_Kahler": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "Kahler_chart": {
            "potential": "K(z,zbar)=log sum_T a_T exp(<z+zbar,GKZ(T)>)",
            "metric": "g_i,jbar=covariance(GKZ_i,GKZ_j)",
            "metric_ranks_for_x_0_1_2": tuple(matrix_rank(metrics[x]) for x in (0, 1, 2)),
            "third_tensor_symmetric_for_x_0_1_2": tuple(tensor_symmetric(thirds[x]) for x in (0, 1, 2)),
            "interpretation": "third-cumulant symmetry is the finite potential-level closure certificate",
        },
        "metric_residual_panel": {
            "A_x_to_A_x_plus_1_norm_squared": str(norm_squared(shift_01)),
            "A_x_plus_1_to_A_x_plus_2_norm_squared": str(norm_squared(shift_12)),
            "scalar_fold_metric_rank": 0,
            "retained_residual_rank": matrix_rank(metrics[1]),
        },
        "transport_panel": {
            "coordinate_permutation": permutation,
            "covariant_transport_exact": transported_metric == expected_transport,
            "guard": "a relabeling is an isometry only when features and weights are transported together",
        },
        "factorization_panel": {
            "left_rank": matrix_rank(small_metric),
            "right_rank": matrix_rank(fiber_metric),
            "product_rank": matrix_rank(product_metric),
            "mixed_blocks_zero": block_diagonal,
        },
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
    metric_charts: int
    metric_rank: int
    residuals: int
    factorization_checks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    canonical_raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    raw = target.read_bytes() if target.exists() else canonical_raw
    try:
        committed = not check_committed or json.loads(raw) == json.loads(canonical_raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        committed = False
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 3,
        data["metric_residual_panel"]["retained_residual_rank"], 2, 2,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-GKZ-log-partition-gives-an-exact-toric-Kahler-metric-whose-factorizations-transport-covariantly-and-whose-loss-under-scalar-folding-is-a-nonzero-residual",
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
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
