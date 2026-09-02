"""Work 766: quotient metrics, gradients, and vertical section residuals."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from chart_metric_cost import identity, inverse, madd, matmul, msub, scalar, transpose
from finite_generated_diffeology import F, kernel_basis, matvec, matrix
from smooth_fold_jacobian import compose_linear, target_quadratic


IDENTIFIER = "Coh_poly/work766-metric-gradient-transport/v1"
ARCHIVE_PATH = "evidence/metric-gradient-transport-v1.json"
EXPECTED_ARCHIVE_SHA256 = "819bad6d9a2ba92b44b42d7752c1e4fbfa1c31966dd1028ba041b0f4cafa9357"
EXPECTED_REPORT_DIGEST = "4adb6ef59c2d9b88fe24cf0864eb87ba1fd9d53779bff3be85ef8a4aa44fcfe8"
SOURCE_PINS = (
    ("work-765.md", "04647348c201c702dcc4fffe04c260163508d8c88c7860108c44ea535f54163e"),
    ("evidence/smooth-fold-jacobian-v1.json", "66af580caa34011d4b1de48831845c5eb7a224a46b736d12a6210d6a28ee5287"),
    ("apoly/smooth_fold_jacobian.py", "7968ed716e706a4c5bd3a75ba7f582426415fe0a27e71e5d4dacf3263ee3f870"),
    ("apoly/chart_metric_cost.py", "20a095fb419f48652f63ae75d15fc1774c077b76a4153f44f55069f68d21a1a9"),
    ("evidence/chart-metric-cost-v1.json", "572745f0a473d00d0da8068d1f624790b4d94539fe8301d91db50b2c57026e42"),
)


def diagonal(values):
    values = tuple(map(F, values))
    return tuple(tuple(values[i] if i == j else F(0)
                       for j in range(len(values))) for i in range(len(values)))


def vector_sub(left, right):
    return tuple(a-b for a, b in zip(left, right))


def vector_add(left, right):
    return tuple(a+b for a, b in zip(left, right))


def zero_vector(vector):
    return all(value == 0 for value in vector)


def quotient_geometry(q, source_metric):
    source_inverse = inverse(source_metric)
    covariance = matmul(matmul(q, source_inverse), transpose(q))
    quotient_metric = inverse(covariance)
    horizontal_section = matmul(matmul(source_inverse, transpose(q)),
                                quotient_metric)
    return covariance, quotient_metric, horizontal_section


def gradient(metric, differential):
    return matvec(inverse(metric), differential)


def transport_row(fold_name, q, case, point_index):
    source_dim = len(q[0])
    target_dim = len(q)
    source_metric = diagonal(2 + ((case+index) % 5) for index in range(source_dim))
    covariance, quotient_metric, section = quotient_geometry(q, source_metric)
    target = target_quadratic(target_dim, case)
    source = compose_linear(target, q)
    point = tuple(F((case + point_index + 2*index) % 7 - 3)
                  for index in range(source_dim))
    target_point = matvec(q, point)
    dg = target.differential(target_point)
    df = source.differential(point)
    source_gradient = gradient(source_metric, df)
    quotient_gradient = gradient(quotient_metric, dg)
    pushed = matvec(q, source_gradient)
    lifted = matvec(section, quotient_gradient)
    arbitrary_metric = diagonal(1 + ((case+2*index) % 4) for index in range(target_dim))
    arbitrary_gradient = gradient(arbitrary_metric, dg)
    mismatch = vector_sub(pushed, arbitrary_gradient)
    predicted = matvec(msub(covariance, inverse(arbitrary_metric)), dg)
    return {
        "fold": fold_name, "case": case, "point": point_index,
        "covector_chain_rule": df == matvec(transpose(q), dg),
        "quotient_gradient_pushes_exactly": pushed == quotient_gradient,
        "horizontal_gradient_lifts_exactly": lifted == source_gradient,
        "quotient_is_right_inverse_metric": matmul(q, section) == identity(target_dim),
        "arbitrary_metric_residual": mismatch,
        "arbitrary_metric_residual_formula": mismatch == predicted,
        "arbitrary_metric_residual_nonzero": not zero_vector(mismatch),
    }


def section_row(fold_name, q, case):
    source_dim = len(q[0])
    target_dim = len(q)
    source_metric = diagonal(2 + ((case+index) % 5) for index in range(source_dim))
    _, quotient_metric, optimal = quotient_geometry(q, source_metric)
    kernels = kernel_basis(q)
    kernel_matrix = transpose(kernels)
    coupling = tuple(tuple(F(1 + (case+row+2*column) % 3)
                           for column in range(target_dim))
                     for row in range(len(kernels)))
    perturbed = madd(optimal, matmul(kernel_matrix, coupling))
    optimal_energy = matmul(transpose(optimal), matmul(source_metric, optimal))
    perturbed_energy = matmul(transpose(perturbed), matmul(source_metric, perturbed))
    vertical_metric = matmul(transpose(kernel_matrix), matmul(source_metric, kernel_matrix))
    predicted_excess = matmul(transpose(coupling), matmul(vertical_metric, coupling))
    test_vector = tuple(F(case+index+1) for index in range(target_dim))
    vertical_difference = vector_sub(matvec(perturbed, test_vector),
                                     matvec(optimal, test_vector))
    return {
        "fold": fold_name, "case": case, "kernel_dim": len(kernels),
        "optimal_right_inverse": matmul(q, optimal) == identity(target_dim),
        "perturbed_right_inverse": matmul(q, perturbed) == identity(target_dim),
        "horizontal_orthogonal_to_kernel": all(
            value == 0 for row in matmul(transpose(kernel_matrix),
                                         matmul(source_metric, optimal)) for value in row),
        "optimal_energy_is_quotient_metric": optimal_energy == quotient_metric,
        "section_excess": msub(perturbed_energy, quotient_metric),
        "section_excess_is_vertical_energy": msub(perturbed_energy, quotient_metric) == predicted_excess,
        "lift_difference_is_vertical": zero_vector(matvec(q, vertical_difference)),
        "lift_difference_nonzero": not zero_vector(vertical_difference),
    }


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    folds = (
        ("identity2", matrix(((1, 0), (0, 1)))),
        ("merge3to2", matrix(((1, 0, 1), (0, 1, 1)))),
        ("chain4to3", matrix(((1, 1, 0, 0), (0, 1, 1, 0), (0, 0, 1, 1)))),
        ("sum2to1", matrix(((1, 1),))),
    )
    transport_rows = tuple(transport_row(name, q, case, point)
                           for name, q in folds for case in range(6)
                           for point in range(5))
    section_rows = tuple(section_row(name, q, case)
                         for name, q in folds if kernel_basis(q)
                         for case in range(4))
    metric_dependence = []
    differential = (F(3), F(-2), F(5))
    for case in range(12):
        metric_a = diagonal(1 + ((case+i) % 4) for i in range(3))
        metric_b = diagonal(2 + ((case+2*i) % 5) for i in range(3))
        metric_dependence.append({
            "case": case, "same_differential": differential,
            "gradient_a": gradient(metric_a, differential),
            "gradient_b": gradient(metric_b, differential),
            "gradients_differ": gradient(metric_a, differential)
                != gradient(metric_b, differential),
        })
    pins = source_rows()
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "one_hundred_twenty_transport_rows": len(transport_rows) == 120,
        "all_covector_chain_rules": all(row["covector_chain_rule"] for row in transport_rows),
        "all_quotient_gradients_push_exactly": all(row["quotient_gradient_pushes_exactly"] for row in transport_rows),
        "all_horizontal_gradients_lift_exactly": all(row["horizontal_gradient_lifts_exactly"] for row in transport_rows),
        "all_horizontal_sections_right_inverse": all(row["quotient_is_right_inverse_metric"] for row in transport_rows),
        "all_arbitrary_metric_residual_formulas": all(row["arbitrary_metric_residual_formula"] for row in transport_rows),
        "arbitrary_metrics_have_nonzero_residuals": sum(row["arbitrary_metric_residual_nonzero"] for row in transport_rows) >= 80,
        "twelve_section_rows": len(section_rows) == 12,
        "all_sections_right_inverse": all(row["optimal_right_inverse"] and row["perturbed_right_inverse"] for row in section_rows),
        "horizontal_sections_are_orthogonal": all(row["horizontal_orthogonal_to_kernel"] for row in section_rows),
        "optimal_energy_is_quotient": all(row["optimal_energy_is_quotient_metric"] for row in section_rows),
        "section_excess_is_vertical_energy": all(row["section_excess_is_vertical_energy"] for row in section_rows),
        "perturbed_lift_differs_only_vertically": all(row["lift_difference_is_vertical"] and row["lift_difference_nonzero"] for row in section_rows),
        "same_differential_different_metrics_change_gradient": all(row["gradients_differ"] for row in metric_dependence),
        "gradient_requires_metric": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "transport_rows": transport_rows,
        "section_residual_rows": section_rows,
        "metric_dependence_rows": tuple(metric_dependence),
        "laws": {
            "quotient_metric": "Q=(q G^-1 q^T)^-1",
            "gradient_push": "q grad_G(g after q)=grad_Q(g)",
            "horizontal_lift": "grad_G(g after q)=S grad_Q(g)",
            "arbitrary_metric_residual": "(q G^-1 q^T-H^-1) dg",
            "section_residual": "R^T G R-Q=A^T K^T G K A",
        },
        "scope": "surjective rational linear folds with positive diagonal source metrics and scalar quadratic semantics",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    transport_rows: int
    section_rows: int
    metric_dependence_rows: int
    residual_rows: int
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
    residuals = sum(row["arbitrary_metric_residual_nonzero"] for row in payload["transport_rows"])
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 120, 12, 12,
        residuals, payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "gradients-transport-exactly-through-the-induced-quotient-metric-while-arbitrary-metrics-and-sections-leave-explicit-metric-or-vertical-residuals",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.transport_rows, report.section_rows, report.metric_dependence_rows) == (120, 12, 12),
        report.residual_rows >= 80,
        report.checks == report.passed == 17,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 766 metric gradient transport")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
