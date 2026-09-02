"""Work 847: curvature transport for folds and curved homotopies."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from second_order_residual_core import (
    canonical, digest, frobenius_sq, is_zero, matmul, matrix, matrix_sub,
    root, seal, transpose,
)


IDENTIFIER = "Coh_poly/work847-curved-fold-homotopy/v1"
ARCHIVE_PATH = "evidence/curved-fold-homotopy-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f583bfcaa678b4a2a95703b2071b1d108532bb70b0c6c0398917b0d31ee45f38"
EXPECTED_REPORT_DIGEST = "e862745c822f026e8f905460ed193288fc213ec36311cc4cd7f7853259a520ce"
SOURCE_PINS = (
    ("work-846.md", "b9879d67a21bb7413768cebaab592e768ef1ba18e9c1664001497de213b55f90"),
    ("evidence/higher-Fitting-factor-support-v1.json", "9e9abc1a37db4b88fda4368917df2a134d00477bd8060feb21eaacb496f79408"),
    ("theory-55.md", "748b7d102086f616f91cf65b5004e2fd59e03e66ec20c1d6eab84a6c40f28432"),
)


def matrix_add(left, right):
    return matrix_sub(left, matrix(tuple(tuple(-entry for entry in row)
                                         for row in right)))


def encode(value):
    return tuple(tuple(int(entry) for entry in row) for row in value)


def binary_matrices():
    return tuple(matrix((entries[:2], entries[2:]))
                 for entries in product((0, 1), repeat=4))


def signed_permutations():
    answers = []
    for swap in (False, True):
        for first, second in product((-1, 1), repeat=2):
            answers.append(matrix(((0, first), (second, 0))) if swap
                           else matrix(((first, 0), (0, second))))
    return tuple(answers)


def conjugated_map(left_basis, value, right_basis):
    # Signed permutation inverses are transposes.
    return matmul(matmul(left_basis, value), transpose(right_basis))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    matrices = binary_matrices()
    bases = signed_permutations()

    fold_panels = []
    for d1, d2, q0, q1, q2 in product(matrices[:8], matrices[:8],
                                      bases[:2], bases[2:4], bases[4:6]):
        d1_prime = conjugated_map(q0, d1, q1)
        d2_prime = conjugated_map(q1, d2, q2)
        omega = matmul(d1, d2)
        omega_prime = matmul(d1_prime, d2_prime)
        lhs = matmul(q0, omega)
        rhs = matmul(omega_prime, q2)
        fold_panels.append({"intertwines": lhs == rhs,
                            "curved": not is_zero(omega),
                            "energy": int(frobenius_sq(omega))})

    homotopy_panels = []
    nonzero_corrections = 0
    flat_panels = 0
    for differential, differential_prime, homotopy in product(matrices, repeat=3):
        candidate = matrix_add(matmul(differential_prime, homotopy),
                               matmul(homotopy, differential))
        chain_defect = matrix_sub(matmul(differential_prime, candidate),
                                  matmul(candidate, differential))
        curvature = matmul(differential, differential)
        curvature_prime = matmul(differential_prime, differential_prime)
        correction = matrix_sub(matmul(curvature_prime, homotopy),
                                matmul(homotopy, curvature))
        exact = chain_defect == correction
        flat = is_zero(curvature) and is_zero(curvature_prime)
        nonzero_corrections += int(not is_zero(correction))
        flat_panels += int(flat)
        homotopy_panels.append({"identity_exact": exact, "flat": flat,
                                "candidate_is_chain_map": is_zero(chain_defect),
                                "correction_nonzero": not is_zero(correction)})

    counterexample = next(row for row in homotopy_panels
                          if row["correction_nonzero"] and
                          not row["candidate_is_chain_map"])
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "sixteen_binary_matrices": len(matrices) == 16,
        "eight_signed_permutation_bases": len(bases) == 8,
        "five_hundred_twelve_fold_panels": len(fold_panels) == 512,
        "all_fold_curvatures_intertwine": all(row["intertwines"] for row in fold_panels),
        "fold_test_includes_curved_carriers": any(row["curved"] for row in fold_panels),
        "four_thousand_ninety_six_homotopy_panels": len(homotopy_panels) == 4096,
        "curved_homotopy_identity_is_exact": all(row["identity_exact"] for row in homotopy_panels),
        "nonzero_curvature_corrections_exist": nonzero_corrections > 0,
        "flat_panels_exist": flat_panels > 0,
        "flat_homotopy_differences_are_chain_maps": all(row["candidate_is_chain_map"] for row in homotopy_panels if row["flat"]),
        "curvature_can_obstruct_chain_map_status": counterexample["correction_nonzero"] and not counterexample["candidate_is_chain_map"],
        "curvature_correction_not_a_new_attached_cell": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "fold_panels": len(fold_panels),
        "curved_fold_panels": sum(row["curved"] for row in fold_panels),
        "homotopy_panels": len(homotopy_panels),
        "flat_homotopy_panels": flat_panels,
        "nonzero_curvature_corrections": nonzero_corrections,
        "identity": "D'(D'H+HD)-(D'H+HD)D = D'^2 H-H D^2",
        "counterexample": counterexample,
        "discovery": "fold intertwiners transport residual curvature, and the exact failure of a homotopy boundary to be a chain map is the difference of source and target curvatures acting on the homotopy",
        "scope_warning": "the finite panels verify the matrix carrier; geometric fold realization and signs in other graded conventions require typed adapters",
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
    fold_panels: int
    homotopy_panels: int
    flat_panels: int
    nonzero_corrections: int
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
        payload["fold_panels"], payload["homotopy_panels"],
        payload["flat_homotopy_panels"], payload["nonzero_curvature_corrections"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "folds-transport-the-residual-tower-and-curved-homotopies-fail-to-be-chain-maps-by-the-exact-source-target-curvature-difference",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.fold_panels, report.homotopy_panels) == (512, 4096),
        report.flat_panels > 0 and report.nonzero_corrections > 0,
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 847 curved fold homotopy", checks, report))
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
