"""Audit handoff identities, exact pins and role-specific prospective coverage."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json

R=Path(__file__).resolve().parents[3]
O=Path(__file__).resolve().parent

def read(p):
    return json.loads((R/p).read_bytes())

def pin(p):
    b=(R/p).read_bytes()
    return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())

def verify(p):
    assert pin(p['path']) == {k:p[k] for k in ('path','bytes','sha256')},p['path']

def main():
    portfolio=read(str((O/'next-tests-v1.json').relative_to(R)))
    assignment=read(portfolio['whole_view_assignments']['path'])
    verify(portfolio['whole_view_assignments'])
    for p in portfolio['inputs']:
        verify(p)
    for p in portfolio['root_input_roles'].values():
        verify(p)
    for key in ['additive_analytic_source_qualifications','additive_geometry_review_qualifications','special_stein_facet_qualification']:
        verify(portfolio[key])
    bundle=read(portfolio['complete_assignment_bundle']['path'])
    verify(portfolio['complete_assignment_bundle'])
    verify(bundle['inventory'])
    inventory=read(bundle['inventory']['path'])
    verify(assignment['all5307_historical_contexts'])
    context=read(assignment['all5307_historical_contexts']['path'])['contexts']
    operative={(x['commitment_id'],x['facet_id']) for x in inventory['incidences'] if x['operative_assignment_required']}
    done={(x['commitment_id'],x['facet_id']) for x in inventory['incidences'] if x['completed_local_input_only']}
    rows=assignment['operative_binding_assignments']
    assert {(x['commitment_id'],x['facet_id']) for x in rows}==operative
    assert len(rows)==len(operative)==2298
    assert len({x['facet_id'] for x in rows})==557
    assert len(assignment['facet_assignments'])==557
    assert sorted(i for x in assignment['facet_assignments'] for i in x['binding_assignment_indices'])==list(range(2298))
    assert len(assignment['parent_assignments'])==63
    assert len(context)==5307
    assert {(x['commitment_id'],x['facet_id']) for x in assignment['completed_whole_inputs']['assignments']}==done
    assert len(done)==86
    assert all(x['consume_as_input'] for x in assignment['completed_whole_inputs']['assignments'])
    assert len(assignment['source_action_assignments'])==46
    assert sorted(x['inventory_ordinal'] for x in assignment['source_action_assignments'])==list(range(46))
    assert all(x['concrete_changed_source_pass'] and x['precise_missing_producer']['exact_required_input'] and x['proposed_test_context'] for x in assignment['source_action_assignments'])
    assert len({x['concrete_changed_source_pass'] for x in assignment['source_action_assignments']})==46
    assert all(x['concrete_changed_input_pass'] for x in assignment['parent_assignments'])
    assert len({x['concrete_changed_input_pass'] for x in assignment['parent_assignments']})==63
    selected=read(portfolio['root_input_roles']['selected_records']['path'])
    assert selected['root_adjudicated'] and len(selected['records'])==37
    tests=portfolio['tests']
    assert len(tests)==50 and len({x['id'] for x in tests})==50
    assert {i for t in tests for i in t['consumes_record_ids']}=={x['id'] for x in selected['records']}
    oldpin=portfolio['reference_documents']['latest_successor_test_portfolio']
    verify(oldpin)
    old=read(oldpin['path'])
    assert {i for t in tests for i in t['predecessor_test_ids']}=={x['id'] for x in old['tests']}
    assert len(old['tests'])==38
    assert all(t['carries_inherited_test_ids']==t['predecessor_test_ids'] for t in tests)
    assert all(all(t[k] for k in ['experiment','exact_current_guard','cheapest_falsifier','bounded_success','broader_nonclaim','missing_producer_and_reopening_trigger']) for t in tests)
    assert any('cm15' in t['id'] and not t['consumes_record_ids'] for t in tests)
    quals=read(portfolio['additive_analytic_source_qualifications']['path'])['qualifications']
    assert Counter(x['retained_source_action_ordinal'] for x in quals)=={6:97,39:68}
    qset={(x['commitment_id'],x['facet_id']) for x in quals}
    assert {(x['commitment_id'],x['facet_id']) for x in rows if 'additive_source_qualifications' in x}==qset
    # Every source qualification is a direct test context as well as retained data.
    for ordinal in [6,39]:
        targets={tuple((b['commitment_id'],b['facet_id'])) for t in tests if ordinal in t['source_action_ordinals'] for b in t['existing_bindings']}
        assert {(q['commitment_id'],q['facet_id']) for q in quals if q['retained_source_action_ordinal']==ordinal}<=targets
    for x in rows:
        e=inventory['incidences'][x['operative_incidence_index']]
        assert x['all_historical_context_indices']==e['context_indices']
        assert all(0<=i<5307 for i in x['all_historical_context_indices'])
        assert x['current_residual_campaign']==385
    current=read(portfolio['root_input_roles']['complete_coverage']['path'])
    assert current['root_adjudicated']
    assert {(x['commitment_id'],x['facet_id']) for x in current['rows']}==operative
    total=sum(x['substantive'] for x in portfolio['protected_effort']['allocation'])
    protected=sum(x['implementation'] for x in portfolio['protected_effort']['allocation'])
    assert total==64 and protected==22 and protected/total>=.25
    assert not portfolio['pending_root_inputs'] and not portfolio['pending_review_inputs']
    assert portfolio['successor_opened'] is False and portfolio['successor_execution_claimed'] is False
    assert portfolio['automatic_promotions']==assignment['automatic_promotions']==0
    assert all(t['automatic_promotions']==0 and t['status']=='advisory-next-attempt-not-executed' for t in tests)
    audit=dict(schema='Theory385SuccessorIndependentStructureAudit-v1',status='PASS',
        tests=50,inherited_tests=38,consumed_current_clauses=37,parents=63,facets=557,bindings=2298,
        completed_inputs=86,literal_source_actions=46,distinct_literal_changed_passes=46,distinct_parent_passes=63,
        historical_contexts=5307,additive_analytic_qualifications=165,
        cm15_retained_without_candidate_clause=True,root_selected_pin=portfolio['root_input_roles']['selected_records'],
        exact_input_pin_checks=len(portfolio['inputs']),protected_fraction='11/32',
        authority='Structural/pin verification only; mathematical future work has not run.',
        automatic_promotions=0,successor_execution_claimed=False,
        portfolio=pin(str((O/'next-tests-v1.json').relative_to(R))),
        assignment=pin(str((O/'whole-view-assignment-v1.json').relative_to(R))))
    (O/'final-audit-v1.json').write_text(json.dumps(audit,indent=2,sort_keys=True)+'\n')
    print(json.dumps(audit,sort_keys=True))

if __name__=='__main__':
    main()
