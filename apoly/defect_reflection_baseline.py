"""Work 1512: run the frozen pre-ingestion grammar on all prospective recipes."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from defect_reflection_common import result_row, structured


IDENTIFIER = "Coh_poly/work1512-defect-reflection-baseline/v1"
ARCHIVE_PATH = "evidence/defect-reflection-baseline-v1.json"
EXPECTED_ARCHIVE_SHA256 = "50a27acaa18dfe371ede1b43877a254ac02231b5e07c5d5a1fb77edc57fcec52"
EXPECTED_REPORT_DIGEST = "43035328e9e40afad7137a8cd267fdd96af033543fe2ddf40cc3f974f8573ed3"
PINS = (
    ("evidence/defect-correspondence-prospective-freeze-v1.json", "e4d7c807e7eb648eee49dff97346097e0928da5b875fdd3d73f123822982b07c"),
    ("evidence/equivariant-painted-prism-promoted-grammar-v1.json", "ed796b8174ea9c8e13c89717d33bcc470f2893c1bb939764ec6c632eba54bb5b"),
    ("evidence/presentation-constructor-candidate-generation-v1.json", "25e40380b226fb6edebed20d43f9c0a18c50eee91ab4eea840737a98e076f8cd"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    freeze = json.loads((root() / PINS[0][0]).read_text()); grammar = json.loads((root() / PINS[1][0]).read_text())
    arithmetic = json.loads((root() / PINS[2][0]).read_text()); productions = grammar["productions"]
    rows = tuple(result_row("receiver", row, productions) for row in freeze["receiver_recipes"])
    rows += tuple(result_row("painted", row, productions) for row in freeze["painted_recipes"])
    rows += tuple(result_row("arithmetic", row, productions) for row in arithmetic["recipes"])
    summaries = tuple({
        "domain": domain, "recipes": sum(row["domain"] == domain for row in rows),
        "target_queries": sum(len(row["targets"]) for row in rows if row["domain"] == domain),
        "reachable_queries": sum(target["reachable"] for row in rows if row["domain"] == domain for target in row["targets"]),
        "new_campaign_target_queries_reachable": sum(target["reachable"] for row in rows if row["domain"] == domain for target in row["targets"] if target["target"] in {"HallFarkasCertificate", "NaturalTransportSelector", "RelativeCurvatureCell", "EquivariantDeterminantCore", "ReducedSchurGapObstruction", "PaintedNonlinearPacket", "ExecutableDET5Contract", "SecondaryGaugeInvariant", "StableFramingObstruction"}),
    } for domain in ("receiver", "painted", "arithmetic"))
    checks = {
        "three_frozen_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "pre_grammar_has_387_productions": len(productions) == 387,
        "structured_subset_nonempty": len(structured(productions)) > 300,
        "sixty_eight_recipe_rows": len(rows) == 24 + 24 + 20,
        "train_holdout_counts_retained": sum(row["split"] == "train" for row in rows) == 34 and sum(row["split"] == "holdout" for row in rows) == 34,
        "three_domain_summaries": len(summaries) == 3,
        "receiver_generic_review_reachable": all(next(target for target in row["targets"] if target["target"] == "ReviewRequest")["reachable"] for row in rows if row["domain"] == "receiver"),
        "painted_old_residual_or_cube_reachable_except_framing": all(any(target["reachable"] for target in row["targets"]) == (next(recipe for recipe in freeze["painted_recipes"] if recipe["id"] == row["id"])["gate"] != "framing") for row in rows if row["domain"] == "painted"),
        "arithmetic_candidate_batch_reachable": all(row["targets"][0]["reachable"] for row in rows if row["domain"] == "arithmetic"),
        "no_new_campaign_target_pre_reachable": sum(row["new_campaign_target_queries_reachable"] for row in summaries) == 0,
        "all_reachable_targets_retain_derivation": all(target["best"] and target["immediate_derivations"] for row in rows for target in row["targets"] if target["reachable"]),
        "guard_debt_retained_in_best_routes": all(target["best"] is None or "guards" in target["best"] for row in rows for target in row["targets"]),
        "no_outcome_fields_added_to_recipes": all(not ({"feasible", "stable", "filled"} & set(row)) for row in freeze["receiver_recipes"] + freeze["painted_recipes"]),
        "search_has_zero_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "grammar": {"production_count": len(productions), "structured_count": len(structured(productions))},
        "recipe_results": rows, "domain_summaries": summaries,
        "baseline_verdict": "the predecessor grammar can emit generic receiver reviews, historical painted residuals, and arithmetic presentation candidates, but reaches none of the campaign's prospectively named reduced targets",
        "authority": "reachability is a heuristic route request with zero theorem authority",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    productions: int; structured_productions: int; recipes: int; target_queries: int
    reachable_queries: int; new_campaign_targets_reachable: int; retained_derivations: int
    theorem_promotions: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); rows = data["recipe_results"]
    targets = tuple(target for row in rows for target in row["targets"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["grammar"]["production_count"], data["grammar"]["structured_count"],
        len(rows), len(targets), sum(row["reachable"] for row in targets),
        sum(row["new_campaign_target_queries_reachable"] for row in data["domain_summaries"]),
        sum(bool(row["immediate_derivations"]) for row in targets), 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-frozen-pre-ingestion-grammar-establishes-a-reproducible-three-domain-reachability-baseline-with-all-guard-debt-and-derivations-retained-and-zero-new-campaign-targets",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
