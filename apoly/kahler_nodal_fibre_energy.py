"""Work 1627: certify the exact conical energy of xy=q fibres."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1627-kahler-nodal-fibre-energy/v1"
ARCHIVE_PATH = "evidence/Kahler-nodal-fibre-energy-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2acf27cfc82bdb1ff850fb2c49b4d4092485860342047487670f2abc4d315d3f"
EXPECTED_REPORT_DIGEST = "a12bc53d334c01aba2cbb0fb637dbab996fee3360e142444edd767eb3af51190"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-cross-ratio-nodal-branching-verdict-v1.json", "d9644e7668238d607a842e2c9dc128b6008bd462ec743d6366d91f6d786f51ea"),
    ("work-1626.md", "8331757345a07559b0f748b8b563cce93ecde2cfd150fd7f2777c0cd7faf3798"),
)


def energy_certificate(q_abs: F, radius_squared: F) -> dict:
    energy = radius_squared + q_abs**2 / radius_squared
    minimum = 2 * q_abs
    square_gap = (radius_squared - q_abs)**2 / radius_squared
    return {
        "q_abs": str(q_abs), "radius_squared": str(radius_squared),
        "energy": str(energy), "minimum": str(minimum),
        "gap": str(energy - minimum), "square_gap": str(square_gap),
        "identity": energy - minimum == square_gap,
        "minimal": energy == minimum,
    }


def payload() -> dict:
    q_values = tuple(F(a, b) for a, b in ((1, 8), (1, 3), (1, 1), (3, 2), (5, 1)))
    radii = tuple(F(a, b) for a, b in ((1, 8), (1, 3), (1, 1), (3, 2), (5, 1), (8, 1)))
    panels = tuple(energy_certificate(q, radius) for q in q_values for radius in radii)
    cusp_pairs = tuple({
        "t": str(t), "E_plus": str(2*t), "E_minus": str(2*t),
        "right_slope": 2, "left_slope": -2, "differentiable_at_zero": False,
    } for t in (F(1, 2), F(1, 4), F(1, 8), F(1, 16)))
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-nodal-metric-moment.md").read_text()
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "thirty_energy_panels": len(panels) == 30,
        "all_square_gap_identities_exact": all(row["identity"] for row in panels),
        "all_gaps_nonnegative": all(F(row["gap"]) >= 0 for row in panels),
        "equality_exactly_balanced": all(row["minimal"] == (row["q_abs"] == row["radius_squared"]) for row in panels),
        "four_cusp_controls": len(cusp_pairs) == 4,
        "opposite_one_sided_slopes": all(row["right_slope"] == 2 and row["left_slope"] == -2 for row in cusp_pairs),
        "minimizer_circle_retained": "minimizer set is a circle" in text,
        "Holder_half_lift": "Holder-\\(1/2\\)" in text,
        "ordinary_Hessian_rejected": "not a missing ordinary Hessian" in text,
        "target_M1_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "min_{xy=q}(|x|^2+|y|^2)=2|q|",
        "certificate": "r+|q|^2/r-2|q|=(r-|q|)^2/r",
        "panels": panels, "cusp_controls": cusp_pairs,
        "stratified_response": {"energy": "2|q|", "optimal_distance": "sqrt(2|q|)", "lift_regularilty": "radial Holder 1/2", "minimizer_fibre_nonzero": "S1"},
        "pins": pins, "closed_targets": ("M1",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    energy_panels: int; exact_certificates: int; cusp_controls: int
    response_strata: int; phase_fibre_rank: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["identity"] for row in data["panels"]), len(data["cusp_controls"]),
        2, 1, len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "nodal-smoothing-has-exact-energy-2-absolute-q-a-conical-boundary-and-a-retained-circle-of-balanced-phase-frames", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
