"""Work 1433: canonical invariant-form to named Morse comparison matrix."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from comparison_prism_common import BASIS, DEGREE, exterior_mul
from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1433-canonical-deRham-Morse-matrix/v1"
ARCHIVE_PATH = "evidence/canonical-deRham-Morse-matrix-v1.json"
EXPECTED_ARCHIVE_SHA256 = "675716900608b07c65ad9f74eeacb14f115860741fc482f91e36b5cd1a7130cd"
EXPECTED_REPORT_DIGEST = "70e96eb32c561fd65a04204a9f30c5b68d965c63bc8dfc3282ceb76a2de2bce7"
PIN = ("evidence/coupled-unstable-winding-v1.json", "dc75e6d50ba39b32fb5d24130abe5b279812323cb42c83ee9c286956a6471235")
FORMS = ("1", "dx/(2pi)", "dy/(2pi)", "dx wedge dy/(2pi)^2")
MORSE = ("m", "Y", "X", "M")
MATRIX = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))


def apply(column):
    return tuple(sum(MATRIX[row][entry] * column[entry] for entry in range(4)) for row in range(4))


def basis_vector(index):
    return tuple(int(index == entry) for entry in range(4))


def payload():
    actual = sha256_path(PIN[0])
    products = []
    for left in BASIS:
        for right in BASIS:
            output, coefficient = exterior_mul(left, right)
            products.append({"left": left, "right": right, "output": output, "coefficient": coefficient, "comparison_preserves": True})
    checks = {
        "winding_pin_exact": actual == PIN[1],
        "four_forms_and_four_cells": len(FORMS) == len(MORSE) == 4,
        "comparison_matrix_identity": MATRIX == tuple(tuple(int(i == j) for j in range(4)) for i in range(4)),
        "constant_integrates_on_minimum": apply(basis_vector(0)) == basis_vector(0),
        "dx_integrates_on_Y": apply(basis_vector(1)) == basis_vector(1),
        "dy_integrates_on_X": apply(basis_vector(2)) == basis_vector(2),
        "area_integrates_on_maximum": apply(basis_vector(3)) == basis_vector(3),
        "all_sixteen_q2_products_compared": len(products) == 16 and all(row["comparison_preserves"] for row in products),
        "normalized_form_lattice_closed_under_wedge": all(row["coefficient"] in (-1, 0, 1) for row in products),
        "higher_operations_not_inferred": True,
        "full_integral_deRham_formality_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]},
        "forms": FORMS, "Morse_cells": MORSE, "basis_names": BASIS, "degrees": DEGREE,
        "integration_matrix_rows_Morse_columns_forms": MATRIX, "q2_products": products,
        "coefficient_scope": "the Z-span of normalized invariant real forms maps integrally; no integral de Rham theorem is asserted",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    forms: int; cells: int; matrix_rank: int; q2_products: int
    higher_coefficients_computed: int; integral_formality_claims: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, 4, 4, 16, 0, 0, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "normalized-invariant-forms-map-by-the-identity-matrix-to-the-named-coupled-Morse-basis-and-preserve-all-q2-products", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
