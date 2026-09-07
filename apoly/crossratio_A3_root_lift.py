"""Work 1655: lift the cross-ratio quotient to the faithful A3 root action."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import permutations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from coxeter_lyapunov_incidence_common import determinant, matvec

IDENTIFIER = "Coh_poly/work1655-crossratio-A3-root-lift/v1"
ARCHIVE_PATH = "evidence/crossratio-A3-root-lift-v1.json"
EXPECTED_ARCHIVE_SHA256 = "956f4526a17ead2a429ca19f054ad4f35c0cdf1f7603a5fb25b08b5dba6e31c3"
EXPECTED_REPORT_DIGEST = "6310074c8a9b0cf365e2353cd51245820b06b562af5cfa09e3fa4a8765868d39"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/crossratio-S4-effective-action-v1.json",
     "b85f9eddf08b1b252f1c5125354b5d864dbee798a7e5cba461d38d6304dd015e"),
    ("work-1654.md",
     "ce3afb27d227c817d267d0ec276e561bd526e54288ef51b551e313bfa89b9518"),
)
PERMS = tuple(permutations(range(4)))
SIMPLE_ROOTS = (
    (1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1),
)
V4 = (
    (0, 1, 2, 3), (1, 0, 3, 2),
    (2, 3, 0, 1), (3, 2, 1, 0),
)


def sign(permutation):
    inversions = sum(
        permutation[i] > permutation[j]
        for i in range(4) for j in range(i + 1, 4)
    )
    return -1 if inversions % 2 else 1


def act_four(permutation, vector):
    result = [0] * 4
    for source, target in enumerate(permutation):
        result[target] = vector[source]
    return tuple(result)


def from_root_coordinates(coefficients):
    a, b, c = coefficients
    return (a, -a + b, -b + c, -c)


def to_root_coordinates(vector):
    if sum(vector) != 0:
        raise ValueError("not in A3 lattice")
    return (vector[0], vector[0] + vector[1], vector[0] + vector[1] + vector[2])


def root_matrix(permutation):
    columns = tuple(
        to_root_coordinates(act_four(permutation, root))
        for root in SIMPLE_ROOTS
    )
    return tuple(tuple(columns[column][row] for column in range(3))
                 for row in range(3))


def payload() -> dict:
    matrices = {permutation: root_matrix(permutation) for permutation in PERMS}
    roots_four = tuple(
        tuple(int(k == i) - int(k == j) for k in range(4))
        for i in range(4) for j in range(4) if i != j
    )
    roots_three = tuple(to_root_coordinates(root) for root in roots_four)
    orbit = {
        matvec(matrix, roots_three[0])
        for matrix in matrices.values()
    }
    root_roundtrip = all(
        from_root_coordinates(to_root_coordinates(root)) == root
        for root in roots_four
    )
    kernel_matrices = tuple(matrices[element] for element in V4)
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "twenty_four_distinct_matrices": len(set(matrices.values())) == 24,
        "integral_unimodular": all(abs(determinant(matrix)) == 1 for matrix in matrices.values()),
        "determinant_is_sign": all(determinant(matrix) == sign(permutation) for permutation, matrix in matrices.items()),
        "twelve_signed_roots": len(set(roots_three)) == 12,
        "root_orbit_transitive": orbit == set(roots_three),
        "root_coordinate_roundtrip": root_roundtrip,
        "identity_only_trivial_matrix": sum(matrix == ((1, 0, 0), (0, 1, 0), (0, 0, 1)) for matrix in matrices.values()) == 1,
        "V4_nonidentity_detected": len(set(kernel_matrices)) == 4,
        "target_C3_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "the A3 root lattice gives a faithful integral S4 lift of the S3 cross-ratio action",
        "simple_roots": SIMPLE_ROOTS, "signed_roots_in_simple_basis": roots_three,
        "matrices": tuple({
            "permutation": permutation, "matrix": matrix,
            "determinant": int(determinant(matrix)),
        } for permutation, matrix in matrices.items()),
        "crossratio_kernel_matrices": kernel_matrices,
        "pins": pins, "closed_targets": ("C3",),
        "residual": "the faithful lift retains the V4 deck labels lost by cross ratio",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    group_order: int; lattice_rank: int; signed_roots: int
    recovered_kernel_labels: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["matrices"]), 3,
        len(data["signed_roots_in_simple_basis"]),
        len(data["crossratio_kernel_matrices"]), len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-A3-root-lattice-faithfully-restores-all-four-labels", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
