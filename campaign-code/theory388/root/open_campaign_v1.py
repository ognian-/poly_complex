"""Pin and adopt the complete successor without changing mathematical authority."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import runpy
import subprocess

R = Path(__file__).resolve().parents[3]
PREFIX = 'campaign-code/theory388/'
BASE = 'fb440e5f4f9f35795e34fca50454017b72c73062'

def read(path): return json.loads((R/path).read_bytes())
def pin(path):
    raw=(R/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def put(path,obj,mutable=False):
    dest=R/path
    raw=(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    assert len(raw)<100_000_000
    assert mutable or not dest.exists(), path
    dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
    return pin(path)

def main():
    assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==BASE
    pointer=read('research-frontier-current.json')
    assert not pointer.get('pending_discussion_supplements')
    prior_pointer=put(PREFIX+'predecessor-frontier-pointer-v1.json',pointer)
    scope_path='planning/after-theory387/scope-v2.json'
    scope=read(scope_path)
    raw=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes()
    ledger=pin('discovery-frontier/commitments-v1.jsonl')
    events=[json.loads(line) for line in raw.splitlines() if line.strip()]
    assert len(events)==2181 and scope['opening_event_count']==2181
    api=runpy.run_path(str(R/'apoly/research_commitments.py'))
    api['validate_scope'](events,scope,raw)
    tests_path='campaign-code/theory387/root/successor-test-portfolio-v2.json'
    portfolio=read(tests_path)
    assert portfolio['root_adjudicated'] and len(portfolio['tests'])==57
    whole_path='campaign-code/theory387/successor-prep/whole-view-assignment-v2.json'
    whole=read(whole_path)
    assert len(whole['operative_binding_assignments'])==2290
    assert len(whole['source_action_assignments'])==46
    goal=pin('theory388-goal-v1.json')
    assert read(goal['path'])['goal']['status']=='active'
    blind=pin(PREFIX+'blind/seal-v1.json')
    assert read(blind['path'])['all_four_standing_clients']
    counts=dict(parents=63,facets=556,bindings=2290,source_actions=46,contexts=5307,
        completed_inputs=94,new_prior_scoped_clauses=63,newest_root_successor_tests=57)
    roles=read('campaign-code/theory387/root/input-versions-v1.json')['inputs']
    capture=dict(schema='Theory388PredecessorCapture-v1',campaign=388,previous_campaign=387,
        successor_campaign=389,repository_commit=BASE,automatic_promotions=0,goal_complete=False,
        campaign_goal=goal,counts=counts,ledger_events=len(events),ledger_prefix=ledger,
        historical_closed_ledger_events=len(events),historical_closed_ledger_prefix=ledger,
        accepted_discussion_supplements=[],predecessor_pointer=prior_pointer,
        complete_predecessor_scope=pin(scope_path),previous_frontier_manifest=pointer['frontier_manifest'],
        actual_predecessor_closure=pointer['actual_clean_closure'],
        previous_publication=pointer['active_publication'],
        checked_service_prefix=pointer['checked_source_services'],previous_checked_service_count=134,
        current_search=pointer['operational_search'],current_manual=pointer['current_manual'],
        previous_work_manifest=pin('theory387-work-evidence-manifest-v1.json'),
        first_work_number=42033,next_manifest_version=56,
        successor_test_portfolio=pin(tests_path),complete_binding_assignment=pin(whole_path),
        predecessor_root_inputs=roles)
    capture_pin=put(PREFIX+'continuity-prep/predecessor-capture-v1.json',capture)
    assignments=[]
    for row in portfolio['tests']:
        lane=row['primary_lane']
        n=row['ordinal']
        if n in (26,27):lane='integral-history'
        elif n in (31,50,57):lane='geometry'
        elif n in (43,51,56):lane='root'
        assignments.append(dict(ordinal=n,id=row['id'],lane=lane,
            original_test=dict(manifest=pin(tests_path),json_pointer='/tests/'+str(n-1)),
            source_action_ordinals=row['source_action_ordinals'],
            next_exact_test=row['next_exact_test'],hostile_controls=row.get('hostile_controls'),
            required=True))
    assignment=put(PREFIX+'continuity-prep/complete-assignment-v1.json',dict(
        schema='Theory388CompleteAssignment-v1',root_adjudicated=True,automatic_promotions=0,
        tests=assignments,whole_view=pin(whole_path),
        whole_view_admission=pin('campaign-code/theory387/root/successor-whole-view-admission-v1.json'),
        instruction='Every live literal binding and source action is required; test contexts are scheduling and never substitute for receiver-local execution. Lane routing may change without dropping obligations.'))
    allocation=dict(required_minimum_fraction='1/4',unit='estimated substantive task units',
        initial_total=84,protected_implementation_units=30,admin_excluded=True,
        reading_only_excluded=True,unchanged_replay_excluded=True,concurrent_effort_counted_separately=True)
    scope.update(scope_id='theory388-complete-execution-scope-v1',campaign='Theory388',campaign_index=388,
        successor_campaign=389,root_adopted=True,root_finalization_pending=True,
        successor_opened=True,active_goal=goal,campaign_goal=goal,campaign_goal_status='active',
        goal_complete=False,goal_scope_achieved=False,requested_campaign_count=1,
        execution_status='Complete root-adopted opening; discovery, review and publication underway',
        primary_frontier='Actual maps preserving signed incidence, integral periods, metric energy, physical state and cycle realization',
        mathematical_scope=pin(PREFIX+'root/mathematical-scope-v1.md'),
        paper_to_execution_allocation=allocation,blind_packet=blind,
        parent_complete_scope=pin(scope_path),actual_clean_baseline_commit=BASE,
        opening_event_count=len(events),opening_prefix={k:ledger[k] for k in ('bytes','sha256')},
        theory388_complete_assignment=assignment,
        current_search_configuration=capture['current_search'],current_manual=capture['current_manual'])
    api['validate_scope'](events,scope,raw)
    scope_pin=put(PREFIX+'execution-scope-v1.json',scope)
    baseline=dict(schema='Theory388CampaignBaseline-v1',campaign=388,automatic_promotions=0,
        opening_utc=datetime.now(timezone.utc).isoformat(),repository_commit=BASE,
        clean_tree_observed_before_campaign_writes=True,
        clean_observation='Root observed empty git status and exact HEAD before all campaign writes; predecessor final check verified upstream/remote equality.',
        predecessor_capture=capture_pin,actual_predecessor_closure=capture['actual_predecessor_closure'],
        complete_predecessor_scope=pin(scope_path),counts=counts,ledger_events=len(events),ledger_prefix=ledger,
        historical_closed_ledger_prefix=ledger,accepted_discussion_supplements=[],goal=goal,
        mathematical_scope=scope['mathematical_scope'],complete_assignment=assignment,blind_seal=blind,
        current_policy=pin('AGENTS.md'),current_search=capture['current_search'],current_manual=capture['current_manual'],
        checked_services=capture['checked_service_prefix'],written_atlas=pin('atlas-deltas/theory387/atlas/manifest.json'),
        written_grammar=pin('atlas-deltas/theory387/grammar-manifest.json'),coordinates=pin('theory387-coordinate-delta.json'),
        operative_binding_view=scope['operative_binding_view'],local_debt_lifecycle=scope['local_debt_lifecycle'],
        residual_decisions=roles['residual_decisions'],successor_test_portfolio=pin(tests_path))
    bp=put('theory388-baseline.json',baseline)
    manifest=put('discovery-frontier/manifest-v56.json',dict(schema='ResearchFrontierManifest-v56',
        campaign='Theory388',baseline=bp,scope=scope_pin,parent_manifest=capture['previous_frontier_manifest'],
        event_count=len(events),event_prefix=ledger,**counts,
        complete_campaign_claimed=False,automatic_promotions=0,status='Complete opening; research and publication pending'))
    pointer.update(active_campaign=388,active_campaign_status='opened',active_baseline=bp,
        active_execution_scope=scope_pin,commitment_scope=scope_pin,current_goal=goal,active_goal=goal,
        campaign_goal=goal,frontier_manifest=manifest,scope=scope['mathematical_scope'],
        next_scope_refresh_required=False,next_campaign_opened=True,campaign_scope_achieved=False,
        goal_complete=False,goal_scope_achieved=False,enclosing_goal_still_active=True,
        historical_theory388_predecessor_pointer=prior_pointer,
        status='Theory388 complete 57-test campaign opened. Complete Theory389 handoff required; Theory389 execution is outside this goal.',
        validate='python apoly/research_commitments.py validate --scope '+scope_pin['path'])
    put('research-frontier-current.json',pointer,mutable=True)
    print(json.dumps(dict(status='OPENED',campaign=388,scope=scope_pin,baseline=bp,complete_tests=57)))

if __name__=='__main__':main()
