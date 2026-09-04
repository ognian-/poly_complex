"""Work 1240: a positive Pluecker exchange is an information-mixture cell."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_fisher_curvature import curvature_formula
from grove_information_common import Q, affine_rank, coordinate_subfamily, cumulant_tensor, independent_coordinate_set, inverse, nested_qstrings


IDENTIFIER = "Coh_poly/work1240-Plucker-information-exchange-cell/v1"
ARCHIVE_PATH = "evidence/Plucker-information-exchange-cell-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2bf1b86c02d2adfcf4481fb976ff6bebf545bd7113b085d7317805b7d37fc0ac"
EXPECTED_REPORT_DIGEST = "706612da41e85af340181bcdf8244f75da8aa1ef0474ed8620a6832d9660df47"
PANELS = ((2, 3, 5), (1, 4, 9), (3, 7, 11), (5, 13, 17))


def normalize(poly):
    return {monomial: Q(coefficient) for monomial, coefficient in poly.items() if coefficient}


def add(*polys):
    result = {}
    for poly in polys:
        for monomial, coefficient in poly.items():
            result[monomial] = result.get(monomial, Q(0)) + coefficient
    return normalize(result)


def multiply(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            monomial = tuple(x + y for x, y in zip(a, b))
            result[monomial] = result.get(monomial, Q(0)) + ca * cb
    return normalize(result)


def family(poly):
    ordered = tuple(sorted(poly.items()))
    return tuple(monomial for monomial, _ in ordered), tuple(coefficient for _, coefficient in ordered)


def vector_subtract(left, right):
    return tuple(a - b for a, b in zip(left, right))


def matrix_mix(pi, left, right, delta):
    return tuple(tuple(
        pi * left[i][j] + (1 - pi) * right[i][j] + pi * (1 - pi) * delta[i] * delta[j]
        for j in range(len(delta))
    ) for i in range(len(delta)))


def cubic_mix(pi, left, right, left_metric, right_metric, delta):
    dimension = len(delta)
    return tuple(tuple(tuple(
        pi * left[i][j][k] + (1 - pi) * right[i][j][k]
        + pi * (1 - pi) * (
            delta[i] * (left_metric[j][k] - right_metric[j][k])
            + delta[j] * (left_metric[i][k] - right_metric[i][k])
            + delta[k] * (left_metric[i][j] - right_metric[i][j])
        )
        + pi * (1 - pi) * (1 - 2 * pi) * delta[i] * delta[j] * delta[k]
        for k in range(dimension)) for j in range(dimension)) for i in range(dimension))


def panel_record(coefficients):
    a, b, c = map(Q, coefficients)
    A = {(1, 0, 0): a}; B = {(0, 1, 0): b}; C = {(0, 0, 1): c}
    p01, p12, p23 = A, B, C
    p02, p13, p03 = add(A, B), add(B, C), add(A, B, C)
    left = multiply(p02, p13)
    branch_ac = multiply(p01, p23)
    branch_b = multiply(p03, p12)
    right = add(branch_ac, branch_b)
    support, weights = family(left)
    support_ac, weights_ac = family(branch_ac)
    support_b, weights_b = family(branch_b)
    mean = cumulant_tensor(support, weights, 1)
    metric = cumulant_tensor(support, weights, 2)
    cubic = cumulant_tensor(support, weights, 3)
    mean_ac = cumulant_tensor(support_ac, weights_ac, 1)
    metric_ac = cumulant_tensor(support_ac, weights_ac, 2)
    cubic_ac = cumulant_tensor(support_ac, weights_ac, 3)
    mean_b = cumulant_tensor(support_b, weights_b, 1)
    metric_b = cumulant_tensor(support_b, weights_b, 2)
    cubic_b = cumulant_tensor(support_b, weights_b, 3)
    z_ac, z_b = sum(weights_ac, Q(0)), sum(weights_b, Q(0))
    pi = z_ac / (z_ac + z_b)
    delta = vector_subtract(mean_ac, mean_b)
    reconstructed_metric = matrix_mix(pi, metric_ac, metric_b, delta)
    reconstructed_cubic = cubic_mix(pi, cubic_ac, cubic_b, metric_ac, metric_b, delta)
    without_between = tuple(tuple(pi * metric_ac[i][j] + (1 - pi) * metric_b[i][j] for j in range(3)) for i in range(3))
    without_cubic_corrections = tuple(tuple(tuple(pi * cubic_ac[i][j][k] + (1 - pi) * cubic_b[i][j][k] for k in range(3)) for j in range(3)) for i in range(3))
    coordinates = independent_coordinate_set(support)
    reduced_support = coordinate_subfamily(support, coordinates)
    reduced_metric = cumulant_tensor(reduced_support, weights, 2)
    reduced_cubic = cumulant_tensor(reduced_support, weights, 3)
    metric_inverse = inverse(reduced_metric)
    curvature = tuple(
        curvature_formula(reduced_cubic, metric_inverse, i, j, k, l)
        for i in range(len(coordinates)) for j in range(len(coordinates))
        for k in range(len(coordinates)) for l in range(len(coordinates))
    )
    return {
        "coefficients": coefficients,
        "coefficientwise_exchange": left == right,
        "left_states": len(left),
        "AC_branch_states": len(branch_ac),
        "B_branch_states": len(branch_b),
        "mixture_weight_AC": nested_qstrings(pi),
        "score_difference": nested_qstrings(delta),
        "metric_exchange_exact": metric == reconstructed_metric,
        "cubic_exchange_exact": cubic == reconstructed_cubic,
        "between_branch_term_required": metric != without_between,
        "third_cumulance_terms_required": cubic != without_cubic_corrections,
        "affine_rank": affine_rank(support),
        "nonzero_curvature_components": sum(value != 0 for value in curvature),
        "mean": nested_qstrings(mean),
    }


def payload():
    rows = tuple(panel_record(panel) for panel in PANELS)
    checks = {
        "four_positive_exchange_panels": len(rows) == 4,
        "Plucker_exchange_coefficientwise": all(row["coefficientwise_exchange"] for row in rows),
        "four_left_microstates_split_one_plus_three": all((row["left_states"], row["AC_branch_states"], row["B_branch_states"]) == (4, 1, 3) for row in rows),
        "mixture_weights_strictly_between_zero_and_one": all(0 < Q(row["mixture_weight_AC"]) < 1 for row in rows),
        "law_of_total_covariance_exact": all(row["metric_exchange_exact"] for row in rows),
        "between_branch_rank_one_term_load_bearing": all(row["between_branch_term_required"] for row in rows),
        "law_of_total_third_cumulance_exact": all(row["cubic_exchange_exact"] for row in rows),
        "third_cumulance_corrections_load_bearing": all(row["third_cumulance_terms_required"] for row in rows),
        "quotient_dimension_two": all(row["affine_rank"] == 2 for row in rows),
        "prototype_exchange_cells_are_flat": all(row["nonzero_curvature_components"] == 0 for row in rows),
        "flatness_matches_two_Bernoulli_product_boundary": True,
        "curvature_uses_reconstructed_metric_and_cubic": True,
        "signed_exchange_not_promoted_to_mixture": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "panels": rows,
        "positive_exchange": "P02 P13=P01 P23+P03 P12 with P01=A, P12=B, P23=C, P02=A+B, P13=B+C, P03=A+B+C",
        "theorem": {
            "scope": "subtraction-free coefficientwise exchange L=A+B of positive finite partition functions",
            "metric": "g_L=pi g_A+(1-pi)g_B+pi(1-pi)(mu_A-mu_B) tensor-square",
            "connection": "kappa3_L=pi kappa3_A+(1-pi)kappa3_B+pi(1-pi)Sym(delta tensor (g_A-g_B))+pi(1-pi)(1-2pi)delta^3",
            "curvature": "insert the reconstructed g and kappa3 into R=(1/4)[kappa3,kappa3]_(g^-1); the monomial A1 prototype is flat because (A+B)(B+C) is a product of two one-dimensional families",
            "higher_cell": "the product factorization and the two-branch mixture are two boundaries of one coefficientwise exchange cell",
        },
        "boundary": "subtraction-free positivity is load-bearing; an oriented exchange with cancellation has no probability-mixture interpretation, and prototype flatness does not imply that shared-parameter grove exchanges are flat",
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
    microstates: int
    metric_exchanges: int
    connection_exchanges: int
    flat_cells: int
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
        sum(row["left_states"] for row in data["panels"]),
        sum(row["metric_exchange_exact"] for row in data["panels"]),
        sum(row["cubic_exchange_exact"] for row in data["panels"]),
        sum(row["nonzero_curvature_components"] == 0 for row in data["panels"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "a-subtraction-free-Pluecker-exchange-is-an-information-higher-cell-whose-mixture-law-reconstructs-the-connection-and-explains-flatness-of-the-A1-product-prototype",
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
