"""Open the complete standalone campaign; do not promote mathematics."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]

def read(path):
    return json.loads((ROOT / path).read_bytes())

def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())

def put(path, obj, mutable=False):
    raw = (json.dumps(obj, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False) + "\n").encode()
    assert len(raw) < 100_000_000
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    assert mutable or not p.exists(), path
    p.write_bytes(raw)
    return pin(path)

def main():
    cp = "campaign-code/theory386/continuity-prep/predecessor-capture-v2.json"
    capture = read(cp)
    assert capture["campaign"] == 386 and capture["successor_campaign"] == 387
    assert not capture["successor_opened"]
    assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip() == capture["repository_commit"]
    pp = capture["predecessor_pointer"]
    current = pin("research-frontier-current.json")
    assert (current["bytes"], current["sha256"]) == (pp["bytes"], pp["sha256"])
    assert pin("discovery-frontier/commitments-v1.jsonl") == capture["ledger_prefix"]
    goal = pin("theory386-goal-v1.json")
    assert capture["campaign_goal"] == goal
    assert read(goal["path"])["goal"]["status"] == "active"
    old = capture["complete_predecessor_scope"]
    assert pin(old["path"]) == old
    pointer = read("research-frontier-current.json")
    prior_pointer = put("campaign-code/theory386/predecessor-frontier-pointer-v1.json", pointer)
    scope_doc = pin("campaign-code/theory386/root/mathematical-scope-v1.md")
    allocation = dict(required_minimum_fraction="1/4", unit="estimated substantive research and implementation",
        initial_total=64, protected_implementation_units=22, initial_fraction="11/32",
        lanes=[dict(lane=k, substantive=t, implementation=i) for k,t,i in
               [("integral-history",12,5),("geometry",15,6),("analytic",12,5),
                ("root-prismatic-and-adjudication",8,3),("fresh-independent-reviews",11,3),
                ("trajectory-runtime-halo-synthesis",6,0)]],
        concurrent_effort_counted_separately=True, admin_excluded=True, reading_only_excluded=True,
        unchanged_replay_excluded=True, extra_work_reconciliation_required=True)
    scope = read(old["path"])
    historical_goal_fields = {}
    for key in ("active_goal", "multi_campaign_goal_status", "multi_campaign_goal", "enclosing_goal", "five_campaign_ordinal", "chain_goal"):
        if key in scope:
            historical_goal_fields[key] = scope.pop(key)
    scope.update(scope_id="theory386-complete-execution-scope-v1", campaign="Theory386",
        campaign_index=386, opening_event_count=capture["ledger_events"],
        opening_prefix={k:capture["ledger_prefix"][k] for k in ("bytes","sha256")},
        execution_status="Complete root-adopted opening; research, review and publication pending",
        root_adopted=True, root_finalization_pending=True, successor_opened=True,
        parent_complete_scope=old, actual_clean_baseline_commit=capture["repository_commit"],
        mathematical_scope=scope_doc, paper_to_execution_allocation=allocation,
        active_goal=goal, goal_complete=False, historical_predecessor_goal_fields=historical_goal_fields,
        primary_frontier="Extend actual Theory385 constructions under the complete conserved frontier and all50 root-adopted successor tests; preserve original receivers and completion tests.")
    scope_pin = put("campaign-code/theory386/execution-scope-v1.json", scope)
    baseline = dict(schema="Theory386CampaignBaseline-v1", campaign=386,
        opening_utc=datetime.now(timezone.utc).isoformat(), automatic_promotions=0,
        repository_commit=capture["repository_commit"], clean_tree_observed_before_campaign_writes=True,
        clean_observation="Root observed empty git status before campaign preparation; subsequent live ls-remote matched1b5bec63bb3a65128ddc6cb0cf6b55350150dac1. Preparation writes occurred after that initial clean observation.",
        predecessor_capture=pin(cp), actual_predecessor_closure=capture["actual_predecessor_closure"],
        complete_predecessor_scope=old, mathematical_scope=scope_doc, counts=capture["counts"],
        ledger_events=capture["ledger_events"], ledger_prefix=capture["ledger_prefix"], goal=goal,
        current_policy=pin("AGENTS.md"), current_search=capture["current_search"],
        current_manual=capture["current_manual"], checked_services=capture["checked_service_prefix"],
        written_atlas=pin("atlas-deltas/theory385/atlas/manifest.json"),
        written_grammar=pin("atlas-deltas/theory385/grammar-manifest.json"),
        coordinates=pin("theory385-coordinate-delta.json"),
        operative_binding_view=scope["operative_binding_view"], local_debt_lifecycle=scope["local_debt_lifecycle"],
        residual_decisions=capture["inventory_spec"]["current_adjudication_documents"]["latest_residual_decisions"],
        successor_test_portfolio=capture["inventory_spec"]["current_adjudication_documents"]["latest_successor_test_portfolio"],
        blind_seal=pin("campaign-code/theory386/blind/seal-v1.json"))
    bp = put("theory386-baseline.json", baseline)
    n = capture["next_manifest_version"]
    mp = put(f"discovery-frontier/manifest-v{n}.json",dict(schema=f"ResearchFrontierManifest-v{n}",
        campaign="Theory386", baseline=bp, scope=scope_pin, parent_manifest=capture["previous_frontier_manifest"],
        event_count=capture["ledger_events"], event_prefix=capture["ledger_prefix"],
        parents=capture["counts"]["parents"], operative_facets=capture["counts"]["facets"],
        operative_bindings=capture["counts"]["bindings"], source_actions=capture["counts"]["source_actions"],
        completed_inputs=capture["counts"]["completed_inputs"], prior_completed_scoped_clauses=37,
        complete_campaign_claimed=False, automatic_promotions=0,
        status="Complete campaign opening; research and publication pending"))
    for key in ("five_campaign_ordinal", "enclosing_goal_still_active", "multi_campaign_goal_status"):
        pointer.pop(key, None)
    pointer.update(active_campaign=386, active_campaign_status="opened", active_baseline=bp,
        active_execution_scope=scope_pin, commitment_scope=scope_pin, current_goal=goal,
        active_goal=goal, frontier_manifest=mp, campaign_scope_achieved=False,
        goal_complete=False, goal_scope_achieved=False,
        historical_theory386_predecessor_pointer=prior_pointer,
        status="Theory385 and its five-campaign chain are complete. Standalone Theory386 complete frontier opened; full Theory387 handoff required, execution not authorized.")
    put("research-frontier-current.json",pointer,mutable=True)
    print(json.dumps(dict(status="OPENED",campaign=386,baseline=bp,scope=scope_pin,goal_complete=False)))

if __name__ == "__main__":
    main()
