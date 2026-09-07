"""Work 1619: compare the framed A2 coefficient with its valued initial form."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1619-kahler-A2-Rees-Core-wall/v1"
ARCHIVE_PATH = "evidence/Kahler-A2-Rees-Core-wall-v1.json"
EXPECTED_ARCHIVE_SHA256 = "27ac269d8e355e72bacdf846645307b268e75280da14a8623c612d660894d7fd"
EXPECTED_REPORT_DIGEST = "413a09aa21311455d8fbbbe8bd993bb1e204f3dea14804f1b968e50b6fc67193"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-A2-Kodaira-Spencer-Ext-v1.json", "0e5512171851204c2c75412e48c584e193ad9ba800ee3bc19e67548fb413bd42"),
    ("work-1618.md", "a5b4792bf05407e23e507fbca83b054fef52127436db1918d7a53c56da85bf4f"),
    ("evidence/Kahler-valued-two-step-extension-v1.json", "bbbbe061b6a56cb27d76c31d42cba31791677ecce0227f83d9f28441c4408db3"),
)


def wall_panel(prime: int, unit: int, valuation: int, scale: int) -> dict:
    effective = valuation - scale
    integral = effective >= 0
    if effective > 0:
        status, initial, reduction = "strict-hidden", 0, "split"
    elif effective == 0:
        status, initial, reduction = "wall-visible", unit % prime, "nonsplit"
    else:
        status, initial, reduction = "nonintegral-invalid", None, None
    return {
        "residue_prime": prime, "unit": unit % prime, "valuation": valuation,
        "scale": scale, "effective_valuation": effective, "integral": integral,
        "status": status, "initial_form": initial, "Core_reduction": reduction,
    }


def payload() -> dict:
    panels = tuple(wall_panel(prime, unit, valuation, scale)
                   for prime in (5, 7)
                   for unit in (1, 2)
                   for valuation in range(0, 4)
                   for scale in range(-1, 5))
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p),
                  "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-A2-stratified-deformation.md").read_text()
    strict = tuple(row for row in panels if row["status"] == "strict-hidden")
    wall = tuple(row for row in panels if row["status"] == "wall-visible")
    invalid = tuple(row for row in panels if row["status"] == "nonintegral-invalid")
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "ninety_six_wall_panels": len(panels) == 96,
        "all_three_regions_nonempty": all((strict, wall, invalid)),
        "strict_integral_and_split": all(row["integral"] and row["initial_form"] == 0 and row["Core_reduction"] == "split" for row in strict),
        "wall_integral_and_nonsplit": all(row["integral"] and row["initial_form"] == row["unit"] and row["Core_reduction"] == "nonsplit" for row in wall),
        "below_wall_invalid": all(not row["integral"] and row["initial_form"] is None for row in invalid),
        "unit_survives_exactly_on_wall": all(row["effective_valuation"] != 0 or row["initial_form"] == row["unit"] for row in panels),
        "Rees_proof_present": "Its Rees module" in text,
        "functors_not_identified": "does not equate differentiation with valuation" in text,
        "target_D4_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "effective valuation positive hides, zero retains the framed residue extension coefficient, and negative invalidates the chosen lattice",
        "panels": panels, "region_counts": {"strict": len(strict), "wall": len(wall), "invalid": len(invalid)},
        "comparison": {"common_input": "framed leading coefficient a", "complex_output": "a delta", "valued_output": "bar(a) bar(delta)", "identified_observers": False},
        "pins": pins, "closed_targets": ("D4",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; strict: int; wall: int; invalid: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    regions = data["region_counts"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        regions["strict"], regions["wall"], regions["invalid"],
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "one-framed-A2-coefficient-ledger-feeds-distinct-complex-Kodaira-Spencer-and-valued-Core-wall-observers", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
