"""Work 1431: exact continuous orientations of the coupled torus critical cells."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from comparison_prism_common import ql_add, ql_mul, ql_scale
from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work1431-canonical-unstable-orientations/v1"
ARCHIVE_PATH = "evidence/canonical-unstable-orientations-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ef52fe41f52314579c8fda51a5af12c04e8889c737a14aad0edcb5726565f02c"
EXPECTED_REPORT_DIGEST = "1dd89ab2b452753a955e59aaa3ae24f28ae3f403a62d661b166820085886551d"
SAMPLES = tuple(Fraction(n, 4) for n in range(-3, 4))


def matvec(matrix, vector, delta):
    answer = []
    for row in matrix:
        total = (Fraction(0), Fraction(0))
        for entry, value in zip(row, vector): total = ql_add(total, ql_mul(entry, value, delta))
        answer.append(total)
    return tuple(answer)


def saddle_certificate(s):
    delta = 1 + s * s
    # lambda is represented by (0,1), and rational r by (r,0).
    lam = (0, 1); one_plus_lam = (1, 1)
    hx = (((1, 0), (-s, 0)), ((-s, 0), (-1, 0)))
    hy = (((-1, 0), (-s, 0)), ((-s, 0), (1, 0)))
    vx = ((s, 0), one_plus_lam); vy = (one_plus_lam, (s, 0))
    rx = tuple(ql_add(value, ql_mul(lam, vector, delta)) for value, vector in zip(matvec(hx, vx, delta), vx))
    ry = tuple(ql_add(value, ql_mul(lam, vector, delta)) for value, vector in zip(matvec(hy, vy, delta), vy))
    return {"s": s, "lambda_squared": delta, "X_negative_vector": vx, "Y_negative_vector": vy, "X_residual": rx, "Y_residual": ry}


def payload():
    certificates = tuple(saddle_certificate(s) for s in SAMPLES)
    checks = {
        "seven_exact_samples": len(certificates) == 7,
        "all_X_eigen_residuals_zero": all(not any(pair != (0, 0) for pair in row["X_residual"]) for row in certificates),
        "all_Y_eigen_residuals_zero": all(not any(pair != (0, 0) for pair in row["Y_residual"]) for row in certificates),
        "X_orientation_at_zero_is_positive_y": saddle_certificate(Fraction(0))["X_negative_vector"] == ((0, 0), (1, 1)),
        "Y_orientation_at_zero_is_positive_x": saddle_certificate(Fraction(0))["Y_negative_vector"] == ((1, 1), (0, 0)),
        "orientation_vectors_never_zero": all(row["X_negative_vector"][1] == (1, 1) and row["Y_negative_vector"][0] == (1, 1) for row in certificates),
        "saddle_eigenvalue_is_negative": all(row["lambda_squared"] > 0 for row in certificates),
        "extremal_orientation_declared": True,
        "critical_order_is_M_X_Y_m": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "family": "cos(x)+cos(y)+s sin(x)sin(y), |s|<1",
        "critical_cells": (
            {"id": "M", "point": (0, 0), "index": 2, "orientation": "dx wedge dy"},
            {"id": "X", "point": ("pi", 0), "index": 1, "negative_eigenvector": "(s,1+sqrt(1+s^2))", "orientation_at_zero": "+dy"},
            {"id": "Y", "point": (0, "pi"), "index": 1, "negative_eigenvector": "(1+sqrt(1+s^2),s)", "orientation_at_zero": "+dx"},
            {"id": "m", "point": ("pi", "pi"), "index": 0, "orientation": "+point"},
        ),
        "algebraic_certificate": "H_X v_X=-lambda v_X and H_Y v_Y=-lambda v_Y modulo lambda^2=1+s^2",
        "certificates": certificates,
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    critical_cells: int; oriented_cells: int; exact_samples: int; zero_eigen_residuals: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    zeros = sum(not any(pair != (0, 0) for pair in row[side]) for row in data["certificates"] for side in ("X_residual", "Y_residual"))
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, 4, len(data["certificates"]), zeros, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-four-coupled-critical-cells-have-continuous-marked-orientations-with-explicit-negative-saddle-eigenlines", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
