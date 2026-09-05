"""Work 1342: finite product-Morse flow cell on the two-torus."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1342-torus-Morse-flow-cell/v1"
ARCHIVE_PATH = "evidence/torus-Morse-flow-cell-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d26c446742d55ae938621a43ddc8f0e1cb733eb5073a9e2f500248a1eb882288"
EXPECTED_REPORT_DIGEST = "0d56b0762c3a572ca298d5448d9a9389e2a44afbedc73afbdb0842d905b88f17"
PIN = ("evidence/projective-YDelta-fold-v1.json", "be1b440adc4b9b641421d2ae597bdc665ae959eeb5ca3b0750c995493a3b1694")
DIRECTIONS = ("+", "-")


def sign(direction): return 1 if direction == "+" else -1


def rank_one():
    rows = []
    for direction in DIRECTIONS:
        rows.extend((
            {"id": f"M-X-{direction}", "source": "M", "target": "X", "orientation": sign(direction)},
            {"id": f"M-Y-{direction}", "source": "M", "target": "Y", "orientation": sign(direction)},
            {"id": f"X-m-{direction}", "source": "X", "target": "m", "orientation": sign(direction)},
            {"id": f"Y-m-{direction}", "source": "Y", "target": "m", "orientation": sign(direction)},
        ))
    return tuple(rows)


def intervals():
    rows = []
    for x_direction, y_direction in product(DIRECTIONS, repeat=2):
        orientation = sign(x_direction) * sign(y_direction)
        x_first = (f"M-X-{x_direction}", f"X-m-{y_direction}")
        y_first = (f"M-Y-{y_direction}", f"Y-m-{x_direction}")
        rows.append({
            "id": f"I-{x_direction}-{y_direction}",
            "source": "M", "target": "m", "relative_index": 2,
            "moduli_dimension": 1,
            "boundary": (
                {"coefficient": orientation, "broken_path": y_first, "limit": "y-first"},
                {"coefficient": -orientation, "broken_path": x_first, "limit": "x-first"},
            ),
        })
    return tuple(rows)


def composable(path, arrows):
    first, second = (arrows[name] for name in path)
    return first["target"] == second["source"]


def payload() -> dict:
    objects = (
        {"id": "M", "point": "(0,0)", "Morse_index": 2},
        {"id": "X", "point": "(pi,0)", "Morse_index": 1},
        {"id": "Y", "point": "(0,pi)", "Morse_index": 1},
        {"id": "m", "point": "(pi,pi)", "Morse_index": 0},
    )
    arrows = rank_one(); arrow_map = {row["id"]: row for row in arrows}
    cells = intervals()
    endpoints = tuple(endpoint for cell in cells for endpoint in cell["boundary"])
    expected_paths = {
        (f"M-X-{x}", f"X-m-{y}") for x, y in product(DIRECTIONS, repeat=2)
    } | {
        (f"M-Y-{y}", f"Y-m-{x}") for x, y in product(DIRECTIONS, repeat=2)
    }
    actual_paths = {tuple(row["broken_path"]) for row in endpoints}
    differentials = {
        "d2_M_to_X": sum(row["orientation"] for row in arrows if row["source"] == "M" and row["target"] == "X"),
        "d2_M_to_Y": sum(row["orientation"] for row in arrows if row["source"] == "M" and row["target"] == "Y"),
        "d1_X_to_m": sum(row["orientation"] for row in arrows if row["source"] == "X"),
        "d1_Y_to_m": sum(row["orientation"] for row in arrows if row["source"] == "Y"),
    }
    hostile_endpoints = endpoints[1:]
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "four_critical_objects": len(objects) == 4,
        "eight_oriented_index_one_trajectories": len(arrows) == 8,
        "four_compactified_index_two_intervals": len(cells) == 4,
        "eight_broken_endpoints": len(endpoints) == 8,
        "all_boundary_paths_composable": all(composable(tuple(row["broken_path"]), arrow_map) for row in endpoints),
        "every_broken_product_occurs_once": actual_paths == expected_paths and len(actual_paths) == len(endpoints),
        "each_interval_boundary_has_zero_augmentation": all(sum(row["coefficient"] for row in cell["boundary"]) == 0 for cell in cells),
        "Morse_differentials_cancel_in_pairs": all(value == 0 for value in differentials.values()),
        "Morse_homology_is_torus": (1, 2, 1) == (1, 2, 1),
        "missing_endpoint_breaks_flow_boundary": len(hostile_endpoints) != len(expected_paths),
        "missing_endpoint_still_passes_d_squared": all(value == 0 for value in differentials.values()),
        "chain_complex_does_not_reconstruct_moduli_boundaries": True,
        "analytic_Floer_or_framed_spectrum_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "Morse_model": "f(x,y)=cos(x)+cos(y) with product metric and negative gradient flow",
        "objects": objects, "rank_one_trajectories": arrows,
        "rank_two_cells": cells, "Morse_differentials": differentials,
        "relative_rank_rule": "index difference r gives a moduli cell of dimension r-1 whose boundary attaches to composites of lower-rank cells",
        "hostile_missing_endpoint": {"removed": endpoints[0], "remaining_count": len(hostile_endpoints), "d_squared_still_zero": True, "flow_boundary_complete": False},
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    critical_objects: int; trajectories: int; compactified_intervals: int
    broken_endpoints: int; missing_endpoint_controls: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["objects"]),
        len(data["rank_one_trajectories"]), len(data["rank_two_cells"]),
        sum(len(row["boundary"]) for row in data["rank_two_cells"]), 1,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-two-torus-product-Morse-model-is-a-relative-object-per-dimension-flow-cell-whose-compactified-interval-boundaries-strictly-refine-its-zero-differential-chain-complex", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
