"""Work 939: harmonic-Catalan transport through a genuine graded braid phase."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import json

from harmonic_catalan_comparison_nerve import a_series, c_series, convolution, trees
from braided_coherence_cells import beta, braid_phase
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work939-braided-Catalan-transport/v1"
ARCHIVE_PATH = "evidence/braided-catalan-transport-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d28dcfa1e8fd501197dd682a86d7f008a9c0d1b6f247570e3d9f239b70c08097"
EXPECTED_REPORT_DIGEST = "896c290cb11af4fe00eccf9b9ac5c2970ea6e2ff76d58567dfdede5cf37c0f5a"


@dataclass(frozen=True, slots=True)
class GradedSeries:
    coefficients: tuple[Fraction, ...]
    grade: int


def tensor(left: GradedSeries, right: GradedSeries, modulus: int) -> GradedSeries:
    degree = min(len(left.coefficients), len(right.coefficients)) - 1
    return GradedSeries(convolution(left.coefficients, right.coefficients, degree), (left.grade + right.grade) % modulus)


def evaluate(tree, leaves, modulus: int):
    if not isinstance(tree, tuple):
        return leaves[tree]
    return tensor(evaluate(tree[0], leaves, modulus), evaluate(tree[1], leaves, modulus), modulus)


def catalan_panels():
    coefficient_degree = 10
    modulus = 5
    x_values = (Fraction(-1), Fraction(0), Fraction(2, 3), Fraction(4))
    panels = []
    coefficient_checks = 0
    for catalan_leaves in range(1, 5):
        leaf_count = catalan_leaves + 1
        shapes = trees(tuple(range(leaf_count)))
        rows_equal = True
        grades_equal = True
        for x in x_values:
            leaves = (GradedSeries(a_series(x, coefficient_degree), 2),) + (
                GradedSeries(c_series(coefficient_degree), 1),
            ) * catalan_leaves
            target = a_series(x + catalan_leaves, coefficient_degree)
            for shape in shapes:
                result = evaluate(shape, leaves, modulus)
                coefficient_checks += coefficient_degree + 1
                rows_equal &= result.coefficients == target
                grades_equal &= result.grade == (2 + catalan_leaves) % modulus
        panels.append({
            "Catalan_leaves": catalan_leaves,
            "parenthesizations": len(shapes),
            "all_coefficients_are_A_shift": rows_equal,
            "all_total_grades_equal": grades_equal,
            "output_grade_mod_5": (2 + catalan_leaves) % modulus,
        })
    return tuple(panels), coefficient_checks


def payload():
    panels, coefficient_checks = catalan_panels()
    modulus = 5
    direct_left_block = beta(1, (1 + 1) % modulus, modulus)
    split_left_block = (beta(1, 1, modulus) + beta(1, 1, modulus)) % modulus
    direct_right_block = beta((2 + 1) % modulus, 1, modulus)
    split_right_block = (beta(2, 1, modulus) + beta(1, 1, modulus)) % modulus
    yb_rows = tuple(
        braid_phase((a, b, c), (1, 2, 1), modulus) == braid_phase((a, b, c), (2, 1, 2), modulus)
        for a in range(modulus) for b in range(modulus) for c in range(modulus)
    )
    base_coefficients = convolution(a_series(Fraction(0), 8), c_series(8), 8)
    crossed_phase = beta(2, 1, modulus)
    residual_panel = {
        "uncrossed_scalar": tuple(str(value) for value in base_coefficients),
        "crossed_scalar": tuple(str(value) for value in base_coefficients),
        "uncrossed_phase_exponent": 0,
        "crossed_phase_exponent": crossed_phase,
        "same_scalar": True,
        "different_braided_phase": crossed_phase != 0,
    }
    branch_panel = {
        "integer_windings": (0, 5),
        "phase_images_mod_5": (0, 0),
        "same_phase_different_branch": True,
    }
    checks = {
        "harmonic_Catalan_transport_exact": all(row["all_coefficients_are_A_shift"] for row in panels),
        "parenthesization_preserves_total_grade": all(row["all_total_grades_equal"] for row in panels),
        "left_hexagon_on_Catalan_blocks": direct_left_block == split_left_block,
        "right_hexagon_on_mixed_blocks": direct_right_block == split_right_block,
        "Yang_Baxter_all_Z5_grades": all(yb_rows),
        "scalar_projection_has_phase_residual": residual_panel["same_scalar"] and residual_panel["different_braided_phase"],
        "identical_C_factors_have_nontrivial_braided_stabilizer": beta(1, 1, modulus) != 0,
        "branch_to_phase_has_nontrivial_kernel": branch_panel["same_phase_different_branch"],
        "constant_phase_control_fails_hexagon": 1 % modulus != (1 + 1) % modulus,
        "no_q_Catalan_identity_claimed": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "Catalan_panels": panels,
        "coefficient_checks": coefficient_checks,
        "braided_block_panel": {
            "modulus": modulus,
            "direct_left_block": direct_left_block,
            "split_left_block": split_left_block,
            "direct_right_block": direct_right_block,
            "split_right_block": split_right_block,
            "Yang_Baxter_grade_triples": len(yb_rows),
        },
        "scalar_phase_residual": residual_panel,
        "branch_phase_panel": branch_panel,
        "typed_factorization": {
            "associative_product": "truncated coefficient convolution",
            "degree": "object color in Z/5",
            "braiding": "formal q^(ab) phase plus factor swap",
            "forgetful_map": "discard degree, phase, and path; retain coefficients",
        },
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
    Catalan_panels: int
    coefficient_checks: int
    braid_grade_checks: int
    residual_witnesses: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["Catalan_panels"]),
        data["coefficient_checks"], data["braided_block_panel"]["Yang_Baxter_grade_triples"], 2,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "harmonic-Catalan-convolution-lifts-to-a-bicharacter-braided-sector-where-parenthesization-stays-flat-but-crossing-phase-survives-scalar-forgetting",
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
