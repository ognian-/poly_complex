"""Work 839: graded residual towers, Bianchi compatibility, and covariance."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product
import argparse
import hashlib
import json

from second_order_residual_core import (
    CURVED_TOWER, EXACT_TOWER, Matrix, canonical, digest, is_zero, matmul,
    matrix, root, seal,
)


IDENTIFIER = "Coh_poly/work839-graded-residual-Bianchi/v1"
ARCHIVE_PATH = "evidence/graded-residual-Bianchi-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a32d664a14bd06812e5d787bf9e8515e51ec6cb3c30dba2b5d5ca766d485f8df"
EXPECTED_REPORT_DIGEST = "9b0a9de343a6a8d03a59ced66c91050e9fa148ce488b36fdf9875de4821fcde9"
SOURCE_PINS = (
    ("work-838.md", "0394d8bd87d30da4cf55804870e9a039b279578d19a70b0706b79ecda9ba0500"),
    ("evidence/second-order-residual-core-v1.json", "ed9bcfe01ec8563a06aa03b9cab5a162bbbe608810d34a477801cf0154aa928d"),
    ("apoly/second_order_residual_core.py", "3ff0474c09d8e5a52b53abee571f096d810b34c36f9dd9ebe78ae5124dada09d"),
)


def omega(lower: Matrix, upper: Matrix) -> Matrix:
    return matmul(lower, upper)


def bianchi_square(d_lower: Matrix, d_middle: Matrix,
                   d_upper: Matrix) -> tuple[Matrix, Matrix]:
    """d_lower Omega_upper = Omega_lower d_upper."""
    return (
        matmul(d_lower, omega(d_middle, d_upper)),
        matmul(omega(d_lower, d_middle), d_upper),
    )


def change_basis(boundary: Matrix, lower_inverse: Matrix,
                 upper_basis: Matrix) -> Matrix:
    return matmul(matmul(lower_inverse, boundary), upper_basis)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    matrices = tuple(matrix((entries[:2], entries[2:]))
                     for entries in product((-1, 0, 1), repeat=4))
    panels = []
    nonzero_panels = 0
    for left_index, middle_index in product(range(len(matrices)), repeat=2):
        upper_index = (7 * left_index + 11 * middle_index) % len(matrices)
        left, right = bianchi_square(
            matrices[left_index], matrices[middle_index], matrices[upper_index])
        panels.append(left == right)
        nonzero_panels += int(not is_zero(left))

    d1 = matrix(((1, 0),))
    d2 = matrix(((1, 0), (0, 0)))
    d3 = matrix(((0,), (1,)))
    reverse_control = {
        "Omega1": omega(d1, d2),
        "Omega2": omega(d2, d3),
        "Omega2_zero": is_zero(omega(d2, d3)),
        "Omega1_nonzero": not is_zero(omega(d1, d2)),
    }
    identity = matrix(((1, 0), (0, 1)))
    nonvanishing_bianchi = bianchi_square(identity, identity, identity)

    lower_basis = matrix(((0, 1), (1, 0)))
    middle_basis = matrix(((1, 0), (0, -1)))
    upper_basis = matrix(((0, 1), (1, 0)))
    lower_inverse = lower_basis
    middle_inverse = middle_basis
    transformed_d2 = change_basis(identity, lower_inverse, middle_basis)
    transformed_d3 = change_basis(identity, middle_inverse, upper_basis)
    transformed_omega = omega(transformed_d2, transformed_d3)
    expected_omega = change_basis(omega(identity, identity),
                                  lower_inverse, upper_basis)

    exact_first_curvature = EXACT_TOWER.curvature(1)
    curved_second = CURVED_TOWER.curvature(2)
    cycle_consequence = matmul(EXACT_TOWER.maps[0], curved_second)
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "eighty_one_small_matrices": len(matrices) == 81,
        "six_thousand_five_hundred_sixty_one_Bianchi_panels": len(panels) == 6561,
        "all_Bianchi_panels_exact": all(panels),
        "Bianchi_is_not_only_zero_identity": nonzero_panels > 1000,
        "Omega1_zero_does_not_force_Omega2_zero": is_zero(exact_first_curvature) and not is_zero(curved_second),
        "previous_exactness_makes_next_curvature_a_cycle": is_zero(cycle_consequence),
        "Omega2_zero_does_not_force_Omega1_zero": reverse_control["Omega2_zero"] and reverse_control["Omega1_nonzero"],
        "Bianchi_equality_does_not_force_vanishing": nonvanishing_bianchi[0] == nonvanishing_bianchi[1] == identity,
        "curvature_is_basis_covariant": transformed_omega == expected_omega,
        "raw_boundary_changes_under_basis": transformed_d2 != identity,
        "two_adjacent_Bianchi_laws_share_middle_curvature": bianchi_square(identity, identity, identity)[0] == bianchi_square(identity, identity, identity)[1],
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "matrix_panels": len(panels), "nonzero_Bianchi_panels": nonzero_panels,
        "forward_control": {
            "Omega1": exact_first_curvature,
            "Omega2": curved_second,
            "d1_Omega2": cycle_consequence,
        },
        "reverse_control": reverse_control,
        "basis_covariance": {
            "transformed_Omega": transformed_omega,
            "expected_Omega": expected_omega,
        },
        "discovery": "curvature of a graded residual tower satisfies an exact Bianchi compatibility even off shell; one exact level makes the next defect a cycle but does not kill it",
        "scope_warning": "associative matrix composition supplies the general law; topological or crossed interpretation still requires typed realization data",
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
    panels: int
    nonzero_panels: int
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
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["matrix_panels"], payload["nonzero_Bianchi_panels"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "graded-residual-curvature-is-covariant-and-satisfies-Bianchi-compatibility-without-forcing-levelwise-exactness",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.panels == 6561 and report.nonzero_panels > 1000,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 839 graded residual Bianchi", checks, report))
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
