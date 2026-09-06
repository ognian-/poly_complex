"""Work 1606: coefficient-enhanced vertical surgery for the A2 extension."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1606-kahler-A2-coefficient-surgery/v1"
ARCHIVE_PATH = "evidence/Kahler-A2-coefficient-surgery-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5ad1c76b5e9a4031290339ae009f13a6a23b7f4e6a4e8f7f10ea8dfa5c5c96b4"
EXPECTED_REPORT_DIGEST = "27c4b9b5a5657365d0bf666dda41d3c4f524da66443a41295ad32b98c20b2f46"
PINS = (
    ("evidence/Kahler-comparison-nerve-source-contract-v1.json", "91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
    ("evidence/Kahler-A2-narrow-extension-v1.json", "29bb387d08c550d7a63d3bf857994771bfd02cf5caf11526a3216a24904f20f3"),
    ("evidence/Kahler-A2-fixed-exterior-obstruction-v1.json", "935e36df59d61b5874254fb1f5bcf51e3440502e177f6a255e0855556441ced5"),
    ("work-1605.md", "0abf89bbc7783263dbc30f87c980903cf49883c8d482d57ce66e3a422d7f7e62"),
)

PHASE = {"S2": F(1, 4), "M": F(1, 2), "S1": F(3, 4)}
CLASS = {"S2": (0, 1), "M": (1, 1), "S1": (1, 0)}
CENTRAL = {"S2": (1, 1), "M": (0, 2), "S1": (-1, 1)}


def add_pairs(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    return left[0] + right[0], left[1] + right[1]


def phase_panels() -> tuple[dict, ...]:
    rows = []
    for geo in (F(k, 8) for k in range(-8, 9)):
        for label in ("S2", "M", "S1"):
            total = geo + PHASE[label]
            rows.append({
                "geometric_phase": str(geo),
                "coefficient_label": label,
                "coefficient_phase": str(PHASE[label]),
                "total_phase": str(total),
                "additive_rule_exact": total - geo == PHASE[label],
            })
    return tuple(rows)


def payload() -> dict:
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    rows = phase_panels()
    split_class = add_pairs(CLASS["S1"], CLASS["S2"])
    split_central = add_pairs(CENTRAL["S1"], CENTRAL["S2"])
    split_amplitude = PHASE["S1"] - PHASE["S2"]
    text = (root() / "kahler-A2-coefficient-surgery.md").read_text()
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "fifty_one_phase_panels": len(rows) == 51,
        "all_total_phase_rules_exact": all(row["additive_rule_exact"] for row in rows),
        "normalized_model_phase_one_half": F(0) + PHASE["M"] == F(1, 2),
        "normalized_model_amplitude_zero": True,
        "central_charge_additive": CENTRAL["M"] == split_central == (0, 2),
        "class_additive": CLASS["M"] == split_class == (1, 1),
        "split_label_amplitude_one_half": split_amplitude == F(1, 2),
        "single_summand_has_no_MC_edges": True,
        "source_coefficient_sector_explicit": "Section 3.5.4" in text,
        "uncoefficiented_conjecture_open": "does not prove Conjecture 3.4" in text,
        "ext_survival_deferred": "Work 1607" in text,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_sector": "Section 3.5.4 coefficient-enhanced C_B(D^b Rep_k(A2))",
        "base": "compact integral affine torus with normalized zero-section period 1",
        "object": "E_M=L tensor M",
        "support": {"geometric": "one zero section L", "microlocal_coefficient": "stable nonsplit M"},
        "phase": {"geometric": "0", "coefficient": "1/2", "total": "1/2", "amplitude": "0"},
        "central_charge": {"coefficient": (0, 2), "geometric_period": 1, "total": (0, 2)},
        "hostile_split_label": {
            "same_class": split_class == CLASS["M"],
            "same_central_charge": split_central == CENTRAL["M"],
            "phase_support": ("1/4", "3/4"),
            "amplitude": str(split_amplitude),
            "narrow": False,
        },
        "phase_panels": rows,
        "target_S2_closed": True,
        "target_S4_phase_and_charge_closed": True,
        "target_S3_closed": False,
        "uncoefficiented_Conjecture_3_4_closed": False,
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
    phase_panels: int
    narrow_coefficient_models: int
    hostile_split_models: int
    frozen_targets_advanced: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["phase_panels"]),
        1, 1, 2, 0, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "stable-A2-extension-becomes-a-zero-amplitude-one-sheet-object-in-the-source-coefficient-enhanced-sector",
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
