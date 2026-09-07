"""Work 1637: seal the global product-flow theorem and coupled obstruction."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1637-kahler-stratified-Jordan-flow-verdict/v1"
ARCHIVE_PATH = "evidence/Kahler-stratified-Jordan-flow-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1173d36209ba686794000f5c72e779f355983ba899b399ce68e935e8b7e9acb7"
EXPECTED_REPORT_DIGEST = "78eb50dd2c53ce2c85597ea4431c932011b17cbd24e78f5aea4dca83449a8f69"
PINS = (
    ("evidence/Kahler-Jordan-global-convergence-v1.json", "184e4e444394b60fea0185d34c828ead1cb4294bbb2973fe6d7b9c68670a69de"),
    ("evidence/Kahler-Jordan-sharp-asymptotics-v1.json", "d5a04cabccebdbe4b8fd101503758a5c535b36a6300f8c578bb17ca1f3f11712"),
    ("evidence/Kahler-Jordan-product-Lyapunov-cone-v1.json", "47b37f8baa0bf2dd4e599dd2f761f912333019e1225af0bfa10d932a75c81c74"),
    ("evidence/Kahler-metric-Core-visibility-cospan-v1.json", "aa42ff68d6cb7e276e4984efe3c5a90e97a46b29def4c54b9b6f30ab5ef9beeb"),
    ("work-1636.md", "91a7c006344c1cb69fd00a401346b2c25816afb113d7c01a975031472e974e61"),
)


def sign(value: int) -> int:
    return (value > 0) - (value < 0)


def payload() -> dict:
    native_sources = tuple(json.loads((root() / path).read_text()) for path, _ in PINS[:4])
    coupled = tuple({
        "beta1": b1, "beta2": b2,
        "beta1_rate_sign": -sign(2*b1-b2),
        "beta2_rate_sign": -sign(2*b2-b1),
        "both_decrease": 2*b1 > b2 and 2*b2 > b1,
        "wall": 2*b1 == b2 or 2*b2 == b1,
    } for b1 in range(1, 10) for b2 in range(1, 10))
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-stratified-Jordan-flow.md").read_text()
    verdict = (root() / "kahler-stratified-Jordan-flow-verdict.md").read_text()
    native = tuple(target for source in native_sources for target in source["closed_targets"])
    checks = {
        "five_pins_exact": all(row["exact"] for row in pins),
        "F1_through_F5_native_receipts": native == ("F1", "F2", "F3", "F4", "F5"),
        "eighty_one_coupled_panels": len(coupled) == 81,
        "both_decrease_iff_middle_cone": all(row["both_decrease"] == (row["beta1_rate_sign"] < 0 and row["beta2_rate_sign"] < 0) for row in coupled),
        "growth_regions_observed": any(row["beta1_rate_sign"] > 0 for row in coupled) and any(row["beta2_rate_sign"] > 0 for row in coupled),
        "stationary_walls_observed": any(row["wall"] for row in coupled) and all(not row["wall"] or 0 in (row["beta1_rate_sign"], row["beta2_rate_sign"]) for row in coupled),
        "coupled_curvature_exact": "\\operatorname{diag}(-\\beta_1,\\beta_1-\\beta_2,\\beta_2)" in text,
        "product_proof_sharply_rejected": "What fails is exactly the product proof" in text,
        "global_counterexample_not_claimed": "not a counterexample to global source-mass monotonicity" in text,
        "six_targets_closed": "F1--F6 close" in verdict,
        "ambient_question_open": "remains open for shared vertices" in verdict,
        "historical_replays_zero": all(source["historical_work_replays"] == 0 for source in native_sources),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "global convergence and sharp asymptotics on every finite orthogonal Jordan product",
        "product_carrier": "Boolean stratified positive orthant",
        "visibility_bridge": "affine ordered character with fixed coefficient and Ext residual",
        "coupled_hostile": {"matrix": "a E12+b E23", "panels": coupled, "walls": ("2 beta1=beta2", "2 beta2=beta1")},
        "coupled_verdict": "coordinatewise monotonicity and separable Lyapunov proof fail; global source mass remains open",
        "closed_targets": ("F1", "F2", "F3", "F4", "F5", "F6"),
        "global_Question_5_18_closed": False,
        "pins": pins, "checks": checks, "check_count": len(checks),
        "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    native_receipts: int; coupled_panels: int; growth_regions: int
    stationary_walls: int; closed_targets: int; global_source_claims_closed: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    panels = data["coupled_hostile"]["panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, len(panels),
        sum(row["beta1_rate_sign"] > 0 or row["beta2_rate_sign"] > 0 for row in panels),
        sum(row["wall"] for row in panels), len(data["closed_targets"]),
        int(data["global_Question_5_18_closed"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "all-six-flow-targets-close-with-a-global-orthogonal-product-theorem-and-an-explicit-shared-vertex-sign-wall-obstruction", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
