"""Root opening from the actual captured predecessor; no mathematical promotion."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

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
    capture = read("campaign-code/theory385/continuity-prep/predecessor-capture-v1.json")
    assert capture["campaign"] == 385 and not capture["successor_opened"]
    pointer = read("research-frontier-current.json")
    assert pin("research-frontier-current.json") == capture["predecessor_pointer"]
    assert pin("discovery-frontier/commitments-v1.jsonl") == capture["ledger_prefix"]
    old = capture["complete_predecessor_scope"]
    assert pin(old["path"]) == old
    prior_pointer = put("campaign-code/theory385/predecessor-frontier-pointer-v1.json", pointer)
    scope_doc = pin("campaign-code/theory385/root/mathematical-scope-v1.md")
    scope = read(old["path"])
    allocation = dict(required_minimum_fraction="1/4", unit="estimated substantive research and implementation",
        primary_units=34, root_crossline_units=6, fresh_review_units=12, trajectory_units=3,
        blind_units=0.5, successor_design_units=2.5,
        initial_total=58, protected_implementation_units=18.5, initial_fraction="37/116",
        admin_excluded=True, reading_only_excluded=True, unchanged_replay_excluded=True,
        extra_work_reconciliation_required=True, prefer_unconverted_mechanisms=True)
    scope.update(scope_id="theory385-complete-execution-scope-v1", campaign="Theory385",
        campaign_index=385, opening_event_count=capture["ledger_events"],
        opening_prefix={k:capture["ledger_prefix"][k] for k in ("bytes","sha256")},
        execution_status="Complete root-adopted opening; research, review and publication pending",
        root_adopted=True, root_finalization_pending=True, successor_opened=True,
        parent_complete_scope=old, actual_clean_baseline_commit=capture["repository_commit"],
        mathematical_scope=scope_doc, paper_to_execution_allocation=allocation,
        active_goal=capture["enclosing_goal"], goal_complete=False,
        primary_frontier="Extend the actual Theory384 comparison maps under the complete inherited frontier and the root-adopted38-test portfolio; see mathematical_scope for current concrete tests and authority boundaries.")
    scope_pin = put("campaign-code/theory385/execution-scope-v1.json", scope)
    baseline = dict(schema="Theory385CampaignBaseline-v1", campaign=385,
        opening_utc=datetime.now(timezone.utc).isoformat(), automatic_promotions=0,
        repository_commit=capture["repository_commit"],
        clean_tree_observed_before_campaign_writes=True,
        clean_observation="Continuation capture verified committed actual closure, clean tree and stable predecessor before writing; HEAD matched upstream after push.",
        predecessor_capture=pin("campaign-code/theory385/continuity-prep/predecessor-capture-v1.json"),
        actual_predecessor_closure=capture["actual_predecessor_closure"],
        complete_predecessor_scope=old, mathematical_scope=scope_doc,
        counts=capture["counts"], ledger_events=capture["ledger_events"], ledger_prefix=capture["ledger_prefix"],
        chain_goal=capture["enclosing_goal"], goal=capture["enclosing_goal"],
        current_policy=pin("AGENTS.md"), current_search=capture["current_search"],
        current_manual=capture["current_manual"], checked_services=capture["checked_service_prefix"],
        written_atlas=pin("atlas-deltas/theory384/atlas/manifest.json"),
        written_grammar=pin("atlas-deltas/theory384/grammar-manifest.json"),
        coordinates=pin("theory384-coordinate-delta.json"),
        operative_binding_view=scope["operative_binding_view"],
        local_debt_lifecycle=scope["local_debt_lifecycle"],
        residual_decisions=capture["inventory_spec"]["current_adjudication_documents"]["latest_residual_decisions"],
        successor_test_portfolio=capture["inventory_spec"]["current_adjudication_documents"]["latest_successor_test_portfolio"])
    bp = put("theory385-baseline.json", baseline)
    gp = put("theory385-goal-v1.json",dict(schema="Theory385CampaignGoal-v1",ordinal=5,total=5,
        status="active",campaign_scope=scope_doc,enclosing_goal=capture["enclosing_goal"],
        complete_enclosing_goal_on_this_campaign=False,automatic_promotions=0))
    n = capture["next_manifest_version"]
    mp = put(f"discovery-frontier/manifest-v{n}.json",dict(schema=f"ResearchFrontierManifest-v{n}",
        campaign="Theory385", baseline=bp, scope=scope_pin, parent_manifest=capture["previous_frontier_manifest"],
        event_count=capture["ledger_events"],event_prefix=capture["ledger_prefix"],
        parents=capture["counts"]["parents"],operative_facets=capture["counts"]["facets"],
        operative_bindings=capture["counts"]["bindings"],source_actions=capture["counts"]["source_actions"],
        completed_inputs=capture["counts"]["completed_inputs"],
        prior_completed_scoped_clauses=capture["counts"]["new_prior_scoped_clauses"],
        complete_campaign_claimed=False, automatic_promotions=0,
        status="Complete campaign opening; research and publication pending"))
    pointer.update(active_campaign=385,active_campaign_status="opened",active_baseline=bp,
        active_execution_scope=scope_pin,commitment_scope=scope_pin,current_goal=gp,
        frontier_manifest=mp,five_campaign_ordinal=5,campaign_scope_achieved=False,
        goal_complete=False,goal_scope_achieved=False,enclosing_goal_still_active=True,
        historical_theory385_predecessor_pointer=prior_pointer,
        status="Theory384 actual clean closure pushed; Theory385 complete frontier opened. No sixth campaign authorized; complete Theory386 handoff and final chain audit remain required.")
    put("research-frontier-current.json",pointer,mutable=True)
    progress=read("campaign-code/theory381-385/progress-v1.json")
    progress["campaigns"][4].update(status="opening",baseline=bp,execution_scope=scope_pin)
    put("campaign-code/theory381-385/progress-v1.json",progress,mutable=True)
    print(json.dumps(dict(status="OPENED",campaign=385,baseline=bp,scope=scope_pin,goal_complete=False)))

if __name__ == "__main__":
    main()
