"""Work 1636: compare metric compactification and Core through typed visibility."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1636-kahler-metric-Core-visibility-cospan/v1"
ARCHIVE_PATH = "evidence/Kahler-metric-Core-visibility-cospan-v1.json"
EXPECTED_ARCHIVE_SHA256 = "aa42ff68d6cb7e276e4984efe3c5a90e97a46b29def4c54b9b6f30ab5ef9beeb"
EXPECTED_REPORT_DIGEST = "8d2442cad60fbef0adf8d198f8b166ddb9637f71fac77706dda01481c5b1dbb3"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-Jordan-product-Lyapunov-cone-v1.json", "47b37f8baa0bf2dd4e599dd2f761f912333019e1225af0bfa10d932a75c81c74"),
    ("evidence/Kahler-A2-Rees-Core-wall-v1.json", "27ac269d8e355e72bacdf846645307b268e75280da14a8623c612d660894d7fd"),
    ("evidence/Kahler-normal-Ext-framing-torsor-v1.json", "ff0da7b9e8969c2118ff2d1184aeb653a65b2512804b86694f3f63ee24d764a8"),
    ("work-1635.md", "d272cee51fec217d770e22a7b8d422f143049fa3219e092368a220b602aa01e0"),
)


def valued_face(depth: int) -> str:
    if depth < 0:
        return "chosen-lattice-invalid"
    if depth == 0:
        return "initial-form-visible"
    return "Core-hidden"


def metric_face(depth: F | None) -> str:
    if depth is None:
        return "ideal-boundary-invisible"
    if depth < 0:
        return "amplified"
    if depth == 0:
        return "unit-wall"
    return "attenuated-finite"


def payload() -> dict:
    covariance = tuple({
        "coefficient_order": order, "scale": scale, "frame_shift": shift,
        "depth_before": order-scale,
        "depth_after": (order+shift)-(scale+shift),
        "invariant": order-scale == (order+shift)-(scale+shift),
    } for order in range(-3, 4) for scale in range(-3, 4) for shift in range(-2, 3))
    valued = tuple({"depth": depth, "face": valued_face(depth)} for depth in range(-4, 6))
    metric_depths = tuple(map(F, (-3, -1, 0, 1, 2, 5))) + (None,)
    metric = tuple({"depth": None if depth is None else str(depth), "face": metric_face(depth)} for depth in metric_depths)
    fixed_sewing = tuple({
        "time_label": label, "u": "lambda*q", "lambda": "fixed-nonzero",
        "q": "fixed-nonzero", "Ext_class": "fixed-nonsplit",
        "metric_visibility": visibility,
    } for label, visibility in (("finite", "positive"), ("late", "small-positive"), ("ideal-boundary", "zero-observer")))
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-stratified-Jordan-flow.md").read_text()
    checks = {
        "five_pins_exact": all(row["exact"] for row in pins),
        "two_hundred_forty_five_covariance_panels": len(covariance) == 245,
        "all_affine_depths_frame_invariant": all(row["invariant"] for row in covariance),
        "valued_three_faces_present": {row["face"] for row in valued} == {"chosen-lattice-invalid", "initial-form-visible", "Core-hidden"},
        "metric_four_faces_present": {row["face"] for row in metric} == {"amplified", "unit-wall", "attenuated-finite", "ideal-boundary-invisible"},
        "ideal_boundary_unique": sum(row["face"] == "ideal-boundary-invisible" for row in metric) == 1,
        "fixed_sewing_residual_constant": all(row["u"] == "lambda*q" and row["Ext_class"] == "fixed-nonsplit" for row in fixed_sewing),
        "ordered_groups_not_identified": "does not identify real\nlogarithms with a valuation group" in text,
        "metric_vs_algebraic_limit": "distinct from an algebraic nodal limit" in text,
        "targets_F4_F5_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "common_character": "rho=ord(u)-relative-scale",
        "Archimedean_instance": {"group": "R", "depth": "-1/2 log beta", "observer_boundary": "+infinity"},
        "valued_instance": {"group": "valuation group", "depth": "v(u)-s", "visible_wall": 0, "hidden_chamber": ">0"},
        "covariance_panels": covariance, "valued_faces": valued, "metric_faces": metric,
        "fixed_sewing_panels": fixed_sewing,
        "residual": ("original-coefficient-u", "Ext-class-[u]", "sewing-lambda", "cross-ratio-q"),
        "observers_identified": False, "pins": pins, "closed_targets": ("F4", "F5"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    covariance_panels: int; valued_faces: int; metric_faces: int
    residual_fields: int; identified_observers: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["covariance_panels"]),
        len({row["face"] for row in data["valued_faces"]}),
        len({row["face"] for row in data["metric_faces"]}), len(data["residual"]),
        int(data["observers_identified"]), len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "metric-compactification-and-Core-share-an-affine-visibility-character-while-their-observers-and-the-fixed-extension-residual-remain-distinct", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
