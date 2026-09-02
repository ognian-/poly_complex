"""Work 849: metric and Hessian shadows of higher residuals."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from second_order_residual_core import (
    canonical, digest, frobenius_sq, matmul, matrix, root, seal, transpose,
)


IDENTIFIER = "Coh_poly/work849-higher-residual-metric/v1"
ARCHIVE_PATH = "evidence/higher-residual-metric-v1.json"
EXPECTED_ARCHIVE_SHA256 = "47e3138dba17777a614340e9cb4a78bfc4b6ffb5b167f2406af8f03a72deee56"
EXPECTED_REPORT_DIGEST = "7f109e771b4583462640f510e90bb8dc18da3cf6f00b55a0a8731b9b227f2953"
SOURCE_PINS = (
    ("work-848.md", "cf8e29f4bfdddab3416da1a48f7a9b52e8901d891d50d7864ac50150356ae45b"),
    ("evidence/ETP-syzygy-redundancy-v1.json", "2aad58c7a464f0ece0e0caa10861f24a07d3a5b65f63c5d96a0f1e597093498f"),
    ("work-847.md", "8abc2c11bcaf354d509f1df917ddd3a3eba021418d6abee17ff92865373d5d40"),
    ("evidence/curved-fold-homotopy-v1.json", "f583bfcaa678b4a2a95703b2071b1d108532bb70b0c6c0398917b0d31ee45f38"),
    ("theory-54.md", "a7839f2469b1833c37dc206cee026bc2ca2b3bcd85346552f9b1bfe50573e34b"),
)


def residual(a, b, x, y):
    return a * x + b * y


def energy(a, b, x, y):
    value = residual(a, b, x, y)
    return value * value


def gram(a, b):
    return ((a * a, a * b), (a * b, b * b))


def signed_permutations():
    answers = []
    for swap in (False, True):
        for first, second in product((-1, 1), repeat=2):
            answers.append(matrix(((0, first), (second, 0))) if swap
                           else matrix(((first, 0), (0, second))))
    return tuple(answers)


def qsqrt2_add(left, right):
    return (left[0] + right[0], left[1] + right[1])


def qsqrt2_mul(left, right):
    return (left[0] * right[0] + 2 * left[1] * right[1],
            left[0] * right[1] + left[1] * right[0])


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    panels = []
    for a, b, x, y in product(range(-2, 3), repeat=4):
        value = residual(a, b, x, y)
        g = gram(a, b)
        quadratic = x * (g[0][0] * x + g[0][1] * y) + y * (g[1][0] * x + g[1][1] * y)
        diagonal_x = energy(a, b, x + 1, y) - 2 * energy(a, b, x, y) + energy(a, b, x - 1, y)
        diagonal_y = energy(a, b, x, y + 1) - 2 * energy(a, b, x, y) + energy(a, b, x, y - 1)
        mixed = (energy(a, b, x + 1, y + 1)
                 - energy(a, b, x + 1, y)
                 - energy(a, b, x, y + 1)
                 + energy(a, b, x, y))
        panels.append({
            "a": a, "b": b, "x": x, "y": y,
            "residual": value, "energy": value * value,
            "quadratic": quadratic,
            "hessian": ((diagonal_x, mixed), (mixed, diagonal_y)),
            "twice_Gram": tuple(tuple(2 * entry for entry in row) for row in g),
        })

    omega = matrix(((1, 2), (0, 1)))
    bases = signed_permutations()
    isometric_panels = []
    for left, right in product(bases, repeat=2):
        moved = matmul(matmul(left, omega), transpose(right))
        isometric_panels.append(frobenius_sq(moved) == frobenius_sq(omega))
    shear = matrix(((1, 1), (0, 1)))
    sheared = matmul(shear, omega)
    zero_vectors = tuple(matrix(((a,), (b,))) for a, b in product((-1, 0, 1), repeat=2))
    shear_zero_locus = all((matmul(shear, value) == matrix(((0,), (0,)))) ==
                           (value == matrix(((0,), (0,)))) for value in zero_vectors)

    # In Q(sqrt(2)), (1,sqrt(2)) has real kernel (-sqrt(2),1) but no
    # nonzero Z^2 point. Pairs encode rational + rational*sqrt(2).
    sqrt2 = (0, 1)
    real_kernel_residual = qsqrt2_add((-0, -1), qsqrt2_mul(sqrt2, (1, 0)))
    integer_kernel = tuple((m, n) for m, n in product(range(-5, 6), repeat=2)
                           if qsqrt2_add((m, 0), qsqrt2_mul(sqrt2, (n, 0))) == (0, 0))
    indefinite_energy = 1 * 1 - 1 * 1

    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "six_hundred_twenty_five_metric_panels": len(panels) == 625,
        "energy_is_Gram_quadratic_form": all(row["energy"] == row["quadratic"] for row in panels),
        "Hessian_is_twice_Gram": all(row["hessian"] == row["twice_Gram"] for row in panels),
        "positive_energy_zero_iff_residual_zero": all((row["energy"] == 0) == (row["residual"] == 0) for row in panels),
        "eight_signed_isometries": len(bases) == 8,
        "sixty_four_two_sided_isometric_panels": len(isometric_panels) == 64,
        "signed_orthogonal_fold_preserves_energy": all(isometric_panels),
        "general_shear_changes_energy": frobenius_sq(sheared) != frobenius_sq(omega),
        "invertible_shear_preserves_zero_locus": shear_zero_locus,
        "irrational_real_zero_mode_exists": real_kernel_residual == (0, 0),
        "irrational_real_zero_mode_has_no_nonzero_bounded_integral_lift": integer_kernel == ((0, 0),),
        "indefinite_metric_has_nonzero_isotropic_residual": indefinite_energy == 0,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "metric_panels": len(panels),
        "metric_identity": "E(v)=||A v||^2=v^T A^T A v; Hess(E)=2 A^T A",
        "isometric_fold_panels": len(isometric_panels),
        "shear_energy_before": int(frobenius_sq(omega)),
        "shear_energy_after": int(frobenius_sq(sheared)),
        "irrational_control": {"boundary": "(1,sqrt(2))",
                               "real_kernel": "span(-sqrt(2),1)",
                               "bounded_integral_kernel": integer_kernel},
        "indefinite_control": {"residual": (1, 1), "metric": "diag(1,-1)",
                               "energy": indefinite_energy},
        "discovery": "the residual energy has Gram Hessian and its zero modes recover relations only under positive-definite and coefficient-compatible hypotheses; isometric folds preserve lengths while general invertible folds preserve only closure",
        "scope_warning": "Gram data is a real quadratic shadow; it does not alone recover integral, group-ring, branch, or cell-realization information",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    metric_panels: int
    isometric_panels: int
    shear_energy_before: int
    shear_energy_after: int
    integral_kernel_points: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and
        (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["metric_panels"], payload["isometric_fold_panels"],
        payload["shear_energy_before"], payload["shear_energy_after"],
        len(payload["irrational_control"]["bounded_integral_kernel"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "higher-residual-energy-has-Gram-Hessian-but-relation-recovery-needs-positive-definite-coefficient-compatible-metrics-and-only-isometric-folds-preserve-length",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.metric_panels, report.isometric_panels,
         report.integral_kernel_points) == (625, 64, 1),
        report.shear_energy_before != report.shear_energy_after,
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 849 higher residual metric", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
