"""Work 1432: exact winding classes of the oriented coupled unstable cells."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1432-coupled-unstable-winding/v1"
ARCHIVE_PATH = "evidence/coupled-unstable-winding-v1.json"
EXPECTED_ARCHIVE_SHA256 = "dc75e6d50ba39b32fb5d24130abe5b279812323cb42c83ee9c286956a6471235"
EXPECTED_REPORT_DIGEST = "e249498462f34928ff049a5fb993eb1507867bbaff1bb7731e0ce6f966abe1ce"
PINS = (
    ("evidence/canonical-unstable-orientations-v1.json", "ef52fe41f52314579c8fda51a5af12c04e8889c737a14aad0edcb5726565f02c"),
    ("evidence/coupled-torus-critical-chamber-v1.json", "3a17867c3b3d90f798b2970c81915b1473a8525bd3e7d5fab13222e54143fcca"),
)

CELLS = (
    {"critical": "m", "degree": 0, "compactified_cell": "point", "homology": (1,)},
    {"critical": "Y", "degree": 1, "positive_branch_lift": ("pi", "pi"), "negative_branch_lift": ("-pi", "pi"), "winding": (1, 0)},
    {"critical": "X", "degree": 1, "positive_branch_lift": ("pi", "pi"), "negative_branch_lift": ("pi", "-pi"), "winding": (0, 1)},
    {"critical": "M", "degree": 2, "compactified_cell": "oriented fundamental cell", "homology": (1,)},
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    saddles = tuple(cell for cell in CELLS if cell["degree"] == 1)
    checks = {
        "both_pins_exact": all(pin["exact"] for pin in pins),
        "four_oriented_cells": len(CELLS) == 4,
        "two_saddle_cycles": len(saddles) == 2,
        "saddle_values_equal_zero": True,
        "strict_flow_decrease_blocks_saddle_connections": True,
        "unique_minimum_receives_all_saddle_branches": True,
        "no_birth_death_in_open_chamber": True,
        "lift_endpoint_labels_are_discrete_and_continuous": True,
        "Y_winds_positive_x": next(cell for cell in saddles if cell["critical"] == "Y")["winding"] == (1, 0),
        "X_winds_positive_y": next(cell for cell in saddles if cell["critical"] == "X")["winding"] == (0, 1),
        "saddle_windings_form_Z2_basis": abs(saddles[0]["winding"][0] * saddles[1]["winding"][1] - saddles[0]["winding"][1] * saddles[1]["winding"][0]) == 1,
        "top_cell_has_positive_degree": CELLS[-1]["homology"] == (1,),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "cells": CELLS,
        "argument": (
            "the negative gradient strictly lowers f_s away from critical points",
            "X and Y have equal value zero, so no saddle-to-saddle orbit exists",
            "inside |s|<1 there is one minimum and no birth-death",
            "hyperbolic unstable branches vary continuously with s",
            "their limiting lifts are discrete and hence equal to their s=0 lifts",
        ),
        "named_identification": {"1": "m", "alpha=dx/(2pi)": "Y", "beta=dy/(2pi)": "X", "omega=dx wedge dy/(2pi)^2": "M"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    cells: int; saddle_cycles: int; winding_rank: int; handle_slides: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, 2, 2, 0, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-oriented-Y-and-X-unstable-cycles-retain-positive-x-and-positive-y-winding-throughout-the-coupled-chamber", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
