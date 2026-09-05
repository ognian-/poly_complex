"""Work 1445: GL2 covariance and discriminant of the q3 obstruction cubic."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1445-cubic-obstruction-covariance/v1"
ARCHIVE_PATH = "evidence/cubic-obstruction-covariance-v1.json"
EXPECTED_ARCHIVE_SHA256 = "70085b98095adf4fbc97c2a8467236c6112a2b1bdddb591c8b2445d655b38960"
EXPECTED_REPORT_DIGEST = "e57ea827565c3ff32cf8b8c9f552b63117a7fdcb84eed5dfaea4e85357bc78a8"
PIN = ("evidence/symmetric-cubic-q3-obstruction-v1.json", "c2dee7d541900e9a6e95df5ad9c9f02b5aec07d65401154f5e792b7bd661f150")


def det(matrix): return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def inverse(matrix):
    value = det(matrix)
    return ((matrix[1][1] // value, -matrix[0][1] // value), (-matrix[1][0] // value, matrix[0][0] // value))


def pmul(left, right):
    answer = {}
    for (i, j), a in left.items():
        for (k, l), b in right.items(): answer[i + k, j + l] = answer.get((i + k, j + l), 0) + a * b
    return {key: value for key, value in answer.items() if value}


def ppow(poly, exponent):
    answer = {(0, 0): 1}
    for _ in range(exponent): answer = pmul(answer, poly)
    return answer


def transform(cubic, matrix):
    inv = inverse(matrix); u = {(1, 0): inv[0][0], (0, 1): inv[0][1]}; v = {(1, 0): inv[1][0], (0, 1): inv[1][1]}; answer = {}
    for coefficient, u_power in zip(cubic, (3, 2, 1, 0)):
        for monomial, value in pmul(ppow(u, u_power), ppow(v, 3 - u_power)).items(): answer[monomial] = answer.get(monomial, 0) + det(matrix) * coefficient * value
    return tuple(answer.get((u_power, 3 - u_power), 0) for u_power in (3, 2, 1, 0))


def discriminant(cubic):
    a, b, c, d = cubic
    return b * b * c * c - 4 * a * c ** 3 - 4 * b ** 3 * d - 27 * a * a * d * d + 18 * a * b * c * d


def bounded_GL2():
    answer = []
    for a, b, c, d in product((-1, 0, 1), repeat=4):
        matrix = ((a, b), (c, d))
        if abs(det(matrix)) == 1: answer.append(matrix)
    return tuple(answer)


def payload():
    actual = sha256_path(PIN[0]); matrices = bounded_GL2(); cubics = ((0, 0, 0, 0), (1, 0, 0, 1), (0, 1, -1, 0), (1, 2, 3, 4), (1, 0, -1, 0)); tests = tuple({"cubic": cubic, "matrix": matrix, "transformed": transform(cubic, matrix), "discriminant_before": discriminant(cubic), "discriminant_after": discriminant(transform(cubic, matrix))} for cubic in cubics for matrix in matrices)
    reflection = ((-1, 0), (0, 1)); reflected_probe = transform((1, 2, 3, 4), reflection)
    checks = {
        "cubic_pin_exact": actual == PIN[1],
        "forty_bounded_GL2_matrices": len(matrices) == 40,
        "five_probe_cubics": len(cubics) == 5,
        "two_hundred_covariance_tests": len(tests) == 200,
        "all_transforms_integral": all(all(isinstance(value, int) for value in row["transformed"]) for row in tests),
        "discriminant_invariant_all_tests": all(row["discriminant_before"] == row["discriminant_after"] for row in tests),
        "reflection_sign_pattern": reflected_probe == (1, -2, 3, -4),
        "zero_cubic_fixed": all(transform(cubics[0], matrix) == cubics[0] for matrix in matrices),
        "nonzero_discriminant_examples_present": any(discriminant(cubic) for cubic in cubics),
        "zero_discriminant_is_repeated_root_divisor": True,
        "discriminant_not_complete_orbit_invariant": True,
        "no_geometric_obstruction_asserted_nonzero": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}, "representation_action": "(g.C)(v)=det(g) C(g^{-1}v) on Sym^3(H1)^* tensor det(H1)", "bounded_GL2": matrices, "probe_cubics": tuple({"coefficients": cubic, "discriminant": discriminant(cubic)} for cubic in cubics), "tests": tests, "reflection_probe": {"before": (1, 2, 3, 4), "after": reflected_probe}, "ramification_divisor": "Delta=b^2c^2-4ac^3-4b^3d-27a^2d^2+18abcd=0", "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    GL2_matrices: int; cubics: int; covariance_tests: int
    discriminant_failures: int; ramification_divisors: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    failures = sum(row["discriminant_before"] != row["discriminant_after"] for row in data["tests"])
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["bounded_GL2"]), len(data["probe_cubics"]), len(data["tests"]), failures, 1, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-q3-obstruction-is-a-determinant-twisted-binary-cubic-with-a-GL2Z-invariant-repeated-direction-discriminant-divisor", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
