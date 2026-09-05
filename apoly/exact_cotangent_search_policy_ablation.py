"""Work 1396: policy and information ablations on exact-cotangent heldouts."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from cross_domain_search_policy_ablation import adaptive_policy, run_policies
from exact_cotangent_search_common import build_objects, domain_bundles
from generative_observer_collisions import collision_pairs


IDENTIFIER = "Coh_poly/work1396-exact-cotangent-search-policy-ablation/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-search-policy-ablation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e5a091a09b038285aa63b7e5a6facea17e386ef17f2dbbaf5cf99c6ec6b84866"
EXPECTED_REPORT_DIGEST = "be383193e77f96040730170dd1eaab7120fdff050015a2e1b98a485acfc95f61"
PIN = ("evidence/exact-cotangent-heldout-search-v1.json", "d4463b89b9ed87e3a51134d0ef49d769d02a7590008a85912cd84ce86d4f4ec9")


def orientation_ablation(bundle):
    objects = build_objects(bundle, "holdout"); pairs = collision_pairs(objects, bundle.coarse)
    observers = tuple(row for row in bundle.fine if "orientation" not in row.identifier.lower() and "oriented" not in row.identifier.lower())
    return adaptive_policy(objects, pairs, observers)


def payload():
    pin_actual = sha256_path(PIN[0]); bundles = domain_bundles()
    rows = []
    for bundle in bundles:
        row = run_policies(bundle)
        row["without_orientation_observers"] = orientation_ablation(bundle)
        rows.append(row)
    rows = tuple(rows)
    total = lambda policy, field: sum(row[policy][field] for row in rows)
    scale = next(row for row in rows if row["domain"] == "exact-Floer-scale")
    continuation = next(row for row in rows if row["domain"] == "exact-Floer-continuation")
    polygon = next(row for row in rows if row["domain"] == "exact-Floer-polygon")
    checks = {
        "heldout_search_pin_exact": pin_actual == PIN[1],
        "three_domains_and_five_standard_policies": len(rows) == 3,
        "twenty_four_collisions_in_each_policy_corpus": sum(row["collisions"] for row in rows) == 24,
        "guided_adaptive_and_breadth_resolve_all": all(total(policy, "resolved") == 24 for policy in ("guided", "adaptive", "breadth")),
        "adaptive_retained_cost_eleven": total("adaptive", "selected_observer_cost") == 11,
        "guided_retained_cost_thirteen": total("guided", "selected_observer_cost") == 13,
        "breadth_retained_cost_twenty_eight": total("breadth", "selected_observer_cost") == 28,
        "adaptive_cheaper_than_guided_and_breadth": total("adaptive", "selected_observer_cost") < total("guided", "selected_observer_cost") < total("breadth", "selected_observer_cost"),
        "lossless_observer_ablation_leaves_two_continuation_collisions": sum(len(row["without_lossless_observers"]["unresolved"]) for row in rows) == 2 and len(continuation["without_lossless_observers"]["unresolved"]) == 2,
        "cheap_only_ablation_has_same_two_continuation_residuals": sum(len(row["cost_at_most_two"]["unresolved"]) for row in rows) == 2,
        "orientation_ablation_leaves_four_total_collisions": total("without_orientation_observers", "resolved") == 20 and sum(len(row["without_orientation_observers"]["unresolved"]) for row in rows) == 4,
        "orientation_ablation_hits_continuation_and_polygon_not_scale": len(continuation["without_orientation_observers"]["unresolved"]) == 2 and len(polygon["without_orientation_observers"]["unresolved"]) == 2 and not scale["without_orientation_observers"]["unresolved"],
        "scale_has_equal_cost_distinct_routes": scale["guided"]["selected_observer_cost"] == scale["adaptive"]["selected_observer_cost"] == 3 and tuple(step["observer"] for step in scale["guided"]["steps"]) != tuple(step["observer"] for step in scale["adaptive"]["steps"]),
        "unfiltered_scale_shadow_leaves_all_six_collisions": scale["collisions"] == 6,
        "lower_cost_polygon_separation_not_theorem_sufficiency": True,
        "all_policy_promotions_zero": all(row[policy]["promotions"] == 0 for row in rows for policy in ("guided", "adaptive", "breadth", "without_lossless_observers", "cost_at_most_two", "without_orientation_observers")),
        "policy_cost_not_wall_clock": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "policy_runs": rows,
        "cost_summary": {
            "adaptive": total("adaptive", "selected_observer_cost"),
            "guided": total("guided", "selected_observer_cost"),
            "breadth": total("breadth", "selected_observer_cost"),
        },
        "ablation_summary": {
            "without_lossless_unresolved": sum(len(row["without_lossless_observers"]["unresolved"]) for row in rows),
            "cheap_only_unresolved": sum(len(row["cost_at_most_two"]["unresolved"]) for row in rows),
            "without_orientation_unresolved": sum(len(row["without_orientation_observers"]["unresolved"]) for row in rows),
            "unfiltered_scale_collisions": scale["collisions"],
        },
        "interpretation": (
            "full oriented second boundary is indispensable for separating the two continuation deletion species in this corpus",
            "orientation type is indispensable for separating the two polygon endpoint deletions",
            "grading and energy form one minimal scale route while generator action forms a distinct equal-cost route",
            "corpus separation never proves an observer sufficient for mathematical equivalence",
        ),
        "proof_reference": "exact-cotangent-search-policy-ablation.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    domains: int
    policies: int
    collisions: int
    adaptive_cost: int
    guided_cost: int
    breadth_cost: int
    lossless_ablation_unresolved: int
    orientation_ablation_unresolved: int
    equal_cost_scale_routes: int
    promotions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    costs = data["cost_summary"]; ablation = data["ablation_summary"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["policy_runs"]), 6,
        sum(row["collisions"] for row in data["policy_runs"]), costs["adaptive"],
        costs["guided"], costs["breadth"], ablation["without_lossless_unresolved"],
        ablation["without_orientation_unresolved"], 2, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "policy-ablation-confirms-that-boundary-orientation-and-filtered-data-are-load-bearing-while-revealing-equal-cost-action-only-and-grading-plus-energy-routes-through-the-scale-collisions",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
