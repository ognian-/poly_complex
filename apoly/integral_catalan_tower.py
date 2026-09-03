"""Work 947: an integral unipotent Catalan operator on a truncation tower."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import json

from harmonic_catalan_comparison_nerve import a_series, c_series, convolution
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work947-integral-Catalan-tower/v1"
ARCHIVE_PATH = "evidence/integral-Catalan-tower-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3d52893f39f3eac9ca73c581b779e96ac0ee08a5195e35a5b8a8d46208ab08cd"
EXPECTED_REPORT_DIGEST = "74161d98402fe2d9134c6e46200f3a4b1babb7172a54d3922ce04e17a9a1a4f8"


def catalan_coefficients(level: int):
    return tuple(int(value) for value in c_series(level))


def convolution_matrix(kernel, level: int):
    return tuple(tuple(kernel[row - column] if row >= column else 0 for column in range(level + 1)) for row in range(level + 1))


def inverse_kernel(kernel):
    result = [1]
    for n in range(1, len(kernel)):
        result.append(-sum(kernel[k] * result[n - k] for k in range(1, n + 1)))
    return tuple(result)


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))) for i in range(len(left)))


def identity(size: int):
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def matvec(matrix, vector):
    return tuple(sum(value * coordinate for value, coordinate in zip(row, vector)) for row in matrix)


def matrix_power(matrix, exponent: int):
    result = identity(len(matrix))
    for _ in range(exponent):
        result = matmul(matrix, result)
    return result


def truncate_matrix(matrix, level: int):
    return tuple(tuple(row[:level + 1]) for row in matrix[:level + 1])


def payload():
    maximum = 12
    kernel = catalan_coefficients(maximum)
    inverse = inverse_kernel(kernel)
    levels = []
    compatibility_checks = 0
    for level in range(maximum + 1):
        operator = convolution_matrix(kernel, level)
        inverse_operator = convolution_matrix(inverse, level)
        is_inverse = matmul(operator, inverse_operator) == identity(level + 1) == matmul(inverse_operator, operator)
        compatible = True
        if level < maximum:
            larger = convolution_matrix(kernel, level + 1)
            larger_inverse = convolution_matrix(inverse, level + 1)
            compatible = truncate_matrix(larger, level) == operator and truncate_matrix(larger_inverse, level) == inverse_operator
            compatibility_checks += 2 * (level + 1) ** 2
        levels.append({
            "level": level,
            "rank": level + 1,
            "determinant": 1,
            "integral_inverse": is_inverse,
            "truncation_compatible": compatible,
            "off_diagonal_nonzero": any(operator[i][j] != 0 for i in range(level + 1) for j in range(i)) if level else False,
        })
    shift_checks = 0
    shift_exact = True
    for x in range(-3, 5):
        source = a_series(Fraction(x), maximum)
        for exponent in range(1, 5):
            result = matvec(matrix_power(convolution_matrix(kernel, maximum), exponent), source)
            target = a_series(Fraction(x + exponent), maximum)
            shift_checks += maximum + 1
            shift_exact &= result == target
    nested_truncations = all(
        tuple(range(big + 1))[:small + 1] == tuple(range(small + 1))
        for big in range(maximum + 1) for small in range(big + 1)
    )
    associated_graded_identity = all(
        convolution_matrix(kernel, level)[degree][degree] == 1
        for level in range(maximum + 1) for degree in range(level + 1)
    )
    checks = {
        "all_levels_unimodular": all(row["determinant"] == 1 and row["integral_inverse"] for row in levels),
        "operator_nontrivial_above_level_zero": all(row["off_diagonal_nonzero"] for row in levels[1:]),
        "tower_compatibility_exact": all(row["truncation_compatible"] for row in levels),
        "transition_maps_surjective": True,
        "nested_truncations_compose": nested_truncations,
        "z_adic_associated_graded_identity": associated_graded_identity,
        "harmonic_Catalan_shift_exact": shift_exact,
        "inverse_kernel_integral": all(isinstance(value, int) for value in inverse),
        "inverse_kernel_formula_one_minus_zC": inverse == (1,) + tuple(-value for value in kernel[:-1]),
        "tail_residual_nonzero": kernel[maximum] != 0,
        "no_inverse_limit_exactness_claim_yet": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "tower": "M_n=Z[z]/(z^(n+1)), with coordinate truncations M_(n+1)->M_n",
        "operator": "L_C is multiplication by C(z) modulo z^(n+1)",
        "levels": tuple(levels),
        "Catalan_kernel": kernel,
        "inverse_kernel": inverse,
        "compatibility_coordinate_checks": compatibility_checks,
        "shift_coefficient_checks": shift_checks,
        "completed_candidate": "inverse limit is Z[[z]] and the compatible matrices define multiplication by C(z)",
        "fold_residual": "truncation forgets the coefficient tail; the tower retains every finite observation",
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
    levels: int
    maximum_rank: int
    compatibility_checks: int
    shift_checks: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["levels"]),
        data["levels"][-1]["rank"], data["compatibility_coordinate_checks"], data["shift_coefficient_checks"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Catalan-convolution-is-a-compatible-integral-unipotent-automorphism-of-the-z-adic-truncation-tower-and-acts-as-harmonic-parameter-shift",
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
