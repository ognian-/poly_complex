"""Root adoption of the complete extended scope; no mathematical promotion."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import runpy
import subprocess

ROOT=Path(__file__).resolve().parents[3]

def read(path):return json.loads((ROOT/path).read_bytes())
def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def put(path,obj,mutable=False):
    p=ROOT/path
    assert mutable or not p.exists(),path
    raw=(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    assert len(raw)<100_000_000,path
    p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw)
    return pin(path)

def main():
    cp='campaign-code/theory387/continuity-prep/predecessor-capture-v2.json'
    c=read(cp)
    assert c['campaign']==387 and c['previous_campaign']==386
    assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()==c['repository_commit']
    old_pointer=read('research-frontier-current.json')
    assert pin('research-frontier-current.json')['sha256']==c['predecessor_pointer']['sha256']
    raw=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes()
    assert pin('discovery-frontier/commitments-v1.jsonl')==c['ledger_prefix']
    h=c['historical_closed_ledger_prefix']
    assert sha256(raw[:h['bytes']]).hexdigest()==h['sha256']
    suffix=[json.loads(x) for x in raw[h['bytes']:].splitlines()]
    assert suffix==c['discussion_extension']['exact_suffix_events']
    assert len(suffix)==1 and suffix[0]['sequence']==2117
    goal=pin('theory387-goal-v1.json')
    assert read(goal['path'])['goal']['status']=='active' and goal==c['campaign_goal']
    overlay=read('campaign-code/theory387/continuity-prep/extended-scope-overlay-v2.json')
    scope=read(overlay['candidate_full_scope']['path'])
    assert pin(overlay['candidate_full_scope']['path'])==overlay['candidate_full_scope']
    assert scope['questions']==read(c['complete_predecessor_scope']['path'])['questions']
    assignment=pin('campaign-code/theory387/continuity-prep/complete-assignment-v1.json')
    alloc=dict(required_minimum_fraction='1/4',unit='estimated substantive research and implementation',
        initial_total=84,protected_implementation_units=30,
        lanes=[dict(lane=k,substantive=t,implementation=i) for k,t,i in
            [('integral-history',16,7),('geometry',20,8),('analytic',18,7),
             ('root-metric-and-adjudication',12,4),('fresh-independent-reviews',10,4),
             ('runtime-trajectory-halo-synthesis',8,0)]],
        concurrent_effort_counted_separately=True,admin_excluded=True,
        reading_only_excluded=True,unchanged_replay_excluded=True,extra_work_reconciliation_required=True)
    blind=pin('campaign-code/theory387/blind/seal-v1.json')
    assert read(blind['path'])['all_four_standing_clients']
    scope.update(scope_id='theory387-complete-execution-scope-v1',campaign='Theory387',campaign_index=387,
        successor_campaign=388,root_adopted=True,root_finalization_pending=True,
        successor_opened=True,active_goal=goal,campaign_goal=goal,campaign_goal_status='active',
        goal_complete=False,goal_scope_achieved=False,requested_campaign_count=1,
        execution_status='Complete extended root-adopted opening; research, review and publication underway',
        primary_frontier=overlay['primary_frontier'],mathematical_scope=overlay['mathematical_scope'],
        paper_to_execution_allocation=alloc,blind_packet=blind,
        parent_complete_scope=c['complete_predecessor_scope'],actual_clean_baseline_commit=c['repository_commit'],
        opening_event_count=c['ledger_events'],opening_prefix={k:c['ledger_prefix'][k] for k in ['bytes','sha256']},
        theory387_complete_assignment=assignment,
        theory387_discussion_integration=dict(status='root-adopted-complete',supplements=c['accepted_discussion_supplements'],
            exact_suffix_event=2117,all54_tests_preserved=True,all_three_metric_tests_required=True),
        current_search_configuration=c['current_search'],current_manual=c['current_manual'])
    api=runpy.run_path(str(ROOT/'apoly/research_commitments.py'))
    events=[json.loads(x) for x in raw.splitlines()]
    api['validate_scope'](events,scope,raw)
    scope_pin=put('campaign-code/theory387/execution-scope-v1.json',scope)
    baseline=dict(schema='Theory387CampaignBaseline-v1',campaign=387,automatic_promotions=0,
        opening_utc=datetime.now(timezone.utc).isoformat(),repository_commit=c['repository_commit'],
        clean_tree_observed_before_campaign_writes=True,
        clean_observation='Root observed empty git status and exact HEAD at turn start; prior turn verified this commit pushed and upstream-equal. Baseline pin precedes research; this aggregate opening follows fresh blind/prospective preparation.',
        predecessor_capture=pin(cp),actual_predecessor_closure=c['actual_predecessor_closure'],
        complete_predecessor_scope=c['complete_predecessor_scope'],counts=c['counts'],
        ledger_events=c['ledger_events'],ledger_prefix=c['ledger_prefix'],
        historical_closed_ledger_prefix=c['historical_closed_ledger_prefix'],
        accepted_discussion_supplements=c['accepted_discussion_supplements'],goal=goal,
        mathematical_scope=overlay['mathematical_scope'],complete_assignment=assignment,blind_seal=blind,
        current_policy=pin('AGENTS.md'),current_search=c['current_search'],current_manual=c['current_manual'],
        checked_services=c['checked_service_prefix'],written_atlas=pin('atlas-deltas/theory386/atlas/manifest.json'),
        written_grammar=pin('atlas-deltas/theory386/grammar-manifest.json'),coordinates=pin('theory386-coordinate-delta.json'),
        operative_binding_view=scope['operative_binding_view'],local_debt_lifecycle=scope['local_debt_lifecycle'],
        residual_decisions=c['inventory_spec']['current_adjudication_documents']['latest_residual_decisions'],
        successor_test_portfolio=c['inventory_spec']['current_adjudication_documents']['latest_successor_test_portfolio'])
    bp=put('theory387-baseline.json',baseline)
    manifest=put('discovery-frontier/manifest-v54.json',dict(schema='ResearchFrontierManifest-v54',campaign='Theory387',
        baseline=bp,scope=scope_pin,parent_manifest=c['previous_frontier_manifest'],
        event_count=c['ledger_events'],event_prefix=c['ledger_prefix'],parents=63,operative_facets=556,
        operative_bindings=2290,source_actions=46,completed_inputs=94,prior_completed_scoped_clauses=48,
        complete_campaign_claimed=False,automatic_promotions=0,status='Complete extended opening; research and publication pending'))
    prior_pointer=put('campaign-code/theory387/predecessor-frontier-pointer-v1.json',old_pointer)
    for key in ['five_campaign_ordinal','enclosing_goal_still_active','multi_campaign_goal_status']:
        old_pointer.pop(key,None)
    old_pointer.setdefault('incorporated_discussion_supplements',[]).extend(old_pointer.pop('pending_discussion_supplements',[]))
    old_pointer.update(active_campaign=387,active_campaign_status='opened',active_baseline=bp,
        active_execution_scope=scope_pin,commitment_scope=scope_pin,current_goal=goal,active_goal=goal,
        campaign_goal=goal,frontier_manifest=manifest,scope=overlay['mathematical_scope'],
        next_scope_refresh_required=False,campaign_scope_achieved=False,goal_complete=False,goal_scope_achieved=False,
        historical_theory387_predecessor_pointer=prior_pointer,
        status='Theory387 complete extended campaign opened, including all54 inherited tests and three accepted metric refinements. Research/review/publication in progress. Complete Theory388 handoff required; Theory388 execution not authorized.')
    put('research-frontier-current.json',old_pointer,mutable=True)
    print(json.dumps(dict(status='OPENED',campaign=387,scope=scope_pin,baseline=bp,complete_tests=54,metric_refinements=3)))

if __name__=='__main__':main()
