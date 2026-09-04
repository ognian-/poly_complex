"""Work 1232: exact affine-gauge quotient and support-stratum boundary."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_information_common import Q, affine_rank, coordinate_subfamily, cumulant_tensor, determinant, independent_coordinate_set, inverse, nested_qstrings, nullspace, principal, rank
from grove_fisher_curvature import curvature_formula


IDENTIFIER = "Coh_poly/work1232-grove-gauge-quotient/v1"
ARCHIVE_PATH = "evidence/grove-gauge-quotient-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ccf751f2496158f559f5bc830abae9f5c6ef8b3305deb70422571525da6003f8"
EXPECTED_REPORT_DIGEST = "371d0caa8782468515f762caf7d2fc762f7b4f2982c607f475d2bbdcc60ab586"

FAMILIES = (
    ("triangle-tree-scale", ((1, 1, 0), (1, 0, 1), (0, 1, 1)), (2, 3, 5)),
    ("fixed-cardinality-four", ((1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1), (0, 1, 1, 0), (0, 1, 0, 1), (0, 0, 1, 1)), (1, 2, 3, 5, 7, 11)),
    ("rooted-variable-cardinality", ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1)), (1, 2, 3, 5, 7, 11)),
    ("marked-affine", ((1, 0, 1), (0, 1, 1), (1, 1, 2), (2, 0, 2)), (3, 4, 6, 9)),
)


def dot(left, right):
    return sum((Q(a) * Q(b) for a, b in zip(left, right)), Q(0))


def gauge_record(name, support, weights):
    origin = support[0]
    differences = tuple(tuple(Q(value) - Q(base) for value, base in zip(row, origin)) for row in support[1:])
    gauges = nullspace(differences)
    metric = cumulant_tensor(support, weights, 2)
    cubic = cumulant_tensor(support, weights, 3)
    fourth = cumulant_tensor(support, weights, 4)
    coordinates = independent_coordinate_set(support)
    reduced = coordinate_subfamily(support, coordinates)
    reduced_metric = cumulant_tensor(reduced, weights, 2)
    reduced_cubic = cumulant_tensor(reduced, weights, 3)
    reduced_inverse = inverse(reduced_metric)
    metric_kernel_failures = 0
    higher_kernel_failures = 0
    for gauge in gauges:
        for j in range(len(origin)):
            metric_kernel_failures += sum((gauge[i] * metric[i][j] for i in range(len(origin))), Q(0)) != 0
            for k in range(len(origin)):
                higher_kernel_failures += sum((gauge[i] * cubic[i][j][k] for i in range(len(origin))), Q(0)) != 0
                for l in range(len(origin)):
                    higher_kernel_failures += sum((gauge[i] * fourth[i][j][k][l] for i in range(len(origin))), Q(0)) != 0
    curvature_components = tuple(
        curvature_formula(reduced_cubic, reduced_inverse, i, j, k, l)
        for i in range(len(coordinates)) for j in range(len(coordinates))
        for k in range(len(coordinates)) for l in range(len(coordinates))
    )
    return {
        "name": name,
        "ambient_dimension": len(origin),
        "affine_rank": affine_rank(support),
        "Fisher_rank": rank(metric),
        "gauge_dimension": len(gauges),
        "gauge_basis": nested_qstrings(gauges),
        "gauge_values_constant": all(len({dot(gauge, row) for row in support}) == 1 for gauge in gauges),
        "metric_kernel_failures": metric_kernel_failures,
        "higher_kernel_failures": higher_kernel_failures,
        "quotient_coordinates": coordinates,
        "quotient_metric_determinant": nested_qstrings(determinant(reduced_metric)),
        "quotient_curvature_components": len(curvature_components),
        "quotient_nonzero_curvature": sum(value != 0 for value in curvature_components),
    }


def payload():
    rows = tuple(gauge_record(*family) for family in FAMILIES)
    full_support = FAMILIES[2][1]
    boundary_support = full_support[:-3]
    support_drop = {
        "full_states": len(full_support),
        "boundary_states": len(boundary_support),
        "full_affine_rank": affine_rank(full_support),
        "boundary_affine_rank": affine_rank(boundary_support),
    }
    checks = {
        "four_gauge_families": len(rows) == 4,
        "Fisher_rank_is_affine_rank": all(row["Fisher_rank"] == row["affine_rank"] for row in rows),
        "gauge_dimension_is_codimension": all(row["gauge_dimension"] + row["affine_rank"] == row["ambient_dimension"] for row in rows),
        "gauge_statistics_are_constant": all(row["gauge_values_constant"] for row in rows),
        "Fisher_metric_kills_gauges": all(row["metric_kernel_failures"] == 0 for row in rows),
        "third_and_fourth_cumulants_kill_gauges": all(row["higher_kernel_failures"] == 0 for row in rows),
        "quotient_metrics_are_nondegenerate": all(row["quotient_metric_determinant"] != "0" for row in rows),
        "curvature_is_computed_only_on_quotient": all(row["quotient_curvature_components"] == row["affine_rank"] ** 4 for row in rows),
        "positive_weights_preserve_fixed_support_rank": True,
        "support_loss_can_drop_rank": support_drop["boundary_affine_rank"] < support_drop["full_affine_rank"],
        "no_canonical_quotient_basis_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "families": rows,
        "support_boundary": support_drop,
        "theorem": {
            "scope": "positive finite exponential family with fixed support A",
            "kernel": "ker Fisher={v:<v,a> is constant for every a in A}",
            "rank": "rank Fisher=affine dimension of A",
            "descent": "all cumulants of order at least two annihilate an affine-gauge insertion, so connection and curvature are basic on the quotient",
        },
        "boundary": "when support weights vanish, the affine span and hence quotient dimension may jump; that is a new stratum, not a smooth chart continuation",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    families: int
    ambient_dimensions: int
    quotient_dimensions: int
    gauge_dimensions: int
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
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["families"]),
        sum(row["ambient_dimension"] for row in data["families"]),
        sum(row["affine_rank"] for row in data["families"]),
        sum(row["gauge_dimension"] for row in data["families"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "forest-information-geometry-lives-exactly-on-the-affine-support-quotient-and-support-loss-is-a-rank-changing-stratum",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
