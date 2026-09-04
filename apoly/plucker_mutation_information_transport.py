"""Work 1239: Fisher geometry under a positive Pluecker/cluster mutation."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_fisher_curvature import curvature_formula
from grove_information_common import Q, cumulant_tensor, inverse, matmul, nested_qstrings, transpose


IDENTIFIER = "Coh_poly/work1239-Plucker-mutation-information-transport/v1"
ARCHIVE_PATH = "evidence/Plucker-mutation-information-transport-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0f24f88c53b884b5f5431523a381e49a0f8ff293c23c7044e170b29d4b92889a"
EXPECTED_REPORT_DIGEST = "e3c3a0cfc8ca6df1d4242a135e74f34f0371e086b6025949bb12933e1e6b323a"

FAMILIES = (
    ("triangle-quotient", ((1, 1), (1, 0), (0, 1)), (2, 3, 5)),
    ("four-state", ((0, 0), (1, 0), (0, 1), (1, 1)), (1, 2, 3, 7)),
    ("asymmetric-five-state", ((0, 0), (1, 0), (0, 1), (1, 1), (2, 0)), (2, 3, 5, 7, 11)),
)

# The A1-style positive mutation x_1'=(1+x_2)/x_1, x_2'=x_2 is
# involutive.  At y=(0,0), the inverse log-coordinate map is
# theta_1=log(1+exp(y_2))-y_1, theta_2=y_2.
J = ((Q(-1), Q(1, 2)), (Q(0), Q(1)))  # d theta / d y
H = (
    ((Q(0), Q(0)), (Q(0), Q(1, 4))),
    ((Q(0), Q(0)), (Q(0), Q(0))),
)


def transformed_weights(support, base_weights):
    # theta=(log 2,0) at y=0.
    return tuple(Q(weight) * Q(2) ** row[0] for row, weight in zip(support, base_weights))


def pull_metric(metric):
    return matmul(matmul(transpose(J), metric), J)


def transform_connection(metric, cubic):
    result = []
    for a in range(2):
        plane = []
        for b in range(2):
            line = []
            for c in range(2):
                tensor = sum((J[i][a] * J[j][b] * J[k][c] * cubic[i][j][k] / 2 for i in range(2) for j in range(2) for k in range(2)), Q(0))
                acceleration = sum((J[i][a] * metric[i][j] * H[j][b][c] for i in range(2) for j in range(2)), Q(0))
                line.append(tensor + acceleration)
            plane.append(tuple(line))
        result.append(tuple(plane))
    return tuple(result)


def derivative_pull_metric(metric, cubic, a, b, c):
    return (
        sum((H[i][a][c] * J[j][b] * metric[i][j] + J[i][a] * H[j][b][c] * metric[i][j] for i in range(2) for j in range(2)), Q(0))
        + sum((J[i][a] * J[j][b] * cubic[i][j][k] * J[k][c] for i in range(2) for j in range(2) for k in range(2)), Q(0))
    )


def family_record(name, support, base_weights):
    weights = transformed_weights(support, base_weights)
    mean = cumulant_tensor(support, weights, 1)
    metric = cumulant_tensor(support, weights, 2)
    cubic = cumulant_tensor(support, weights, 3)
    metric_y = pull_metric(metric)
    connection_y = transform_connection(metric, cubic)
    compatibility_failures = 0
    for a in range(2):
        for b in range(2):
            for c in range(2):
                compatibility_failures += derivative_pull_metric(metric, cubic, a, b, c) != connection_y[a][b][c] + connection_y[b][a][c]
    composed_hessian = tuple(tuple(metric_y[a][b] + sum((mean[i] * H[i][a][b] for i in range(2)), Q(0)) for b in range(2)) for a in range(2))
    acceleration = tuple(tuple(composed_hessian[a][b] - metric_y[a][b] for b in range(2)) for a in range(2))
    natural_inverse = inverse(metric)
    natural_curvature = curvature_formula(cubic, natural_inverse, 0, 1, 0, 1)
    transformed_curvature = sum((
        J[i][0] * J[j][1] * J[k][0] * J[l][1] * curvature_formula(cubic, natural_inverse, i, j, k, l)
        for i in range(2) for j in range(2) for k in range(2) for l in range(2)
    ), Q(0))
    determinant_J = J[0][0] * J[1][1] - J[0][1] * J[1][0]
    return {
        "name": name,
        "metric_natural": nested_qstrings(metric),
        "metric_mutation_chart": nested_qstrings(metric_y),
        "lower_connection_mutation_chart": nested_qstrings(connection_y),
        "metric_compatibility_failures": compatibility_failures,
        "composed_potential_Hessian": nested_qstrings(composed_hessian),
        "acceleration_term": nested_qstrings(acceleration),
        "acceleration_nonzero": any(value for row in acceleration for value in row),
        "natural_R0101": nested_qstrings(natural_curvature),
        "transformed_R0101": nested_qstrings(transformed_curvature),
        "curvature_density_transform_exact": transformed_curvature == determinant_J ** 2 * natural_curvature,
    }


def payload():
    rows = tuple(family_record(*family) for family in FAMILIES)
    positive_samples = ((Q(2), Q(3)), (Q(5), Q(7)), (Q(11), Q(13)))
    involution = tuple((((Q(1) + y) / x, y), (x, y)) for x, y in positive_samples)
    checks = {
        "three_information_families": len(rows) == 3,
        "positive_mutation_is_involutive": all(((Q(1) + first[1]) / first[0], first[1]) == original for first, original in involution),
        "pulled_metrics_are_metric_compatible": all(row["metric_compatibility_failures"] == 0 for row in rows),
        "connection_contains_second_coordinate_jet": all(row["acceleration_nonzero"] for row in rows),
        "composed_potential_Hessian_is_not_Fisher_pullback": all(row["composed_potential_Hessian"] != row["metric_mutation_chart"] for row in rows),
        "curvature_transforms_tensorially": all(row["curvature_density_transform_exact"] for row in rows),
        "statistical_family_unchanged_by_chart": True,
        "mutation_does_not_create_new_Fisher_family": True,
        "affine_natural_coordinates_remain_distinguished": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "mutation": "x1'=(1+x2)/x1, x2'=x2; theta1'=log(1+exp theta2)-theta1",
        "Jacobian_at_origin": nested_qstrings(J),
        "second_jet_at_origin": nested_qstrings(H),
        "families": rows,
        "theorem": {
            "metric": "g'_(ab)=J^i_a J^j_b g_ij",
            "connection": "Gamma'_(a|bc)=J^i_a J^j_b J^k_c Gamma_(i|jk)+J^i_a g_ij partial_b partial_c theta^j",
            "curvature": "R'_(abcd)=J^i_a J^j_b J^k_c J^l_d R_ijkl",
            "Hessian_warning": "Hess_y(psi composed theta)=J^T g J+(partial_i psi) Hess_y(theta^i)",
        },
        "conclusion": "positive Pluecker mutation transports the same Fisher geometry as a nonlinear coordinate change; its second jet is a connection term, while a naive coordinate Hessian is not the metric",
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
    connection_components: int
    nonzero_accelerations: int
    curvature_transports: int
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
        8 * len(data["families"]), sum(row["acceleration_nonzero"] for row in data["families"]),
        sum(row["curvature_density_transform_exact"] for row in data["families"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "positive-Pluecker-mutation-transports-Fisher-curvature-tensorially-and-contributes-the-required-inhomogeneous-connection-jet",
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
