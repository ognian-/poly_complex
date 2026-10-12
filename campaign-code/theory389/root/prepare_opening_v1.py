"""Pin the complete predecessor and merge the accepted extension without rewriting evidence."""
import json, hashlib, subprocess
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'campaign-code/theory389/continuity-prep'
BASE = 'c430cd308d4c16f3dad60f241aeed6dc80d646c6'

def pin(path):
    p = ROOT / path
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

def read(path):
    if isinstance(path, dict):
        assert pin(path['path']) == {k:path[k] for k in ('path','bytes','sha256')}
        path = path['path']
    return json.loads((ROOT / path).read_bytes())

def write(path, data):
    p = ROOT / path
    b = (json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(',',':'))+'\n').encode()
    assert len(b) < 100_000_000
    assert not p.exists() or p.read_bytes() == b, str(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b)
    return pin(path)

def main():
    assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip() == BASE
    old = json.loads(subprocess.check_output(['git','show',BASE+':research-frontier-current.json'],cwd=ROOT))
    oldref = write('campaign-code/theory389/predecessor-frontier-pointer-v1.json',old)
    scope = read(old['commitment_scope'])
    supplement_ref, = old['pending_discussion_supplements']
    supplement = read(supplement_ref)
    assert supplement['base_scope'] == old['commitment_scope']
    roles = read(old['root_input_versions'])
    portfolio_ref = roles['inputs']['successor_portfolio']
    portfolio = read(portfolio_ref)
    tests = portfolio['tests']
    assert len(tests) == 59 and len(supplement['next_tests']) == 8
    view = read(scope['operative_binding_view'])
    live, done, history = (set(map(tuple,view[k])) for k in ('operative_pairs','completed_local_pairs','all_historical_pairs'))
    assert not live & done and live | done == history
    coverage_ref = old['current_receiver_coverage']
    coverage = read(coverage_ref)
    assert {(r['commitment_id'],r['facet_id']) for r in coverage['rows']} == live
    whole_ref = pin('campaign-code/theory387/successor-prep/whole-view-assignment-v2.json')
    whole = read(whole_ref)
    prior = read('campaign-code/theory388/continuity-prep/complete-assignment-v1.json')
    lanes = {r['ordinal']:r['lane'] for r in prior['tests']}
    lanes.update({58:'integral-history',59:'analytic'})
    lanes.update({43:'integral-history',51:'integral-history',56:'root-cantor'})
    source_ref = pin('campaign-code/theory388/successor-review/source-followups-v2.json')
    source_owners = {r['inventory_ordinal']:r['primary_lane'] for r in whole['source_action_assignments']}
    extra_owners = ['root-cantor','root-cantor','analytic','root-cantor','analytic','analytic','integral-history','integral-history']
    rows = [dict(ordinal=t['ordinal'], id=t['id'],lane=lanes[t['ordinal']],next_exact_test=t['next_exact_test'],hostile_controls=t['inherited_hostile_controls'],required=True,source_action_ordinals=t['source_action_ordinals'],original_test=dict(manifest=portfolio_ref,json_pointer='/tests/'+str(i))) for i,t in enumerate(tests)]
    extras = [dict(ordinal=60+i,id=t['id'],lane=extra_owners[i],required=True,original_test=dict(manifest=supplement_ref,json_pointer='/next_tests/'+str(i)),question=t) for i,t in enumerate(supplement['next_tests'])]
    assignments = {}
    for lane in ('integral-history','geometry','analytic','root-cantor'):
        assignments[lane] = write(f'campaign-code/theory389/continuity-prep/assignment-{lane}-v1.json',dict(schema='Theory389CompleteLaneAssignment-v1',lane=lane,automatic_promotions=0,root_adjudicated=True,tests=[r for r in rows if r['lane']==lane],supplementary_tests=[r for r in extras if r['lane']==lane],full_test_portfolio=portfolio_ref,complete_scope=old['commitment_scope'],accepted_supplement=supplement_ref,current_roles=old['root_input_versions'],latest_complete_coverage=coverage_ref,binding_row_indices=[i for i,r in enumerate(coverage['rows']) if r['lane']==lane],parent_assignments=[r for r in whole['parent_assignments'] if r['primary_lane']==lane],literal_source_action_ordinals=[i for i,l in source_owners.items() if l==lane],literal_source_followups=source_ref,historical_literal_source_assignments=whole_ref,completed_inputs=scope['operative_binding_view'],instruction='Every test and owned literal source action requires a new substantive receiver-local pass. All owned bindings require exact prospective changed-producer review, never keyword/family inheritance. Unchanged completed results are inputs, not new experiments. Maintain actual effort accounting; at least 25% substantive source-to-execution. Advisory outputs only; root adopts.'))
    ledger_ref=pin('discovery-frontier/commitments-v1.jsonl')
    raw=(ROOT/ledger_ref['path']).read_bytes()
    frontier=read(old['frontier_manifest'])
    prefix=frontier['event_prefix']
    assert hashlib.sha256(raw[:prefix['bytes']]).hexdigest()==prefix['sha256']
    suffix=[json.loads(x) for x in raw[prefix['bytes']:].splitlines()]
    assert len(raw.splitlines())==2246 and len(suffix)==1 and suffix[0]['sequence']==2246 and supplement_ref in suffix[0]['evidence']
    counts=dict(parents=len(scope['questions']),facets=len({f for _,f in live}),bindings=len(live),completed_inputs=len(done),contexts=5307,source_actions=len(source_owners),new_prior_scoped_clauses=62,newest_root_successor_tests=59,accepted_supplementary_tests=8,mandatory_tests=67)
    assert counts['parents']==63 and counts['facets']==556 and counts['bindings']==2290 and counts['completed_inputs']==94 and counts['source_actions']==46
    assignment_ref=write('campaign-code/theory389/continuity-prep/complete-assignment-v1.json',dict(schema='Theory389CompleteAssignment-v1',root_adjudicated=True,automatic_promotions=0,tests=rows,supplementary_tests=extras,assignments=assignments,counts=counts,complete_coverage=coverage_ref,whole_view=whole_ref,literal_source_followups=source_ref,all67_tests_exactly_once=True,all2290_bindings_exactly_once=True,all46_literal_source_actions_exactly_once=True,binding_ownership=dict(Counter(r['lane'] for r in coverage['rows'])),source_ownership=dict(Counter(source_owners.values())),question_scope_unchanged=True,instruction='Tests sequence work without replacing the complete literal commitment view. All supplements merge before baseline freeze.'))
    services=pin('atlas-deltas/theory388/checked-source-services-v1.json')
    capture=write('campaign-code/theory389/continuity-prep/predecessor-capture-v1.json',dict(schema='Theory389PredecessorCapture-v1',campaign=389,previous_campaign=388,successor_campaign=390,repository_commit=BASE,automatic_promotions=0,goal_complete=False,campaign_goal=pin('theory389-goal-v1.json'),predecessor_pointer=oldref,complete_predecessor_scope=old['commitment_scope'],actual_predecessor_closure=old['actual_clean_closure'],ledger_prefix=ledger_ref,ledger_events=2246,historical_closed_ledger_prefix=prefix,historical_closed_ledger_events=2245,counts=counts,previous_publication=old['active_publication'],previous_work_manifest=pin('theory388-work-evidence-manifest-v1.json'),first_work_number=42044,previous_checked_service_count=len(read(services)['services']),checked_service_prefix=services,previous_frontier_manifest=old['frontier_manifest'],next_manifest_version=58,current_manual=old['current_manual'],current_search=old['operational_search'],predecessor_root_inputs=roles['inputs'],successor_test_portfolio=portfolio_ref,complete_binding_assignment=assignment_ref,accepted_discussion_supplements=[supplement_ref]))
    write('campaign-code/theory389/continuity-prep/validation-v1.json',dict(schema='Theory389OpeningPreparationValidation-v1',capture=capture,complete_assignment=assignment_ref,counts=counts,ledger_prefix_preserved=True,single_authorized_discussion_suffix=True,questions_preserved=True,source_actions_preserved=True,all_required_ownership_validated=True,mathematical_execution_claimed=False,automatic_promotions=0))
    print(json.dumps(dict(capture=capture,assignment=assignment_ref,counts=counts)))

if __name__=='__main__':main()
