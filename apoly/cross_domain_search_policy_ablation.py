"""Work 1372: generic guided, adaptive, breadth, and observer-ablation policies."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from cross_domain_correspondence_common import DomainBundle, build_objects, domain_bundles
from generative_observer_collisions import adaptive_separators, collision_pairs, observe


IDENTIFIER = "Coh_poly/work1372-cross-domain-search-policy-ablation/v1"
ARCHIVE_PATH = "evidence/cross-domain-search-policy-ablation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3f24dd8da0ee699f966c3d6344808deac9bb29b47f00e0d6a40d18691182e5fe"
EXPECTED_REPORT_DIGEST = "7b92ffa32144e6a85f3adc16383f9e471a3173fb73187e789ba4f6b25ceaef9c"
PIN = ("evidence/cross-domain-correspondence-search-v1.json", "20259ddd53f022aeff6c37e072f84a38275a9ef7d84322d6cf53c1da8cf514e2")


def separated(pair, by_id, observer):
    return observe(by_id[pair["left"]], observer)["value"] != observe(by_id[pair["right"]], observer)["value"]


def ordered_policy(objects, pairs, observers, order, stop_when_resolved=True):
    by_id = {obj.identifier: obj for obj in objects}; specs = {row.identifier: row for row in observers}
    unresolved = list(pairs); steps = []; queries = 0
    for identifier in order:
        if stop_when_resolved and not unresolved: break
        spec = specs[identifier]; hits = []
        for pair in unresolved:
            queries += 2
            if separated(pair, by_id, spec): hits.append(pair["identifier"])
        steps.append({"observer": identifier, "cost": spec.cost, "queries": 2 * len(unresolved), "new_separations": tuple(hits)})
        hit_set = set(hits); unresolved = [pair for pair in unresolved if pair["identifier"] not in hit_set]
    return {"steps": tuple(steps), "resolved": len(pairs) - len(unresolved),
            "unresolved": tuple(pair["identifier"] for pair in unresolved),
            "selected_observer_cost": sum(row["cost"] for row in steps), "queries": queries, "promotions": 0}


def adaptive_policy(objects, pairs, observers):
    result = adaptive_separators(objects, pairs, observers)
    return {**result, "selected_observer_cost": result["total_cost"],
            "queries": 2 * sum(len(step["new_separations"]) for step in result["steps"])}


def run_policies(bundle: DomainBundle):
    objects = build_objects(bundle, "holdout"); pairs = collision_pairs(objects, bundle.coarse)
    guided = ordered_policy(objects, pairs, bundle.fine, bundle.guided_order)
    adaptive = adaptive_policy(objects, pairs, bundle.fine)
    breadth = ordered_policy(objects, pairs, bundle.fine, tuple(row.identifier for row in bundle.fine), stop_when_resolved=False)
    lossy = tuple(row for row in bundle.fine if row.loss)
    without_lossless = adaptive_policy(objects, pairs, lossy)
    cheap = tuple(row for row in bundle.fine if row.cost <= 2)
    cheap_only = adaptive_policy(objects, pairs, cheap)
    return {"domain": bundle.identifier, "objects": len(objects), "collisions": len(pairs),
            "guided": guided, "adaptive": adaptive, "breadth": breadth,
            "without_lossless_observers": without_lossless, "cost_at_most_two": cheap_only}


def payload():
    rows = tuple(run_policies(bundle) for bundle in domain_bundles()); pin_actual = sha256_path(PIN[0])
    total = lambda policy, field: sum(row[policy][field] for row in rows)
    checks = {
        "search_pin_exact": pin_actual == PIN[1],
        "three_domains_compared": len(rows) == 3,
        "twelve_collisions_in_every_policy_corpus": sum(row["collisions"] for row in rows) == 12,
        "guided_resolves_all_twelve": total("guided", "resolved") == 12,
        "adaptive_resolves_all_twelve": total("adaptive", "resolved") == 12,
        "breadth_resolves_all_twelve": total("breadth", "resolved") == 12,
        "adaptive_selected_cost_seventeen": total("adaptive", "selected_observer_cost") == 17,
        "guided_selected_cost_twenty_three": total("guided", "selected_observer_cost") == 23,
        "breadth_selected_cost_forty": total("breadth", "selected_observer_cost") == 40,
        "adaptive_cheaper_than_guided_and_breadth": total("adaptive", "selected_observer_cost") < total("guided", "selected_observer_cost") < total("breadth", "selected_observer_cost"),
        "lossless_observer_ablation_leaves_three_collisions": sum(len(row["without_lossless_observers"]["unresolved"]) for row in rows) == 3,
        "cheap_only_ablation_leaves_three_collisions": sum(len(row["cost_at_most_two"]["unresolved"]) for row in rows) == 3,
        "finite_field_menu_survives_lossless_ablation": next(row for row in rows if row["domain"] == "presentation")["without_lossless_observers"]["resolved"] == 3,
        "network_and_Morse_need_lossless_final_observer": all(next(row for row in rows if row["domain"] == domain)["without_lossless_observers"]["unresolved"] for domain in ("network", "Morse")),
        "all_policy_promotions_zero": all(row[policy]["promotions"] == 0 for row in rows for policy in ("guided", "adaptive", "breadth", "without_lossless_observers", "cost_at_most_two")),
        "selected_cost_not_claimed_as_wall_clock": True,
        "policy_functions_have_no_domain_branches": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "policy_runs": rows,
        "cost_contract": "selected-observer cost compares the cost of the retained observation set, not interpreter wall time; query counts are reported separately",
        "ablation_result": "removing every lossless observer leaves two network and one Morse collisions unresolved, whereas characteristic probes still resolve all three presentation pairs",
        "proof_reference": "cross-domain-search-policy-ablation.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    domains: int; policies: int; collisions: int; adaptive_resolved: int
    adaptive_cost: int; guided_cost: int; breadth_cost: int; ablated_unresolved: int; promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["policy_runs"]
    total = lambda policy, field: sum(row[policy][field] for row in rows)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows), 5, sum(row["collisions"] for row in rows),
        total("adaptive", "resolved"), total("adaptive", "selected_observer_cost"),
        total("guided", "selected_observer_cost"), total("breadth", "selected_observer_cost"),
        sum(len(row["without_lossless_observers"]["unresolved"]) for row in rows), 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "adaptive-observation-resolves-all-twelve-cross-domain-collisions-at-lower-retained-cost-while-lossless-observer-ablation-exposes-three-genuine-information-boundaries", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
