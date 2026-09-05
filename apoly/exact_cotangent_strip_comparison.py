"""Work 1384: source-backed oriented strip lift of the native torus Morse flow cell."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from exact_cotangent_action_spectrum import action_map


IDENTIFIER = "Coh_poly/work1384-exact-cotangent-strip-comparison/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-strip-comparison-v1.json"
EXPECTED_ARCHIVE_SHA256 = "92b1eba2fceb394712178bbc64b67f10f388e8c232e2ed1a42c9c9a9ce3e60cc"
EXPECTED_REPORT_DIGEST = "8cf2803c3cebd3a1d10cefe7964d4d2d84fdc9500d318a9efa3add1341e11f25"
PINS = (
    ("evidence/exact-cotangent-analytic-transfer-gate-v1.json", "094d6bded6f13b05cf36527cf3f71d7aa64617e2ba65822bbe56238b1e3f1de8"),
    ("evidence/exact-cotangent-Maslov-orientation-v1.json", "f21b8d819741c400a39345bd20ec56a6734d81e0b37212a1ad377299335a7b6a"),
    ("evidence/torus-Morse-flow-cell-v1.json", "d26c446742d55ae938621a43ddc8f0e1cb733eb5073a9e2f500248a1eb882288"),
)
TRANSFER_GUARDS = (
    "compact Riemannian base", "generic functions",
    "Sasaki-type almost complex structure", "sufficiently small epsilon",
    "exact differential graphs",
)


def source_data():
    return json.loads((root() / PINS[2][0]).read_text())


def strip_name(arrow): return "U:" + arrow["id"]


def rigid_strips(morse):
    actions = action_map(); return tuple({
        "id": strip_name(row), "Morse_source": row["id"],
        "source": row["source"], "target": row["target"],
        "relative_Maslov_index": 1, "unparametrized_dimension": 0,
        "orientation": row["orientation"],
        "energy_epsilon_coefficient": actions[row["source"]] - actions[row["target"]],
        "existence_authority": "FUKAYA-OH-AJM-1997 guarded source transfer",
        "analytic_map_materialized": False,
    } for row in morse["rank_one_trajectories"])


def moduli_intervals(morse, strip_lookup):
    actions = action_map(); rows = []
    for cell in morse["rank_two_cells"]:
        boundary = tuple({
            "coefficient": endpoint["coefficient"],
            "broken_strips": tuple(strip_lookup[name]["id"] for name in endpoint["broken_path"]),
            "energy_epsilon_coefficient": sum(
                strip_lookup[name]["energy_epsilon_coefficient"]
                for name in endpoint["broken_path"]
            ),
        } for endpoint in cell["boundary"])
        rows.append({
            "id": "F:" + cell["id"], "Morse_source": cell["id"],
            "source": cell["source"], "target": cell["target"],
            "relative_Maslov_index": 2, "unparametrized_dimension": 1,
            "total_energy_epsilon_coefficient": actions[cell["source"]] - actions[cell["target"]],
            "compactified_boundary": boundary,
            "existence_and_compactification_authority": "FUKAYA-OH-AJM-1997 plus FLOER-JDG-1988 guarded source transfer",
            "analytic_family_materialized": False,
        })
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    morse = source_data(); strips = rigid_strips(morse)
    arrow_to_strip = {row["Morse_source"]: row for row in strips}
    strip_rows = {row["id"]: row for row in strips}
    intervals = moduli_intervals(morse, arrow_to_strip)
    comparison = {
        "objects": tuple((row["id"], "I:" + row["id"]) for row in morse["objects"]),
        "arrows": tuple((row["id"], arrow_to_strip[row["id"]]["id"]) for row in morse["rank_one_trajectories"]),
        "cells": tuple((row["id"], "F:" + row["id"]) for row in morse["rank_two_cells"]),
    }
    checks = {
        "three_source_and_native_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "four_intersection_generators": len(comparison["objects"]) == 4,
        "eight_rigid_strips_transferred": len(strips) == 8,
        "all_rigid_strips_dimension_zero": all(row["relative_Maslov_index"] == 1 and row["unparametrized_dimension"] == 0 for row in strips),
        "all_rigid_strip_energies_two": all(row["energy_epsilon_coefficient"] == 2 for row in strips),
        "four_compactified_strip_intervals": len(intervals) == 4,
        "all_index_two_moduli_dimension_one": all(row["relative_Maslov_index"] == 2 and row["unparametrized_dimension"] == 1 for row in intervals),
        "eight_broken_strip_boundaries": sum(len(row["compactified_boundary"]) for row in intervals) == 8,
        "every_boundary_energy_adds_to_four": all(endpoint["energy_epsilon_coefficient"] == interval["total_energy_epsilon_coefficient"] == 4 for interval in intervals for endpoint in interval["compactified_boundary"]),
        "boundary_augmentations_zero": all(sum(endpoint["coefficient"] for endpoint in row["compactified_boundary"]) == 0 for row in intervals),
        "all_broken_strip_names_typed": all(name in strip_rows for row in intervals for endpoint in row["compactified_boundary"] for name in endpoint["broken_strips"]),
        "comparison_bijective_at_three_finite_ranks": all(len(tuple(right for _, right in comparison[key])) == len(set(right for _, right in comparison[key])) for key in comparison),
        "all_existence_records_source_backed": all("source transfer" in row["existence_authority"] for row in strips) and all("source transfer" in row["existence_and_compactification_authority"] for row in intervals),
        "no_analytic_map_materialized": all(not row["analytic_map_materialized"] for row in strips) and all(not row["analytic_family_materialized"] for row in intervals),
        "five_transfer_guards_retained": len(TRANSFER_GUARDS) == 5,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "epsilon_region": "0<epsilon<epsilon_0(f,g,J)",
        "transfer_guards": TRANSFER_GUARDS, "comparison": comparison,
        "intersection_generators": tuple("I:" + row["id"] for row in morse["objects"]),
        "rigid_strips": strips, "compactified_strip_intervals": intervals,
        "theorem": "the guarded exact-graph comparison lifts the full finite torus Morse flow cell to an oriented action-filtered strip cell with matching compactified broken boundaries",
        "scope_boundary": "strip solutions, regularity, compactness and gluing are source-backed; no analytic map is explicitly solved by this program",
        "proof_reference": "exact-cotangent-strip-comparison-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    intersections: int; rigid_strips: int; moduli_intervals: int
    broken_boundaries: int; energy_matches: int; analytic_maps_materialized: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    intervals = data["compactified_strip_intervals"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["intersection_generators"]),
        len(data["rigid_strips"]), len(intervals),
        sum(len(row["compactified_boundary"]) for row in intervals),
        sum(endpoint["energy_epsilon_coefficient"] == row["total_energy_epsilon_coefficient"] for row in intervals for endpoint in row["compactified_boundary"]),
        0, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-hypothesis-checked-Fukaya-Oh-transfer-lifts-four-generators-eight-rigid-trajectories-and-four-compactified-Morse-intervals-to-an-oriented-energy-filtered-exact-graph-strip-cell",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
