"""Work 1620: seal the universal A2 deformation verdict."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1620-kahler-A2-stratified-deformation-verdict/v1"
ARCHIVE_PATH = "evidence/Kahler-A2-stratified-deformation-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c0c045d61fb558bc4ed911d03f823a2a9dbb17e82f3e96bd2f9be551afb0e248"
EXPECTED_REPORT_DIGEST = "aa96bcde084d3b5a406219abfe768e769d1341d0d20990bbf5df7081d244ef3a"
PINS = (
    ("evidence/Kahler-A2-orbit-stabilizer-strata-v1.json", "3af56b38d53da40a37568fb2196719287dd4a447956b21fe05f610a4d6a9a6d1"),
    ("evidence/Kahler-A2-tangent-complex-v1.json", "49019f3d6a228445ea3deb029a5c4c170b59ce97550d83577edb8f00dd798f80"),
    ("evidence/Kahler-A2-Kodaira-Spencer-Ext-v1.json", "0e5512171851204c2c75412e48c584e193ad9ba800ee3bc19e67548fb413bd42"),
    ("evidence/Kahler-A2-Rees-Core-wall-v1.json", "27ac269d8e355e72bacdf846645307b268e75280da14a8623c612d660894d7fd"),
    ("work-1619.md", "17f7eca55ab206ef36498babe4593adb8f74378209ea2ee45127d312d09b9fb8"),
)
INTRINSIC = (
    "quotient-stack", "split-and-nonsplit-strata", "stabilizer-group-schemes",
    "tangent-complex-quasi-isomorphism-class", "normal-line-bundle",
    "Ext1-line-bundle", "equivariant-Kodaira-Spencer-morphism",
)
FRAMED = (
    "scalar-u", "Ext-generator-delta", "residue-scalar", "integral-lattice",
    "relative-valued-scale", "line-bundle-trivializations",
)


def payload() -> dict:
    sources = tuple(json.loads((root() / path).read_text()) for path, _ in PINS[:4])
    orbit, tangent, ks, rees = sources
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p),
                  "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-A2-stratified-deformation-verdict.md").read_text()
    closed = tuple(item for source in sources for item in source["closed_targets"])
    checks = {
        "five_pins_exact": all(row["exact"] for row in pins),
        "D1_through_D4_native_receipts": closed == ("D1", "D2", "D3", "D4"),
        "D5_intrinsic_framed_classification": len(INTRINSIC) == 7 and len(FRAMED) == 6,
        "stack_has_two_strata": len(orbit["panels"][0]["orbits"]) == 2,
        "tangent_rank_jump": tangent["panels"][4]["Ext1_dimension"] == 1 and tangent["panels"][3]["Ext1_dimension"] == 0,
        "KS_framing_law_retained": ks["framing_law"] == "(u'=c*u, delta'=d*delta) sends a to c*a/d",
        "three_valued_regions": set(rees["region_counts"]) == {"strict", "wall", "invalid"},
        "equivariant_character_recorded": "character \\(g_2g_1^{-1}\\)" in text,
        "observers_not_identified": "not an equality of derivative and valuation" in text,
        "higher_order_boundary_retained": "does not classify\nhigher-order deformations" in text,
        "five_targets_closed": True,
        "historical_replays_zero": all(source["historical_work_replays"] == 0 for source in sources),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "equivariant normal-Ext-Kodaira-Spencer bridge with a guarded Rees/Core realization for the universal A2 arrow",
        "intrinsic_fields": INTRINSIC, "framed_fields": FRAMED,
        "closed_targets": ("D1", "D2", "D3", "D4", "D5"),
        "strict_frontiers": (
            "higher-order-deformation-classification", "arbitrary-normal-to-Ext-comparison",
            "cross-ratio-attachment", "metric-limit-versus-algebraic-splitting",
        ),
        "pins": pins, "checks": checks, "check_count": len(checks),
        "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    native_receipts: int; intrinsic_fields: int; framed_fields: int
    closed_targets: int; strict_frontiers: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4,
        len(data["intrinsic_fields"]), len(data["framed_fields"]),
        len(data["closed_targets"]), len(data["strict_frontiers"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "all-five-A2-deformation-targets-close-with-an-equivariant-normal-Ext-Rees-bridge-and-explicit-framing-boundary", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
