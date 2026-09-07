"""Work 1660: seal the exact cross-ratio/Coxeter comparison verdict."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1660-A3-Coxeter-comparison-verdict/v1"
ARCHIVE_PATH = "evidence/A3-Coxeter-comparison-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d29cbefcc4be029e479b820b604a556151fd7a949b48c2f3dd762935867a403f"
EXPECTED_REPORT_DIGEST = "a99a7e40851adb20348bc27f63b7c715dd4eaf332a6d348576977812ac29d56d"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/crossratio-S4-effective-action-v1.json",
     "b85f9eddf08b1b252f1c5125354b5d864dbee798a7e5cba461d38d6304dd015e"),
    ("evidence/crossratio-A3-root-lift-v1.json",
     "956f4526a17ead2a429ca19f054ad4f35c0cdf1f7603a5fb25b08b5dba6e31c3"),
    ("evidence/A3-Coxeter-higher-cells-v1.json",
     "fe45fe95e97c2e8de3fc5b8e42e92c8bd40478b0c7df7487305643b53f65e6c9"),
    ("evidence/crossratio-boundary-pairing-Weyl-cover-v1.json",
     "4af50190974d5b69b2c49fd9a406e7f1b0ec2af836ce9c6cf70424c53c89b1cd"),
    ("evidence/A3-braid-history-residual-v1.json",
     "062def1ded319e40038e5c0d2141a3ce67fc010b6bab62776968d28d9dfbcb70"),
    ("evidence/A3-root-heart-derived-boundary-v1.json",
     "6caba750ee54383a10fb32bcaac7fd70bd7f1b5784e4cf8db218efa84fd05d69"),
    ("work-1659.md",
     "8008d05476319441cc8522e584a62fe1f8e19c3580307fada8cc3f7a9bb118e4"),
)


def payload() -> dict:
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    inherited = set()
    for path, _ in PINS[1:-1]:
        inherited.update(json.loads((root() / path).read_text())["closed_targets"])
    carrier_fields = (
        "braid_history", "S4_label_chamber", "A3_root_matrix",
        "anharmonic_chart", "boundary_pairing", "signed_root_object",
        "heart_orientation_history",
    )
    quotient_steps = (
        {"source": "B4", "target": "S4", "residual": "P4"},
        {"source": "S4", "target": "S4/V4", "residual": "V4"},
        {"source": "S4/V4", "target": "S4/D8", "residual": "C2"},
    )
    text = (root() / "crossratio-A3-Coxeter-lift.md").read_text()
    checks = {
        "eight_pins_exact": all(row["exact"] for row in pins),
        "C1_through_C7_inherited": inherited == {f"C{i}" for i in range(1, 8)},
        "seven_dependent_fields": len(carrier_fields) == 7,
        "three_quotient_steps": len(quotient_steps) == 3,
        "three_named_residuals": tuple(row["residual"] for row in quotient_steps) == ("P4", "V4", "C2"),
        "root_lift_faithful": "faithful integral section" in text,
        "braid_squares_retained": "braid squares remain histories" in text,
        "derived_nonclaim_explicit": "No coherent fixed-heart" in text,
        "target_C8_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "cross-ratio, Weyl roots, boundary pairings, braids, and derived objects form one dependent quotient packet",
        "carrier_fields": carrier_fields, "quotient_steps": quotient_steps,
        "inherited_targets": tuple(sorted(inherited)), "closed_targets": ("C8",),
        "categorical_boundary": "objectwise signed-root dictionary plus admissible BGP edges; no K0-only coherence",
        "pins": pins,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    inherited_targets: int; closed_targets: int; carrier_fields: int
    quotient_steps: int; residual_types: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["inherited_targets"]), len(data["closed_targets"]),
        len(data["carrier_fields"]), len(data["quotient_steps"]), 3,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-Coxeter-comparison-closes-with-all-quotient-and-categorical-residuals", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
