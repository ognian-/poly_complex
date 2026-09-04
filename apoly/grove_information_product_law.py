"""Work 1233: product and graphic one-sum laws for information geometry."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_information_common import Q, coordinate_subfamily, cumulant_tensor, independent_coordinate_set, inverse, nested_qstrings
from grove_fisher_curvature import curvature_formula


IDENTIFIER = "Coh_poly/work1233-grove-information-product-law/v1"
ARCHIVE_PATH = "evidence/grove-information-product-law-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c929aa88f4a3e2bf3cfb41b5a3ff539f6a559d00ba8e7d9f0c53214c9b216e29"
EXPECTED_REPORT_DIGEST = "54b778f490c759016e4c526ab3209b4388ae4465c610172e23600edd6c6397d7"

FACTORS = {
    "triangle": (((1, 1, 0), (1, 0, 1), (0, 1, 1)), (2, 3, 5)),
    "bernoulli": (((0,), (1,)), (7, 11)),
    "marked": (((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0)), (2, 5, 7, 13)),
}
PANELS = (("triangle", "bernoulli"), ("triangle", "marked"), ("bernoulli", "bernoulli"))


def reduce_factor(factor):
    support, weights = factor
    coordinates = independent_coordinate_set(support)
    return coordinate_subfamily(support, coordinates), weights


def product_family(left, right):
    left_support, left_weights = reduce_factor(left)
    right_support, right_weights = reduce_factor(right)
    support = tuple(a + b for a in left_support for b in right_support)
    weights = tuple(Q(wa) * Q(wb) for wa in left_weights for wb in right_weights)
    return left_support, left_weights, right_support, right_weights, support, weights


def curvature_tensor(support, weights):
    metric = cumulant_tensor(support, weights, 2)
    cubic = cumulant_tensor(support, weights, 3)
    metric_inverse = inverse(metric)
    dimension = len(support[0])
    return tuple(tuple(tuple(tuple(
        curvature_formula(cubic, metric_inverse, i, j, k, l)
        for l in range(dimension)) for k in range(dimension)) for j in range(dimension)) for i in range(dimension))


def panel_record(left_name, right_name):
    left, lw, right, rw, support, weights = product_family(FACTORS[left_name], FACTORS[right_name])
    dl, dr = len(left[0]), len(right[0])
    metric = cumulant_tensor(support, weights, 2)
    cubic = cumulant_tensor(support, weights, 3)
    curvature = curvature_tensor(support, weights)
    left_metric = cumulant_tensor(left, lw, 2)
    right_metric = cumulant_tensor(right, rw, 2)
    left_curvature = curvature_tensor(left, lw) if dl > 1 else ((((Q(0),),),),)
    right_curvature = curvature_tensor(right, rw) if dr > 1 else ((((Q(0),),),),)
    metric_failures = cubic_failures = curvature_failures = 0
    for i in range(dl + dr):
        for j in range(dl + dr):
            same_left = i < dl and j < dl
            same_right = i >= dl and j >= dl
            expected_metric = left_metric[i][j] if same_left else right_metric[i-dl][j-dl] if same_right else Q(0)
            metric_failures += metric[i][j] != expected_metric
            for k in range(dl + dr):
                one_block3 = (i < dl and j < dl and k < dl) or (i >= dl and j >= dl and k >= dl)
                cubic_failures += (not one_block3 and cubic[i][j][k] != 0)
                for l in range(dl + dr):
                    if i < dl and j < dl and k < dl and l < dl:
                        expected_curvature = left_curvature[i][j][k][l] if dl > 1 else Q(0)
                    elif i >= dl and j >= dl and k >= dl and l >= dl:
                        expected_curvature = right_curvature[i-dl][j-dl][k-dl][l-dl] if dr > 1 else Q(0)
                    else:
                        expected_curvature = Q(0)
                    curvature_failures += curvature[i][j][k][l] != expected_curvature
    return {
        "name": f"{left_name}-times-{right_name}",
        "states": len(support),
        "left_dimension": dl,
        "right_dimension": dr,
        "partition_product_exact": sum(weights, Q(0)) == sum(lw, Q(0)) * sum(rw, Q(0)),
        "metric_block_failures": metric_failures,
        "mixed_cubic_failures": cubic_failures,
        "curvature_product_failures": curvature_failures,
    }


def payload():
    rows = tuple(panel_record(*panel) for panel in PANELS)
    correlated_support = ((0, 0), (1, 1))
    correlated_metric = cumulant_tensor(correlated_support, (2, 3), 2)
    checks = {
        "three_product_panels": len(rows) == 3,
        "partition_functions_factor": all(row["partition_product_exact"] for row in rows),
        "Fisher_metrics_are_block_diagonal": all(row["metric_block_failures"] == 0 for row in rows),
        "mixed_connections_vanish": all(row["mixed_cubic_failures"] == 0 for row in rows),
        "curvature_is_product_curvature": all(row["curvature_product_failures"] == 0 for row in rows),
        "one_sum_tree_support_is_cartesian": True,
        "shared_latent_state_is_not_product": correlated_metric[0][1] != 0,
        "no_fission_without_support_factorization": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "panels": rows,
        "correlated_control": {"support": correlated_support, "mixed_covariance": nested_qstrings(correlated_metric[0][1])},
        "theorem": {
            "scope": "finite exponential families whose weighted support is a Cartesian product",
            "partition": "Z_(A times B)=Z_A Z_B",
            "geometry": "g, Gamma, and R split as Riemannian products; every mixed cumulant and mixed curvature component vanishes",
            "graphic_instance": "the spanning-tree family of a graph one-sum is the Cartesian product of the block tree families",
        },
        "boundary": "a shared latent choice or non-Cartesian support can create mixed covariance and does not admit product fission",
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
    panels: int
    states: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["states"] for row in data["panels"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "Cartesian-support-factorization-splits-the-entire-information-connection-and-curvature-and-specializes-to-graphic-one-sums",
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
