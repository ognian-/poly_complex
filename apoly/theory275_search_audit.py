"""Post-run accounting only: cannot rerank, tune, promote or modify traces."""
from collections import defaultdict
import json
from pathlib import Path

from theory275_search import ROOT, sha


def audit(path):
    events = [json.loads(line) for line in Path(path).read_text().splitlines()]
    grouped = defaultdict(list)
    for event in events:
        grouped[event["question"]["id"]].append(event)
    comparisons = []
    for name, rows in grouped.items():
        assert len(rows) == 4
        canonical = lambda obj: json.dumps(obj, sort_keys=True)
        assert len({canonical(row["request"]) for row in rows}) == 1
        assert len({canonical(row["adapters"]) for row in rows}) == 1
        assert len({canonical(row["question"]) for row in rows}) == 1
        for row in rows:
            result = row["result"]
            assert len(result["multi_input"]) <= 4
            assert row["native_checker_calls"] == row["automatic_promotions"] == 0
            for joined in result["multi_input"]:
                assert len(joined["ids"]) == len(set(joined["ids"])) == 2
                assert not joined["forbidden"]
            if row["repaired"]:
                pools = result["role_trace"]["channel_pools"]
                assert all(len(pool) <= 2 for pool in pools)
                overlay_ids = {item["id"] for item in row["overlay"]}
                assert all(sum(rid in pool for pool in pools) <= 1 for rid in overlay_ids)
                for joined in result["multi_input"]:
                    assert [role["position"] for role in joined["ordered_roles"]] == [0, 1]
                    assert joined["ids"] == [role["id"] for role in joined["ordered_roles"]]
        summary = {"question": name, "same_request_and_adapters": True,
                   "first_origin": rows[0]["first_origin"], "arms": []}
        for supplied in (False, True):
            old = next(row for row in rows if row["with_overlay"] == supplied and not row["repaired"])
            new = next(row for row in rows if row["with_overlay"] == supplied and row["repaired"])
            overlay_ids = {item["id"] for item in new["overlay"]}
            ingredient_ids = lambda row: {rid for item in row["result"]["multi_input"]
                                          for rid in item["ids"] if rid not in overlay_ids}
            all_real = lambda row: [item for item in row["result"]["multi_input"]
                                    if not set(item["ids"]) & overlay_ids]
            summary["arms"].append({
                "with_overlay": supplied,
                "inherited_ingredients": sorted(ingredient_ids(old)),
                "repaired_ingredients": sorted(ingredient_ids(new)),
                "new_non_overlay_ids": sorted(ingredient_ids(new) - ingredient_ids(old)),
                "lost_non_overlay_ids": sorted(ingredient_ids(old) - ingredient_ids(new)),
                "inherited_all_real_joins": [item["ids"] for item in all_real(old)],
                "repaired_all_real_joins": [item["ids"] for item in all_real(new)],
                "repaired_all_real_missing": [item["missing"] for item in all_real(new)],
                "authority": "metadata contact, not new mathematics or independent discovery"})
        comparisons.append(summary)
    return {"schema": "Theory275RoleContentAudit-v1", "path": str(Path(path).relative_to(ROOT)),
            "sha256": sha(path), "runs": len(events), "questions": len(grouped),
            "matched_requests_verified": True, "comparisons": comparisons,
            "automatic_promotions": 0, "native_checker_calls": 0}


if __name__ == "__main__":
    print(json.dumps(audit(ROOT / "theory275-search-attempt-001.jsonl"), indent=2, sort_keys=True))
