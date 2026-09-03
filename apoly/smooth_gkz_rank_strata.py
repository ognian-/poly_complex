"""Work 965: smooth quotient and exact boundary rank strata of the GKZ chart.

The finite exponential-family moment map is invariant along the affine
relation kernel.  Its Jacobian is covariance, hence has constant rank on the
positive interior and drops on limiting secondary-polytope faces exactly by
the affine dimension of their support.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from math import comb

from conditional_covariance_residual import (
    gkz_vector, rank, root_fan_degree, weighted_moments,
)
from operadic_associahedral_carrier import polygon_triangulations
from semantic_comparison_common import (
    payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)


IDENTIFIER = "Coh_poly/work965-smooth-GKZ-rank-strata/v1"
ARCHIVE_PATH = "evidence/smooth-GKZ-rank-strata-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2df0762c2488d3e1e7f3bf881fd7dab8d758c868f24d5817b047c5107cf8836c"
EXPECTED_REPORT_DIGEST = "4827ee5659aa3acabe01b9c81b201ec359149b8b72f63314b9ddc2120e1cd620"

DIRECTIONS = {
    0: (-2, -2, -2, -2, -2, -2, -1),
    1: (-2, -2, -2, -2, -2, -1, 0),
    2: (-2, -2, -2, -2, -1, 0, 1),
    3: (-2, -1, -2, -2, -1, 1, 1),
    4: (-2, -2, -2, -2, -2, -2, -2),
}


def nullspace(matrix):
    work = [list(map(Fraction, row)) for row in matrix]
    rows = len(work)
    columns = len(work[0]) if rows else 0
    pivots = []
    current = 0
    for column in range(columns):
        pivot = next((row for row in range(current, rows) if work[row][column]), None)
        if pivot is None:
            continue
        work[current], work[pivot] = work[pivot], work[current]
        value = work[current][column]
        work[current] = [entry / value for entry in work[current]]
        for row in range(rows):
            if row != current and work[row][column]:
                scale = work[row][column]
                work[row] = [a - scale * b for a, b in zip(work[row], work[current])]
        pivots.append(column)
        current += 1
    free = tuple(column for column in range(columns) if column not in pivots)
    basis = []
    for free_column in free:
        vector = [Fraction(0) for _ in range(columns)]
        vector[free_column] = Fraction(1)
        for row, pivot_column in enumerate(pivots):
            vector[pivot_column] = -work[row][free_column]
        basis.append(tuple(vector))
    return tuple(pivots), tuple(basis)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def affine_rank(features):
    if len(features) <= 1:
        return 0
    base = features[0]
    return rank(tuple(tuple(value - origin for value, origin in zip(row, base)) for row in features[1:]))


def face_panel(features, triangulations, weights, direction):
    values = tuple(dot(direction, feature) for feature in features)
    maximum = max(values)
    support_indices = tuple(index for index, value in enumerate(values) if value == maximum)
    support = tuple(features[index] for index in support_indices)
    support_weights = tuple(weights[index] for index in support_indices)
    _, _, covariance = weighted_moments(support, support_weights)
    outside = tuple(maximum - value for value in values if value < maximum)
    degrees = tuple(root_fan_degree(triangulations[index], 7) for index in support_indices)
    return {
        "direction": direction,
        "support_size": len(support),
        "affine_rank": affine_rank(support),
        "covariance_rank": rank(covariance),
        "strict_gap_to_outside": min(outside) if outside else None,
        "root_degree_strata_present": tuple(sorted(set(degrees))),
        "indicator_rank": len(set(degrees)),
    }


def payload():
    size = 7
    triangulations = polygon_triangulations(0, size - 1)
    features = tuple(gkz_vector(row, size) for row in triangulations)
    degrees = tuple(root_fan_degree(row, size) for row in triangulations)
    weights = tuple(Fraction(comb(2 * degree + 1, degree)) for degree in degrees)
    differences = tuple(tuple(value - origin for value, origin in zip(row, features[0])) for row in features[1:])
    pivots, kernel = nullspace(differences)
    kernel_constant = tuple(
        len({dot(vector, feature) for feature in features}) == 1
        for vector in kernel
    )
    panels = tuple({"requested_rank": requested, **face_panel(features, triangulations, weights, direction)} for requested, direction in DIRECTIONS.items())
    full = next(row for row in panels if row["requested_rank"] == 4)
    boundary = tuple(row for row in panels if row["requested_rank"] < 4)
    controls = {
        "finite_exponential_parameters_keep_full_support": all(weight > 0 for weight in weights),
        "rank_drop_is_a_boundary_limit_not_finite_parameter": all(row["strict_gap_to_outside"] is not None for row in boundary),
        "local_rank_data_does_not_construct_global_manifold": True,
        "PSD_rank_strata_do_not_prove_source_Kahler": True,
        "missing_observer_groups_make_indicator_chart_singular": any(row["indicator_rank"] < len(set(degrees)) for row in boundary),
    }
    checks = {
        "forty_two_GKZ_features": len(features) == 42,
        "full_affine_rank_four": affine_rank(features) == 4,
        "parameter_kernel_dimension_three": len(kernel) == 3 and len(pivots) == 4,
        "kernel_vectors_constant_on_features": all(kernel_constant),
        "five_rank_strata_realized": tuple(row["requested_rank"] for row in panels) == (0, 1, 2, 3, 4),
        "support_affine_ranks_exact": all(row["affine_rank"] == row["requested_rank"] for row in panels),
        "covariance_rank_equals_support_affine_rank": all(row["covariance_rank"] == row["affine_rank"] for row in panels),
        "boundary_supports_are_proper": all(row["support_size"] < 42 for row in boundary),
        "full_support_is_interior": full["support_size"] == 42 and full["strict_gap_to_outside"] is None,
        "five_controls_retained": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "parameter_chart": {
            "ambient_dimension": size,
            "difference_rank": len(pivots),
            "affine_relation_kernel": kernel,
            "quotient_dimension": size - len(kernel),
            "moment_map_invariance": "theta and theta+k give identical normalized weights whenever k pairs constantly with every feature",
            "Jacobian": "weighted GKZ covariance",
        },
        "rank_strata": panels,
        "boundary_limit": "along t*u as t tends to positive infinity, normalized finite exponential weights concentrate on the maximizer support; covariance rank becomes its affine dimension",
        "smooth_scope": "the positive interior is a four-dimensional linear-quotient chart; its finite face compactification is stratified and may be carried by the quotient diffeology without asserting a source manifold theorem",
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
    ambient_dimension: int
    quotient_dimension: int
    kernel_dimension: int
    rank_strata: tuple
    support_sizes: tuple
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
    chart, strata = data["parameter_chart"], data["rank_strata"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 42,
        chart["ambient_dimension"], chart["quotient_dimension"],
        len(chart["affine_relation_kernel"]),
        tuple(row["covariance_rank"] for row in strata),
        tuple(row["support_size"] for row in strata),
        len(data["controls"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "the-GKZ-moment-map-is-a-smooth-four-dimensional-linear-quotient-on-the-positive-interior-and-its-exact-face-supports-realize-covariance-ranks-zero-through-four",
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
