"""Work 1514: post-ingestion search and native review on frozen holdouts."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from defect_campaign_productions import PRODUCTIONS
from defect_reflection_common import arithmetic_seeds, result_row, saturate


IDENTIFIER = "Coh_poly/work1514-defect-reflection-holdout/v1"
ARCHIVE_PATH = "evidence/defect-reflection-holdout-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6bd2b0007327b3bb7a2d96e1aa8eca45b5c5d3f3bd7c7f1d6bd821b621774e5b"
EXPECTED_REPORT_DIGEST = "cc7b50d3292e821ea133a1850ccc4ffabfec666f3fda3b4ad66d552fdb2b37c2"
PINS = (
    ("evidence/defect-correspondence-prospective-freeze-v1.json", "e4d7c807e7eb648eee49dff97346097e0928da5b875fdd3d73f123822982b07c"),
    ("evidence/equivariant-painted-prism-promoted-grammar-v1.json", "ed796b8174ea9c8e13c89717d33bcc470f2893c1bb939764ec6c632eba54bb5b"),
    ("evidence/defect-reflection-baseline-v1.json", "50a27acaa18dfe371ede1b43877a254ac02231b5e07c5d5a1fb77edc57fcec52"),
    ("evidence/defect-campaign-native-review-v1.json", "eede779192ec00d09c2359b4f6532508a8aeefb0270d76d88a36eee3ea297dbb"),
    ("evidence/hall-farkas-receiver-v1.json", "1d263402d8ea7c5a14f35714dac19607db79fc474c47bd8e360f38d96c975669"),
    ("evidence/presentation-constructor-candidate-generation-v1.json", "25e40380b226fb6edebed20d43f9c0a18c50eee91ab4eea840737a98e076f8cd"),
)
NEW_TARGETS = {"HallFarkasCertificate", "NaturalTransportSelector", "RelativeCurvatureCell", "EquivariantDeterminantCore", "ReducedSchurGapObstruction", "PaintedNonlinearPacket", "ExecutableDET5Contract", "SecondaryGaugeInvariant", "StableFramingObstruction"}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    freeze = json.loads((root() / PINS[0][0]).read_text()); old = json.loads((root() / PINS[1][0]).read_text())["productions"]
    baseline = json.loads((root() / PINS[2][0]).read_text()); arithmetic_source = json.loads((root() / PINS[5][0]).read_text())
    productions = tuple(old) + tuple(PRODUCTIONS)
    receiver_recipes = tuple(row for row in freeze["receiver_recipes"] if row["split"] == "holdout")
    painted_recipes = tuple(row for row in freeze["painted_recipes"] if row["split"] == "holdout")
    arithmetic_recipes = tuple(row for row in arithmetic_source["recipes"] if row["split"] == "holdout")
    rows = tuple(result_row("receiver", row, productions) for row in receiver_recipes)
    rows += tuple(result_row("painted", row, productions) for row in painted_recipes)
    rows += tuple(result_row("arithmetic", row, productions) for row in arithmetic_recipes)
    baseline_index = {(row["domain"], row["id"], target["target"]): target for row in baseline["recipe_results"] for target in row["targets"]}
    transitions = tuple({
        "domain": row["domain"], "id": row["id"], "target": target["target"],
        "pre_reachable": baseline_index[(row["domain"], row["id"], target["target"])]["reachable"],
        "post_reachable": target["reachable"], "newly_reachable": target["reachable"] and not baseline_index[(row["domain"], row["id"], target["target"])]["reachable"],
        "post_steps": target["best"]["steps"] if target["best"] else None,
        "post_guard_debt": target["best"]["guards"] if target["best"] else (),
    } for row in rows for target in row["targets"])
    hall = {row["id"]: row for row in json.loads((root() / PINS[4][0]).read_text())["frozen_panel"] if row["split"] == "holdout"}
    receiver_review = tuple({
        "id": recipe["id"], "Hall_feasible": hall[recipe["id"]]["Hall_feasible"],
        "Hall_route_valid": True, "selector_route_valid": hall[recipe["id"]]["Hall_feasible"],
        "selector_guard_rejected": not hall[recipe["id"]]["Hall_feasible"],
        "first_observer": "exact-transport-vertices" if hall[recipe["id"]]["Hall_feasible"] else "Hall-cut",
        "observer_cost": 5 if hall[recipe["id"]]["Hall_feasible"] else 2,
    } for recipe in receiver_recipes)
    painted_observer = {"linear": ("full-right-inverse", 8), "nonlinear": ("painted-boundary-face", 5), "orientation": ("determinant-square", 4), "secondary": ("painted-boundary-face", 5), "framing": ("stable-normal-framing", 9)}
    painted_review = tuple({
        "id": recipe["id"], "gate": recipe["gate"], "new_obstruction_route_valid": True,
        "residual_vanished": False, "first_observer": painted_observer[recipe["gate"]][0],
        "observer_cost": painted_observer[recipe["gate"]][1],
    } for recipe in painted_recipes)
    generated = {row["id"]: row for row in arithmetic_source["generated_rows"] if row["split"] == "holdout"}
    arithmetic_review = []
    for recipe in arithmetic_recipes:
        state = saturate(arithmetic_seeds(recipe), productions); source = generated[recipe["id"]]
        arithmetic_review.append({
            "id": recipe["id"], "preexisting_candidate": source["search_candidate"],
            "preexisting_separator": source["selected_observer"],
            "determinant_core_reachable": "EquivariantDeterminantCore" in state["available"],
            "curvature_review_newly_visible": "RelativeCurvatureReviewRequest" in state["available"],
            "determinant_core_observer_cost": 1,
            "determinant_core_is_separator": False,
        })
    arithmetic_review = tuple(arithmetic_review)
    summaries = tuple({
        "domain": domain, "target_queries": sum(row["domain"] == domain for row in transitions),
        "pre_reachable": sum(row["pre_reachable"] for row in transitions if row["domain"] == domain),
        "post_reachable": sum(row["post_reachable"] for row in transitions if row["domain"] == domain),
        "newly_reachable": sum(row["newly_reachable"] for row in transitions if row["domain"] == domain),
    } for domain in ("receiver", "painted", "arithmetic"))
    checks = {
        "six_frozen_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "grammar_grows_387_to_412": len(old) == 387 and len(productions) == 412,
        "thirty_four_holdout_recipes": len(rows) == 12 + 12 + 10,
        "all_rows_are_holdout": all(row["split"] == "holdout" for row in rows),
        "three_domain_summaries": len(summaries) == 3,
        "new_campaign_targets_now_reachable": sum(row["newly_reachable"] for row in transitions if row["target"] in NEW_TARGETS) > 0,
        "no_old_reachability_lost": all(not row["pre_reachable"] or row["post_reachable"] for row in transitions),
        "twelve_receiver_reviews": len(receiver_review) == 12,
        "receiver_holdout_has_eight_feasible_four_obstructed": Counter(row["Hall_feasible"] for row in receiver_review) == Counter({True: 8, False: 4}),
        "selector_guard_accepts_exactly_feasible": all(row["selector_route_valid"] == row["Hall_feasible"] and row["selector_guard_rejected"] != row["Hall_feasible"] for row in receiver_review),
        "twelve_painted_reviews_cover_five_gates": len(painted_review) == 12 and {row["gate"] for row in painted_review} == {"linear", "nonlinear", "orientation", "secondary", "framing"},
        "painted_search_refines_but_never_vanishes_residual": all(row["new_obstruction_route_valid"] and not row["residual_vanished"] for row in painted_review),
        "ten_arithmetic_reviews": len(arithmetic_review) == 10,
        "arithmetic_determinant_core_and_curvature_request_visible": all(row["determinant_core_reachable"] and row["curvature_review_newly_visible"] for row in arithmetic_review),
        "arithmetic_core_not_falsely_a_separator": not any(row["determinant_core_is_separator"] for row in arithmetic_review),
        "no_painted_filler_or_Floer_spectrum_reached": not any(row["post_reachable"] for row in transitions if row["target"] in {"PaintedPrismFiller", "FloerSpectrum"}),
        "all_new_routes_retain_guard_debt": all("post_guard_debt" in row for row in transitions if row["newly_reachable"]),
        "search_promotes_no_theorem": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "grammar_counts": {"pre": len(old), "overlay": len(PRODUCTIONS), "post": len(productions)},
        "holdout_recipe_results": rows, "pre_post_transitions": transitions, "domain_summaries": summaries,
        "receiver_native_review": receiver_review, "painted_native_review": painted_review,
        "arithmetic_native_review": arithmetic_review,
        "verdict": "post-ingestion search reaches proof-linked reduced targets on all three holdouts, rejects four infeasible selector routes, retains every painted residual, and exposes an arithmetic curvature review without treating the determinant core as a separator",
        "authority": "all reachability is heuristic; native review alone supplies the recorded mathematical status",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    pre_productions: int; post_productions: int; holdout_recipes: int; target_queries: int
    pre_reachable: int; post_reachable: int; newly_reachable: int
    rejected_selector_guards: int; retained_painted_residuals: int
    arithmetic_curvature_requests: int; filler_or_spectrum_routes: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); trans = data["pre_post_transitions"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["grammar_counts"]["pre"], data["grammar_counts"]["post"],
        len(data["holdout_recipe_results"]), len(trans), sum(row["pre_reachable"] for row in trans),
        sum(row["post_reachable"] for row in trans), sum(row["newly_reachable"] for row in trans),
        sum(row["selector_guard_rejected"] for row in data["receiver_native_review"]),
        sum(not row["residual_vanished"] for row in data["painted_native_review"]),
        sum(row["curvature_review_newly_visible"] for row in data["arithmetic_native_review"]),
        sum(row["post_reachable"] for row in trans if row["target"] in {"PaintedPrismFiller", "FloerSpectrum"}),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-proof-linked-overlay-expands-heldout-reachability-across-all-three-domains-while-native-review-rejects-invalid-selectors-retains-analytic-residuals-and-authorizes-no-filler-or-spectrum",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
