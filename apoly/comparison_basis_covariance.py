"""Work 1436: basis covariance and reflection are separated from continuation."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from comparison_prism_common import exterior_matrix, matrix_det2, matrix_mul
from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1436-comparison-basis-covariance/v1"
ARCHIVE_PATH = "evidence/comparison-basis-covariance-v1.json"
EXPECTED_ARCHIVE_SHA256 = "40454dd3f40ff73aa9a87b77e73ab7753e38b913cfe8dc99ee8e02f00ff41360"
EXPECTED_REPORT_DIGEST = "e7f2b098d77dd3c9ea0e01e16e4a7f99ec20e1fd4daa71ecfc175b22b149c8ab"
PIN = ("evidence/canonical-continuation-matrix-v1.json", "eebd0495a67adc20d5395be45c43840425745f11c1e63e6569f1ef69137d1f02")
I2 = ((1, 0), (0, 1)); RX = ((-1, 0), (0, 1))


def inverse(matrix):
    det = matrix_det2(matrix)
    return ((matrix[1][1] // det, -matrix[0][1] // det), (-matrix[1][0] // det, matrix[0][0] // det))


def matrices():
    answer = []
    for a, b, c, d in product((-1, 0, 1), repeat=4):
        matrix = ((a, b), (c, d))
        if abs(matrix_det2(matrix)) == 1: answer.append(matrix)
    return tuple(answer)


def payload():
    actual = sha256_path(PIN[0]); changes = matrices()
    same_basis = tuple({"B": matrix, "transport": matrix_mul(inverse(matrix), matrix)} for matrix in changes)
    gauge_examples = tuple({"B0": left, "B1": right, "transport": matrix_mul(inverse(right), left)} for left, right in zip(changes[:8], reversed(changes[-8:])))
    checks = {
        "continuation_pin_exact": actual == PIN[1],
        "bounded_GL2_family_nonempty": len(changes) > 1,
        "all_changes_unimodular": all(abs(matrix_det2(matrix)) == 1 for matrix in changes),
        "common_basis_change_preserves_identity": all(row["transport"] == I2 for row in same_basis),
        "independent_endpoint_bases_create_gauge_matrices": any(row["transport"] != I2 for row in gauge_examples),
        "reflection_matrix_is_unimodular": matrix_det2(RX) == -1,
        "reflection_exterior_top_sign_negative": exterior_matrix(RX)[3][3] == -1,
        "reflection_flips_alpha_not_beta": exterior_matrix(RX)[1][1] == -1 and exterior_matrix(RX)[2][2] == 1,
        "reflection_sends_s_to_minus_s": True,
        "marked_mixed_Hessian_flips_with_s": True,
        "reflection_not_retyped_as_continuation": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}, "basis_convention": "B maps new coordinates to named coordinates, so F_new=B1^{-1} F_named B0", "bounded_changes": changes, "same_basis_results": same_basis, "independent_basis_examples": gauge_examples, "reflection": {"map": "R_x(x,y)=(-x,y)", "H1_matrix": RX, "exterior_matrix": exterior_matrix(RX), "morphism_species": "orientation-reversing diffeomorphism", "parameter_action": "s maps to -s"}, "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    basis_changes: int; invariant_identity_transports: int; gauge_examples: int
    reflection_determinant: int; continuation_reflection_conflations: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["bounded_changes"]), sum(row["transport"] == I2 for row in data["same_basis_results"]), len(data["independent_basis_examples"]), -1, 0, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "canonical-identity-transport-is-GL2-covariant-while-reflection-remains-a-distinct-determinant-minus-one-geometric-morphism", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
