#!/usr/bin/env python3
"""Check the actual candidate handoff's conservation, without ledger mutation."""
import argparse
import json
from pathlib import Path
from detour_gate_v1 import all_pins, ROOT

HERE = Path(__file__).resolve().parent


def load(name):
    return json.loads((HERE / name).read_text())


def check(version):
    opening = load("execution-scope-v1.json")
    portfolio = load("inherited-question-portfolio-v1.json")
    handoff = load(f"facet-handoff-candidate-v{version}.json")
    backlog = load(f"discovery-backlog-candidate-v{version}.json")
    scope = load(f"successor-mathematical-scope-candidate-v{version}.json")
    plan = load(f"closure-plan-candidate-v{version}.json")
    effort = load("engineering-effort-v2.json")
    for value in [handoff, backlog, scope, plan, effort]:
        all_pins(ROOT, value)
    assert sum(len(v) for v in handoff["facets"].values()) == 19
    assert set(handoff["facets"]) == set(opening["active_commitment_ids"])
    for cid, rows in handoff["facets"].items():
        old = portfolio["active_commitments"][cid]
        assert len(rows) == len(old["facets"])
        assert {r["facet"] for r in rows} == {r["facet"] for r in old["facets"]}
        assert all(r["substantive_pass"] is True and r["parent_closed"] is False for r in rows)
        active = next(a for a in scope["active"] if a["commitment_id"] == cid)
        assert active["original_question"] == old["question"]
        assert active["original_completion_test"] == old["completion_test"]
        assert active["dependencies"] == old["dependencies"]
        assert active["watch_inputs"] == old["watch_inputs"] and active["watch_lines"] == old["watch_lines"]
        assert plan["attempts"][cid]["outcome"] == "partial"
    assert scope["deferred_commitment_ids"] == opening["deferred_commitment_ids"]
    assert len(scope["deferred_commitment_ids"]) == 275
    assert scope["inherited_deferred_watch_changes"] == opening["inherited_deferred_watch_changes"]
    assert all(6066 in watches for watches in scope["inherited_deferred_watch_changes"].values())
    assert scope["activated_from_deferred_watch_changes"] == {"search-native-policy-migration-437": [6055]}
    assert len(handoff["new_questions_are_existing_facet_refinements"]) == 19
    assert plan["new_questions"] == [] and plan["approved"] is False and plan["adjudicated_by"] != "root"
    assert backlog["total_commitments"] == 492 and backlog["closed_commitments"] == 214
    assert backlog["complete_pending_count"] == 278 and backlog["deferred_execution_credit"] == 0
    assert effort["actual_units"] == sum(r["units"] for r in effort["allocation"]) == 10
    assert effort["implementation_units"] == sum(r["source_implementation_units"] for r in effort["allocation"]) == 1
    if version == 2:
        root_admission = json.loads((ROOT / handoff["root_mathematical_admission"]["path"]).read_text())
        assert root_admission["root_adjudicated"] is True and root_admission["adjudicated_by"] == "root"
        assert all(r["root_admission_pending"] is False for rows in handoff["facets"].values() for r in rows)
    return {"schema": "Theory440ClosureInputSelfcheck-v1", "status": "PASS-ADVISORY-INPUTS",
            "candidate_version": version, "facets": 19, "active": 3, "deferred": 275,
            "new_registrations": 0, "parent_closures": 0, "all_deferred_watch6066": True,
            "archived_operational_watch6055": True, "original_questions_completion_tests_dependencies_and_watches_preserved": True,
            "mathematical_root_admission_bound": version == 2, "closure_root_approval_supplied": False,
            "actual_ledger_suffix_staged": False, "engineering_actual_units": 10,
            "engineering_source_units": 1, "automatic_promotions": 0}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", type=int, choices=[1, 2], default=2)
    args = parser.parse_args()
    print(json.dumps(check(args.version), indent=2, sort_keys=True))
