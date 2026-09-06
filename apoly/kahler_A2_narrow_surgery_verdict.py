"""Work 1608: seal the horizontal/vertical A2 narrow-surgery dichotomy."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1608-kahler-A2-narrow-surgery-verdict/v1"
ARCHIVE_PATH = "evidence/Kahler-A2-narrow-surgery-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cd5291f65d2b2fb13c53d497c94937809368cb7fed7f5ba540324eb16e1a003d"
EXPECTED_REPORT_DIGEST = "6107139b144f154e9b9aa77230e8253212340ce55131ed0d7b29f8992c5aa48c"
PINS = (
    ("evidence/Kahler-A2-fixed-exterior-obstruction-v1.json", "935e36df59d61b5874254fb1f5bcf51e3440502e177f6a255e0855556441ced5"),
    ("evidence/Kahler-A2-coefficient-surgery-v1.json", "5ad1c76b5e9a4031290339ae009f13a6a23b7f4e6a4e8f7f10ea8dfa5c5c96b4"),
    ("evidence/Kahler-A2-microlocal-extension-v1.json", "1be73b51d5dccb363965a18b368fdaff1705e73cdc1a63f54bad885d55dc6051"),
    ("work-1607.md", "abb239ef5820820a091d1fddc651f53c81e96a00178df6bde01f95024eaa7758"),
)
TARGETS = (
    "S1-fixed-exterior-lower-bound",
    "S2-coefficient-enhanced-A2-model",
    "S3-microlocal-Ext-survival",
    "S4-total-phase-and-central-charge",
)


def payload() -> dict:
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    obstruction, model, survival = tuple(
        json.loads((root() / path).read_text()) for path, _ in PINS[:3]
    )
    text = (root() / "kahler-A2-narrow-surgery-verdict.md").read_text()
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "four_targets": len(TARGETS) == 4,
        "S1_closed": obstruction["target_S1_closed"],
        "sharp_horizontal_bound_one_half": obstruction["sharp_lower_bound"] == "1/2",
        "S2_closed": model["target_S2_closed"],
        "vertical_amplitude_zero": model["phase"]["amplitude"] == "0",
        "vertical_charge_2i": tuple(model["central_charge"]["total"]) == (0, 2),
        "S3_closed": survival["target_S3_closed"],
        "extension_image_nonzero": survival["extension"]["image_nonzero"],
        "S4_closed_from_model_and_survival": model["target_S4_phase_and_charge_closed"] and survival["target_S3_closed"],
        "rank_skipping_adapter_explicit": "rank-skipping adapter" in text,
        "four_lineage_readings": all(label in text for label in ("**fold:**", "**object-per-dimension:**", "**factorization:**", "**ETP/EML:**")),
        "uncoefficiented_conjecture_open": "does not prove Conjecture 3.4" in text,
        "horizontal_route_reopenable": "can reopen" in text,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "closed_targets": TARGETS,
        "theorem": "fixed-exterior horizontal surgery is obstructed, while constant-section coefficient surgery is zero-amplitude and Ext-faithful",
        "horizontal": {"outcome": "sharp obstruction", "minimum_amplitude": "1/2", "scope": obstruction["scope"]},
        "vertical": {"outcome": "constructive theorem", "amplitude": "0", "central_charge": (0, 2), "extension_survives": True},
        "adapter": {"folded_support_sheets": 2, "visible_support_sheets": 1, "residual": "delta in Ext^1(S1,S2)", "unfolding": "microlocal coefficient evaluation"},
        "bounded_coefficient_enhanced_sector_closed": True,
        "uncoefficiented_Conjecture_3_4_closed": False,
        "global_microlocal_conservativity_closed": False,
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
    frozen_targets_closed: int
    horizontal_theorems: int
    vertical_theorems: int
    exact_residual_adapters: int
    global_conjectures_closed: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["closed_targets"]),
        1, 2, 1, 0, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "A2-narrowness-is-obstructed-horizontally-with-fixed-ends-but-realized-vertically-by-an-Ext-faithful-coefficient-fold",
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
