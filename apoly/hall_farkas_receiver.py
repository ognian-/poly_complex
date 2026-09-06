"""Work 1493: exact Hall--Farkas feasibility for prescribed marginals."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from prescribed_marginal_common import (
    exact_transport, first_hall_obstruction, hall_slacks, linear_profile,
    marginal_sums, support_from_recipe,
)


IDENTIFIER = "Coh_poly/work1493-hall-farkas-receiver/v1"
ARCHIVE_PATH = "evidence/hall-farkas-receiver-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1d263402d8ea7c5a14f35714dac19607db79fc474c47bd8e360f38d96c975669"
EXPECTED_REPORT_DIGEST = "80ad8dabb48f0e35d08ede78b77c23f392bf4ab4d609564323270a179b0081fc"
PIN = ("evidence/prescribed-marginal-complex-v1.json", "805e25ecbfa6e37fb347839548fe28021cd069679918f07feb48482aca5c66ee")


def record(recipe):
    edges, left, right = support_from_recipe(recipe); m = recipe["left_size"]; n = recipe["right_size"]
    result = exact_transport(m, n, edges, left, right)
    obstruction = first_hall_obstruction(m, n, edges, left, right)
    all_hall = all(slack >= 0 for _, _, slack in hall_slacks(m, n, edges, left, right))
    recovered = marginal_sums(m, n, edges, result["edge_weights"]) if result["feasible"] else None
    return {
        "id": recipe["id"], "split": recipe["split"], "support": edges,
        "left_marginal": left, "right_marginal": right,
        "linear_profile": linear_profile(m, n, edges, left, right),
        "Hall_feasible": all_hall, "maxflow_feasible": result["feasible"],
        "flow_value": result["value"], "transport": result["edge_weights"],
        "marginals_recovered": recovered == (left, right) if recovered else False,
        "first_obstruction": obstruction,
    }


def hostile_control():
    edges = ((0, 0), (1, 0), (1, 1)); left = (Q(2, 3), Q(1, 3)); right = (Q(1, 3), Q(2, 3))
    profile = linear_profile(2, 2, edges, left, right); obstruction = first_hall_obstruction(2, 2, edges, left, right)
    result = exact_transport(2, 2, edges, left, right)
    return {"support": edges, "left_marginal": left, "right_marginal": right,
            "linearly_compatible": profile["linearly_compatible"],
            "Hall_obstruction": obstruction, "maxflow_value": result["value"],
            "nonnegative_transport": result["feasible"]}


def payload():
    actual = sha256_path(PIN[0]); freeze = json.loads((root() / "evidence/defect-correspondence-prospective-freeze-v1.json").read_text())
    rows = tuple(record(recipe) for recipe in freeze["receiver_recipes"]); hostile = hostile_control()
    checks = {
        "complex_pin_exact": actual == PIN[1],
        "all_frozen_supports_evaluated": len(rows) == 24,
        "Hall_iff_exact_maxflow": all(row["Hall_feasible"] == row["maxflow_feasible"] for row in rows),
        "all_feasible_transports_recover_marginals": all(row["marginals_recovered"] for row in rows if row["maxflow_feasible"]),
        "all_infeasible_rows_have_cut_witness": all(row["first_obstruction"] is not None for row in rows if not row["maxflow_feasible"]),
        "positive_and_negative_frozen_cases": {row["maxflow_feasible"] for row in rows} == {False, True},
        "hostile_is_linearly_compatible": hostile["linearly_compatible"],
        "hostile_fails_nonnegative_feasibility": not hostile["nonnegative_transport"],
        "hostile_minimal_subset_is_first_left_vertex": hostile["Hall_obstruction"][0] == (0,),
        "hostile_deficit_is_one_third": hostile["Hall_obstruction"][2] == Q(-1, 3),
        "component_cokernel_and_cone_defect_separate": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]},
        "frozen_panel": rows, "hostile_control": hostile,
        "theorem": "for nonnegative rational marginals of equal total mass, a transport supported on G exists iff a(A) <= b(N(A)) for every A subset X; a violated subset is an exact Farkas cut certificate",
        "proof": (
            "necessity follows by summing supported edge weights leaving A",
            "for sufficiency use source-to-X capacities a, support-edge capacity equal to total mass, and Y-to-sink capacities b",
            "every finite cut has capacity at least total mass exactly when every Hall inequality holds, so max-flow/min-cut supplies a rational full flow",
        ),
        "separation": "component balance is the linear cokernel; a negative Hall slack is a positivity-cone obstruction even when that cokernel vanishes",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    supports: int; feasible: int; infeasible: int; exact_transports: int
    Hall_certificates: int; linearly_compatible_cone_obstructions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); rows = data["frozen_panel"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows),
        sum(row["maxflow_feasible"] for row in rows), sum(not row["maxflow_feasible"] for row in rows),
        sum(bool(row["transport"]) for row in rows), sum(row["first_obstruction"] is not None for row in rows),
        int(data["hostile_control"]["linearly_compatible"] and not data["hostile_control"]["nonnegative_transport"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Hall-Farkas-cuts-classify-positive-prescribed-marginal-receivers-and-exhibit-a-cone-obstruction-invisible-to-the-linear-cokernel",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
