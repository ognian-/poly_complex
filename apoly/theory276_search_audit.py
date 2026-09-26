"""Read-only accounting of frozen T276 attempts; emit new advisory audit artifacts."""
from collections import Counter
import json
from pathlib import Path

from atlas_search_driver_v2 import digest
from theory274_search import sha, write_new

ROOT = Path(__file__).resolve().parents[1]


def main():
    attempt_path = ROOT / "theory276-search-attempt-002.json"
    attempt = json.loads(attempt_path.read_text())
    assert attempt["status"] == "completed"
    events_path = attempt_path.with_suffix(".jsonl")
    assert sha(events_path) == attempt["events_sha256"]
    events = [json.loads(line) for line in events_path.read_text().splitlines()]
    design = json.loads((ROOT / "theory276-search-design.json").read_text())
    assert len(events) == len(design["questions"]) * len(design["arms"]) == 21
    for row in events:
        raw = {key: value for key, value in row.items() if key != "event_sha256"}
        assert digest(raw) == row["event_sha256"]
        assert row["automatic_promotions"] == row["native_checker_calls"] == 0
        assert len(row["result"]["portfolio"]) <= 4
        assert row["manual_source_card_budget"] == 1
        if row["arm"] != "current-v3":
            for candidate in row["result"]["join_trace"]["attempted"]:
                assert len(candidate["ids"]) == len(set(candidate["ids"]))
                assert candidate["arity"] <= 3
                assert all(role["id"] == rid for role, rid in zip(candidate["ordered_roles"], candidate["ids"]))
                if row["arm"] == "mixed-arity" and candidate["admissible"]:
                    assert candidate["adapter_cost"] <= row["request"]["max_adapter_cost"]
    outcomes, cards = [], []
    for question in design["questions"]:
        block = [e for e in events if e["question"]["id"] == question["id"]]
        assert {e["arm"] for e in block} == set(design["arms"])
        assert len({digest(e["request"]) for e in block}) == 1
        assert all(e["adapters"] == [] and e["overlay"] == [] for e in block)
        by_arm = {e["arm"]: e for e in block}
        details = {}
        for arm, event in by_arm.items():
            result = event["result"]
            portfolio = result["portfolio"]
            unaries = [tuple(c["ids"]) for c in portfolio if c["arity"] == 1]
            singleton_sections = {rid for c in result["strict"] + result["adapter_relaxed"] for rid in c["ids"]}
            details[arm] = {"portfolio_ids": [c["ids"] for c in portfolio],
                            "portfolio_arities": [c["arity"] for c in portfolio],
                            "duplicate_unary_occurrences": [list(ids) for ids, n in Counter(unaries).items() if n > 1],
                            "singleton_section_ids": sorted(singleton_sections),
                            "full_query_token_cards": sum(not c["missing"] for c in portfolio),
                            "role_complete_cards": sum(c["role_content"]["tier"] == "role-complete" for c in portfolio),
                            "seconds": event["seconds"],
                            "truncated_slices": result["stages"]["coarse_selection"]["truncated_slices"]}
            candidates = [a for a in event["annotations"] if a["section"] == "portfolio"]
            cards.append({"question": question, "arm": arm,
                          "selected": candidates[:1], "manual_budget": 1,
                          "source_review_status": "pending-independent-reader",
                          "cheapest_probe": question["residual"],
                          "promotion": "forbidden; main adjudication only"})
        new = {rid for c in by_arm["mixed-arity"]["result"]["portfolio"] for rid in c["ids"]}
        for baseline in ("current-v3", "t275-matched"):
            result = by_arm[baseline]["result"]
            old_port = {rid for c in result["portfolio"] for rid in c["ids"]}
            old_all = {rid for section in ("strict", "adapter_relaxed", "multi_input")
                       for c in result[section] for rid in c["ids"]}
            details[baseline]["mixed_new_portfolio_ids"] = sorted(new-old_port)
            details[baseline]["mixed_lost_portfolio_ids"] = sorted(old_port-new)
            details[baseline]["mixed_new_vs_all_baseline_sections"] = sorted(new-old_all)
        outcomes.append({"question": question["id"], "fresh": question["fresh"], "arms": details})
    audit = {"schema": "Theory276MixedSearchAudit-v1", "automatic_promotions": 0,
             "attempt": {"path": attempt_path.name, "sha256": sha(attempt_path)},
             "events": {"path": events_path.name, "sha256": sha(events_path)},
             "frozen": {"path": "theory276-search-freeze-002.json", "sha256": sha(ROOT/"theory276-search-freeze-002.json")},
             "event_hash_checks": 21, "same_request_pairs": 7,
             "native_checker_calls": 0, "manual_source_cards_reserved": 21,
             "aggregate_gate": "enforced in mixed policy; exact synthetic controls, primary atlas adapters empty",
             "outcomes": outcomes,
             "retained_failures": ["attempt001 static method dispatch before any result",
                                   "attempt002 duplicated unary portfolio slots for channel-bound versus inherited singletons",
                                   "lexical role-complete does not guarantee receiver relevance or positive semantic polarity"],
             "mathematical_discoveries_authorized": 0,
             "wall_time_is_not_equal_compute": "equal declared budgets, observed elapsed costs retained separately"}
    write_new(ROOT / "theory276-search-audit.json", audit)
    write_new(ROOT / "theory276-search-source-cards.json", {
        "schema": "Theory276IndependentSourceReviewQueue-v1", "automatic_promotions": 0,
        "selection": "first portfolio card in each frozen arm, without outcome-based replacement",
        "event_sha256": sha(events_path), "cards": cards})
    print(json.dumps({"events": len(events), "questions": len(outcomes),
                      "duplicated_unary_arms": sum(bool(d["duplicate_unary_occurrences"])
                                                   for x in outcomes for d in x["arms"].values())}))


if __name__ == "__main__":
    main()
