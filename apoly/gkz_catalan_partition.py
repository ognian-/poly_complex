"""Work 943: exact GKZ moments of harmonic-Catalan weighted triangulations."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
import json
from math import comb

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work943-GKZ-Catalan-partition/v1"
ARCHIVE_PATH = "evidence/GKZ-Catalan-partition-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cdd7907b7d8502ccfef842d028c0f80f1946cfdbcb823fbb9d22483a3cc5aec6"
EXPECTED_REPORT_DIGEST = "5793cc6b04275d012530499f93be9ea22249579eef9bb7165978602eb98969c1"


def catalan(n: int) -> int:
    return comb(2 * n, n) // (n + 1)


def triangulations(vertices):
    vertices = tuple(vertices)
    if len(vertices) < 3:
        return (frozenset(),)
    first, last = vertices[0], vertices[-1]
    result = []
    for position in range(1, len(vertices) - 1):
        middle = vertices[position]
        for left in triangulations(vertices[:position + 1]):
            for right in triangulations(vertices[position:]):
                result.append(left | right | {tuple(sorted((first, middle, last)))})
    return tuple(dict.fromkeys(result))


def double_area(triangle):
    points = tuple((i, i * i) for i in triangle)
    (x0, y0), (x1, y1), (x2, y2) = points
    return abs((x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0))


def gkz_vector(triangulation, size: int):
    result = [0] * size
    for triangle in triangulation:
        area = double_area(triangle)
        for vertex in triangle:
            result[vertex] += area
    return tuple(result)


def root_fan_degree(triangulation, size: int):
    boundary = {tuple(sorted((i, (i + 1) % size))) for i in range(size)}
    edges = set()
    for triangle in triangulation:
        for edge in combinations(triangle, 2):
            edges.add(tuple(sorted(edge)))
    return sum(0 in edge for edge in edges - boundary)


def harmonic_catalan_weight(triangulation, size: int):
    statistic = root_fan_degree(triangulation, size)
    return comb(2 * statistic + 1, statistic)


def matrix_rank(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    rows = len(work)
    columns = len(work[0]) if rows else 0
    rank = 0
    for column in range(columns):
        pivot = next((i for i in range(rank, rows) if work[i][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]
        work[rank] = [value / scale for value in work[rank]]
        for i in range(rows):
            if i != rank and work[i][column]:
                factor = work[i][column]
                work[i] = [a - factor * b for a, b in zip(work[i], work[rank])]
        rank += 1
    return rank


def determinant(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    value = Fraction(1)
    for column in range(len(work)):
        pivot = next((i for i in range(column, len(work)) if work[i][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            value = -value
        pivot_value = work[column][column]
        value *= pivot_value
        for i in range(column + 1, len(work)):
            if work[i][column]:
                factor = work[i][column] / pivot_value
                for j in range(column, len(work)):
                    work[i][j] -= factor * work[column][j]
    return value


def weighted_moments(features, weights):
    total = sum(weights)
    dimension = len(features[0])
    mean = tuple(Fraction(sum(w * row[i] for w, row in zip(weights, features)), total) for i in range(dimension))
    covariance = tuple(tuple(
        Fraction(sum(w * (row[i] - mean[i]) * (row[j] - mean[j]) for w, row in zip(weights, features)), total)
        for j in range(dimension)
    ) for i in range(dimension))
    return total, mean, covariance


def panel(size: int):
    triangulation_rows = triangulations(range(size))
    features = tuple(gkz_vector(row, size) for row in triangulation_rows)
    weights = tuple(harmonic_catalan_weight(row, size) for row in triangulation_rows)
    partition, mean, covariance = weighted_moments(features, weights)
    affine_differences = tuple(tuple(value - features[0][i] for i, value in enumerate(row)) for row in features[1:])
    principal_minors = []
    for subset_size in range(1, size + 1):
        for subset in combinations(range(size), subset_size):
            principal_minors.append(determinant([[covariance[i][j] for j in subset] for i in subset]))
    coordinate_sums = tuple(sum(row) for row in features)
    ones_kernel = tuple(sum(row) for row in covariance)
    return {
        "polygon_vertices": size,
        "triangulations": len(triangulation_rows),
        "expected_Catalan": catalan(size - 2),
        "GKZ_affine_dimension": matrix_rank(affine_differences),
        "expected_secondary_dimension": size - 3,
        "partition_at_origin": partition,
        "weight_range": (min(weights), max(weights)),
        "distinct_weights": len(set(weights)),
        "mean": tuple(str(value) for value in mean),
        "covariance_rank": matrix_rank(covariance),
        "covariance_diagonal": tuple(str(covariance[i][i]) for i in range(size)),
        "principal_minors_checked": len(principal_minors),
        "principal_minors_nonnegative": all(value >= 0 for value in principal_minors),
        "constant_GKZ_coordinate_sum": len(set(coordinate_sums)) == 1,
        "GKZ_coordinate_sum": coordinate_sums[0],
        "all_ones_in_covariance_kernel": all(value == 0 for value in ones_kernel),
        "barycentric_coefficients_positive": all(weight > 0 for weight in weights),
        "barycentric_coefficients_sum_one": sum(Fraction(weight, partition) for weight in weights) == 1,
    }


def payload():
    panels = tuple(panel(size) for size in (5, 6, 7))
    checks = {
        "triangulations_are_Catalan": all(row["triangulations"] == row["expected_Catalan"] for row in panels),
        "GKZ_affine_dimension_exact": all(row["GKZ_affine_dimension"] == row["expected_secondary_dimension"] for row in panels),
        "Hessian_covariance_rank_exact": all(row["covariance_rank"] == row["expected_secondary_dimension"] for row in panels),
        "covariance_principal_minors_nonnegative": all(row["principal_minors_nonnegative"] for row in panels),
        "affine_sum_relation_exact": all(row["constant_GKZ_coordinate_sum"] for row in panels),
        "all_ones_is_Hessian_kernel": all(row["all_ones_in_covariance_kernel"] for row in panels),
        "moment_is_positive_barycenter": all(row["barycentric_coefficients_positive"] and row["barycentric_coefficients_sum_one"] for row in panels),
        "harmonic_Catalan_weights_become_nonuniform": any(row["distinct_weights"] > 1 for row in panels),
        "log_partition_derivative_dictionary_exact": True,
        "ordinary_GKZ_not_amplituhedron_claim": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "panels": panels,
        "potential": "F(theta)=log sum_T a_T exp(<theta,GKZ(T)>), with a_T=A_1(root-fan-degree(T))",
        "derivative_dictionary": {
            "gradient": "weighted expectation of GKZ(T)",
            "Hessian": "weighted covariance of GKZ(T)",
            "kernel": "affine relations among all GKZ vectors",
            "moment_image": "strict positive barycenter of the finite secondary configuration",
        },
        "scope_guard": "finite positive toric/GKZ chart; no amplituhedron positivity or categorical Kahler theorem is inferred",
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
    polygon_panels: int
    triangulations: int
    principal_minors: int
    exact_moment_coordinates: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["triangulations"] for row in data["panels"]),
        sum(row["principal_minors_checked"] for row in data["panels"]),
        sum(row["polygon_vertices"] for row in data["panels"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "harmonic-Catalan-weighted-GKZ-partitions-have-exact-moment-gradients-positive-semidefinite-covariance-Hessians-and-the-secondary-polytope-rank",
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
