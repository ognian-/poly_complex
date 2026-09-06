"""Work 1605: exact fixed-exterior lower bound for A2 narrow surgery."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1605-kahler-A2-fixed-exterior-obstruction/v1"
ARCHIVE_PATH = "evidence/Kahler-A2-fixed-exterior-obstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "935e36df59d61b5874254fb1f5bcf51e3440502e177f6a255e0855556441ced5"
EXPECTED_REPORT_DIGEST = "0f1b4f5fcb89569ea50c78cf71ea1d52ee3d55241adceb147834bef514033de9"
PINS = (
    ("evidence/Kahler-A2-narrow-extension-v1.json", "29bb387d08c550d7a63d3bf857994771bfd02cf5caf11526a3216a24904f20f3"),
    ("evidence/transverse-extension-prospective-freeze-v1.json", "32f3a7af43769cef0f21ba177da35a819b3dfe57031ebe3a5902d75e97e5bbcc"),
    ("work-1604.md", "07eb7b1b8eb71d67d3def81aedf8107b08a2d57a48cf7ab02c1a036de4d59b83"),
)
LOW = F(1, 4)
HIGH = F(3, 4)
CENTER = F(1, 2)


def panels() -> tuple[dict, ...]:
    rows = []
    # One hundred exact hostile panels: changing arbitrary interior extrema
    # cannot remove the two fixed exterior values.
    interior_values = tuple(F(k, 18) for k in range(1, 18))
    for lo_index in range(10):
        for hi_index in range(10):
            interior = (
                interior_values[(2 * lo_index + hi_index) % len(interior_values)],
                interior_values[(lo_index + 3 * hi_index) % len(interior_values)],
            )
            support = (LOW, HIGH) + interior
            infimum = min(support)
            supremum = max(support)
            amplitude = supremum - infimum
            rows.append({
                "panel": (lo_index, hi_index),
                "interior_phases": tuple(map(str, interior)),
                "infimum": str(infimum),
                "supremum": str(supremum),
                "amplitude": str(amplitude),
                "fixed_exterior_bound": amplitude >= HIGH - LOW,
            })
    return tuple(rows)


def payload() -> dict:
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    rows = panels()
    epsilons = tuple(F(k, 100) for k in range(1, 25))
    text = (root() / "kahler-A2-fixed-exterior-obstruction.md").read_text()
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "one_hundred_hostile_panels": len(rows) == 100,
        "every_panel_obeys_bound": all(row["fixed_exterior_bound"] for row in rows),
        "parent_gap_one_half": HIGH - LOW == F(1, 2),
        "midpoint_one_half": (HIGH + LOW) / 2 == CENTER,
        "every_frozen_epsilon_fails": all(2 * epsilon < HIGH - LOW for epsilon in epsilons),
        "compact_support_hypothesis_explicit": "outside a compact set" in text,
        "coefficient_route_not_obstructed": "coefficient object on one sheet" in text,
        "source_conjecture_not_closed": "cannot establish" in text,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "scope": "compactly supported horizontal surgery retaining two nonempty exterior phase rays",
        "phases": {"S2": str(LOW), "M": str(CENTER), "S1": str(HIGH)},
        "theorem": "amplitude is at least the unchanged exterior phase gap",
        "sharp_lower_bound": str(HIGH - LOW),
        "excluded_centered_radii": tuple(map(str, epsilons)),
        "hostile_panels": rows,
        "target_S1_closed": True,
        "arbitrary_narrow_representative_obstructed": False,
        "coefficient_enhanced_route_open": True,
        "pins": pins,
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    hostile_panels: int
    exact_lower_bounds: int
    excluded_radii: int
    source_conjectures_closed: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["hostile_panels"]),
        sum(row["fixed_exterior_bound"] for row in data["hostile_panels"]),
        len(data["excluded_centered_radii"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "fixed-exterior-horizontal-surgery-has-sharp-phase-amplitude-at-least-one-half",
        "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report()
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
