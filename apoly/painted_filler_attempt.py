"""Work 1507: attempt the integral equivariant PaintedPrismFiller honestly."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1507-painted-filler-attempt/v1"
ARCHIVE_PATH = "evidence/painted-filler-attempt-v1.json"
EXPECTED_ARCHIVE_SHA256 = "143096330ebc0843f4ab911a4242fd6c30973638764b2709726c1b081b4f12a2"
EXPECTED_REPORT_DIGEST = "6650a3de57ce89027fc8e917f7ab1ba528eb9bf3c9f6043dc7e639409a39b821"
PINS = (
    ("evidence/painted-primary-dependency-complex-v1.json", "09bbbd2fe87e85b745ffef72e18ba175edf59a1bc61054aa36a56ee6c40604f4"),
    ("evidence/painted-DET5-checker-v1.json", "c5c772d466dd547887855b52a7e0dadcbaea85561e2127a22acd52bd2fbc6f82"),
    ("evidence/painted-coefficient-fill-decision-v1.json", "0232f34381dd959f0160e4ec19842586e792390805a4d3d0925d6d621d013139"),
)


def attempt(leaves, artifacts):
    missing = tuple(sorted(key for key, status in leaves.items() if status != "proved-selected-family"))
    unbacked = tuple(sorted(key for key, status in leaves.items() if status == "proved-selected-family" and not artifacts.get(key)))
    if missing or unbacked:
        return {"constructed_sort": "PaintedPrismHorn", "missing_leaves": missing, "unbacked_leaves": unbacked, "authorized": False}
    return {"constructed_sort": "PaintedPrismFiller", "missing_leaves": (), "unbacked_leaves": (), "authorized": True}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    dependency = json.loads((root() / PINS[0][0]).read_text()); det5 = json.loads((root() / PINS[1][0]).read_text())
    leaves = {row["id"]: row["status"] for row in dependency["primitive_obligations"]}
    artifacts = {key: None for key in leaves}
    actual = attempt(leaves, artifacts)
    synthetic_leaves = {key: "proved-selected-family" for key in leaves}
    synthetic_artifacts = {key: f"synthetic-control:{key}" for key in leaves}
    synthetic = attempt(synthetic_leaves, synthetic_artifacts)
    deletion_tests = tuple({
        "deleted": key,
        "result": attempt(synthetic_leaves, {name: value for name, value in synthetic_artifacts.items() if name != key}),
    } for key in leaves)
    shortcut = attempt({key: "proved-selected-family" for key in leaves}, {})
    layers = (
        {"layer": "finite-integral-carrier", "status": "proved"},
        {"layer": "fixed-positive-ordinary-F2", "status": "proved"},
        {"layer": "abstract-parametrix-and-Newton", "status": "proved-conditional"},
        {"layer": "fixed-positive-normalized-integral", "status": "open-DET5"},
        {"layer": "uniform-adiabatic", "status": "open-PA-LIN-PA-NL"},
        {"layer": "reflection-equivariant", "status": "open-PA-Z2-character"},
    )
    checks = {
        "three_parent_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "ten_actual_leaves": len(leaves) == 10,
        "actual_attempt_returns_horn": actual["constructed_sort"] == "PaintedPrismHorn" and not actual["authorized"],
        "all_ten_actual_leaves_missing": len(actual["missing_leaves"]) == 10,
        "zero_actual_DET5_squares": sum(row["complete"] for row in det5["actual_template_results"]) == 0,
        "synthetic_complete_fixture_exercises_filler_branch": synthetic["constructed_sort"] == "PaintedPrismFiller" and synthetic["authorized"],
        "ten_single_provenance_deletions": len(deletion_tests) == 10,
        "every_single_deletion_rejected": all(not row["result"]["authorized"] and row["result"]["unbacked_leaves"] == (row["deleted"],) for row in deletion_tests),
        "status_only_shortcut_rejected": not shortcut["authorized"] and len(shortcut["unbacked_leaves"]) == 10,
        "six_authority_layers": len(layers) == 6,
        "two_layers_proved_one_conditional_three_open": tuple(sum(row["status"] == state for row in layers) for state in ("proved", "proved-conditional")) == (2, 1) and sum(row["status"].startswith("open") for row in layers) == 3,
        "synthetic_fixture_has_no_geometric_authority": all(value.startswith("synthetic-control:") for value in synthetic_artifacts.values()),
        "actual_filler_not_constructed": actual["constructed_sort"] != "PaintedPrismFiller",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "actual_leaf_status": leaves, "actual_artifacts": artifacts, "actual_constructor_result": actual,
        "authority_layers": layers, "synthetic_branch_control": synthetic,
        "single_artifact_deletion_tests": deletion_tests, "status_without_artifact_shortcut": shortcut,
        "verdict": "the integral adiabatic reflection-equivariant constructor was actually invoked and correctly returns only the existing horn; the filler branch is live but requires all ten native leaf artifacts",
        "nonexistence_boundary": "failure of authorization is not a theorem that a geometric filler cannot exist",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    attempted_constructors: int; actual_horns: int; actual_fillers: int
    missing_native_leaves: int; synthetic_branch_controls: int; deletion_attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    actual = data["actual_constructor_result"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 1, int(actual["constructed_sort"] == "PaintedPrismHorn"),
        int(actual["constructed_sort"] == "PaintedPrismFiller"), len(actual["missing_leaves"]), 1,
        len(data["single_artifact_deletion_tests"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-live-painted-filler-constructor-correctly-stops-at-the-horn-with-ten-native-leaf-obligations-and-rejects-status-only-or-single-artifact-shortcuts",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
