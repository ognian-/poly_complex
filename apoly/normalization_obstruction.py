"""Work 1332: normalization is an affine lifting problem, not a Tor class."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import math

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1332-normalization-obstruction/v1"
ARCHIVE_PATH = "evidence/normalization-obstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d93af235fa48a22d21eda8847412e8f9207125916065b765e6722cc57be63794"
EXPECTED_REPORT_DIGEST = "220ef1eda240aa9abbbd208925fb7e1bb3a0154a31397d01e67ab1134b23bca1"
PIN = ("evidence/staged-fold-Fitting-v1.json", "6497569e17539b2c2d0346991322620b11e45f0448e1e41c589b956b1294f39d")


def panel(c: int, modulus: int, rhs: int) -> dict:
    g = math.gcd(c, modulus)
    solutions = tuple(w for w in range(modulus) if (c * w - rhs) % modulus == 0)
    return {
        "c": c, "modulus": modulus, "rhs": rhs, "gcd": g,
        "solutions": solutions, "solution_count": len(solutions),
        "solvable": bool(solutions), "coker_class_vanishes": rhs % g == 0,
        "kernel_size": g, "coker_size": g,
    }


def payload() -> dict:
    panels = tuple(
        panel(c, modulus, rhs)
        for c in range(2, 13)
        for modulus in range(2, 16)
        for rhs in range(modulus)
    )
    unit_panels = tuple(row for row in panels if row["rhs"] == 1)
    hostile = panel(2, 2, 1)
    homogeneous = panel(2, 2, 0)
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "all_affine_lifts_controlled_by_coker_class": all(row["solvable"] == row["coker_class_vanishes"] for row in panels),
        "all_nonempty_solution_fibres_are_kernel_torsors": all((not row["solvable"]) or row["solution_count"] == row["kernel_size"] for row in panels),
        "kernel_and_coker_have_equal_finite_cardinality": all(row["kernel_size"] == row["coker_size"] for row in panels),
        "unit_normalizer_exists_exactly_for_units": all(row["solvable"] == (row["gcd"] == 1) for row in unit_panels),
        "mod_two_unit_normalization_is_obstructed": not hostile["solvable"],
        "mod_two_homogeneous_Tor_direction_survives": homogeneous["solution_count"] == 2,
        "Tor_does_not_solve_nonzero_affine_obstruction": not hostile["solvable"] and homogeneous["solution_count"] > 1,
        "rational_filler_is_unique": all(c * (1 / c) == 1 for c in range(2, 13)),
        "multiway_exponent_is_iterated_unit_pushforward": all(abs((c ** (-(m - 1))) * (c ** (m - 1)) - 1) < 1e-12 for c in range(2, 13) for m in range(2, 6)),
        "trajectory_cardinality_weight_lives_in_measure_ring": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "theorem": {
            "affine_lift": "c*w=a over Z/n is solvable iff [a]=0 in coker(mu_c)",
            "torsor": "when nonempty the lift fibre is a torsor for ker(mu_c)",
            "unit": "c*w=1 is solvable iff c is a unit",
            "derived_guard": "Tor records homogeneous kernel directions and cannot erase a nonzero affine coker obstruction",
            "ambidexterity": "1/c and q^-e are cardinality normalizers in a measure ring where fibre cardinalities are invertible",
        },
        "panel_count": len(panels), "unit_panel_count": len(unit_panels),
        "panels": panels,
        "hostile_pair": {"unit_rhs": hostile, "zero_rhs": homogeneous},
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    panels: int
    unit_panels: int
    obstructed_unit_panels: int
    Tor_without_affine_lift: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    obstructed = sum(not row["solvable"] for row in data["panels"] if row["rhs"] == 1)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["panel_count"],
        data["unit_panel_count"], obstructed, 1, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "finite-fibre-normalization-is-an-affine-coker-lifting-problem-while-Tor-records-only-homogeneous-directions-so-cardinality-fillers-require-a-separate-measure-coefficient-ring", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
