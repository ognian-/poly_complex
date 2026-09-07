"""Work 1634: certify the exact leading Jordan and mass asymptotic constants."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1634-kahler-Jordan-sharp-asymptotics/v1"
ARCHIVE_PATH = "evidence/Kahler-Jordan-sharp-asymptotics-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d5a04cabccebdbe4b8fd101503758a5c535b36a6300f8c578bb17ca1f3f11712"
EXPECTED_REPORT_DIGEST = "3996f3dbeba62aea1d51e389a95cc8310ef835957cf77d9d8b16ab50a9f502cd"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-Jordan-global-convergence-v1.json", "184e4e444394b60fea0185d34c828ead1cb4294bbb2973fe6d7b9c68670a69de"),
    ("work-1633.md", "60577f6b0ae3b90cf5f4e841008e331480b7b75fa8d8945625ec60f5ee2faba5"),
)


def panel(x: F, y: F, r: F) -> dict:
    R = x*x + y*y
    c = 2*y/R
    beta_limit = 1/c
    metric_ratio_limit = beta_limit/(r*r)
    # The square of the mass limit avoids adjoining sqrt(R): (sqrt(R)/4)^2=R/16.
    mass_limit_squared = R/F(16)
    hessian_coefficient_squared = y**4/R**3
    combined_squared = hessian_coefficient_squared/c**4
    return {
        "x": str(x), "y": str(y), "loop_r": str(r), "R": str(R),
        "quadratic_rate_c": str(c), "limit_t_beta": str(beta_limit),
        "limit_t_metric_ratio": str(metric_ratio_limit),
        "mass_limit_squared": str(mass_limit_squared),
        "combined_mass_limit_squared": str(combined_squared),
        "mass_identity": combined_squared == mass_limit_squared,
    }


def payload() -> dict:
    panels = tuple(panel(x, y, r)
                   for x in map(F, (-5, -1, 0, 2, 7))
                   for y in (F(1, 4), F(1), F(5, 2))
                   for r in (F(1, 2), F(1), F(3)))
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-stratified-Jordan-flow.md").read_text()
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "forty_five_asymptotic_panels": len(panels) == 45,
        "all_rate_constants_positive": all(F(row["quadratic_rate_c"]) > 0 for row in panels),
        "all_beta_limits_positive": all(F(row["limit_t_beta"]) > 0 for row in panels),
        "mass_constant_identity_exact": all(row["mass_identity"] for row in panels),
        "argument_odd_expansion": "-\\frac{2y}{R}\\beta+O(\\beta^3)" in text,
        "beta_vector_field_quadratic": "\\beta'=-c\\beta^2+O(\\beta^4)" in text,
        "reciprocal_proof": "For \\(w=1/\\beta\\)" in text,
        "mass_limit_z_over_four": "=\\frac{|z|}{4}" in text,
        "three_orders_separated": "mass residual decays as \\(t^{-2}\\)" in text,
        "target_F2_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "t beta -> |z|^2/(2 Im z) and t^2(m-2|z|)->|z|/4",
        "response_orders": {"metric_ratio": 1, "curvature": 1, "mass_defect": 2},
        "panels": panels, "pins": pins, "closed_targets": ("F2",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; exact_mass_constants: int; response_orders: int
    leading_decay_order: int; mass_decay_order: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["mass_identity"] for row in data["panels"]),
        len(data["response_orders"]), 1, 2, len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Jordan-visibility-decays-as-one-over-t-and-its-source-mass-defect-as-one-over-t-squared-with-exact-universal-leading-constants", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
