"""Bounded opening readback. No Source, mathematics, constructors or replay."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess
from opening_inventory_v1 import digest, inventory, pin, walk

ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
PREDECESSOR='planning/after-theory365/scope-v2.json'
OPENING='campaign-code/theory366/execution-scope-v1.json'
BASELINE='theory366-baseline.json'
QUALIFICATION='theory366-opening-qualification-v1.json'
EXPECTED_HEAD='039562861ec27550506721d2eba2b16a821e0649'


def read(path):return json.loads((ROOT/path).read_text())


def verify_pin(ref):
    assert pin(ref['path'])==ref,ref['path']


def main():
    old,new,baseline,qualification=map(read,(PREDECESSOR,OPENING,BASELINE,QUALIFICATION))
    current=read('research-frontier-current.json')
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    tracked_status=subprocess.check_output(['git','status','--porcelain=v1','--untracked-files=no'],cwd=ROOT,text=True)
    assert head==EXPECTED_HEAD==baseline['repository_commit']
    assert baseline['campaign']==366 and baseline['clean_tree_observed_before_agent_opening'] is True
    oldq={q['commitment_id']:q for q in old['questions']}
    newq={q['commitment_id']:q for q in new['questions']}
    assert len(oldq)==len(newq)==63 and oldq==newq, 'A complete original parent record changed at opening'
    assert old['questions']==new['questions'], 'Parent ordering changed at opening'
    assert old['carried_commitment_ids']==new['carried_commitment_ids']
    assert old['must_attempt_commitment_ids']==new['must_attempt_commitment_ids']
    for key in ('current_cp_remaining_operands','current_prym_remaining_operands',
                'current_projector_action_remaining_operands','pending_candidate_current_remaining_operands',
                'retained_pending_cross_line_routes_from_theory365'):
        assert old[key]==new[key],key
    history=new['historical_campaign_metadata']
    for key,value in history.items():assert value==old[key],key
    assert history['clean_campaign_baseline']==old['clean_campaign_baseline']
    assert new['clean_campaign_baseline']==pin(BASELINE)
    assert current['active_campaign']==366 and current['active_baseline']==pin(BASELINE)
    assert current['active_execution_scope']==pin(OPENING)
    assert current['campaign_closure']==pin('theory365-closure-v1.json')
    assert qualification['current_baseline']==pin(BASELINE)
    assert qualification['execution_scope']==pin(OPENING)
    assert qualification['correct_predecessor_closure']==pin('theory365-closure-v1.json')
    assert qualification['historical_scope_baseline']==old['clean_campaign_baseline']
    assert qualification['source_replay_required'] is False
    assert qualification['new_mathematical_producer'] is False
    assert qualification['mathematical_records_and_ledger_unchanged'] is True
    assert current['opening_qualification']==pin(QUALIFICATION)
    assert qualification['original_pointer']==baseline['original_frontier_pointer_snapshot']
    verify_pin(baseline['original_frontier_pointer_snapshot'])
    original_pointer=(ROOT/baseline['original_frontier_pointer_snapshot']['path']).read_bytes()
    committed_pointer=subprocess.check_output(['git','show',EXPECTED_HEAD+':research-frontier-current.json'],cwd=ROOT)
    assert original_pointer==committed_pointer
    original_pointer=json.loads(original_pointer)
    assert original_pointer['campaign_closure']==qualification['historical_closure_pointer']
    for key in ('current_manual','current_search_configuration'):
        assert old[key]==new[key]
        verify_pin(new[key])
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/new['current_manual']['path']).read_bytes()
    assert read('search-current.json')==read(new['current_search_configuration']['path'])
    ledger_ref=baseline['ledger_prefix']
    assert old['opening_prefix']==new['opening_prefix']==ledger_ref
    verify_pin(ledger_ref)
    ledger=(ROOT/ledger_ref['path']).read_bytes()
    events=[json.loads(row) for row in ledger.splitlines() if row]
    assert len(events)==old['opening_event_count']==new['opening_event_count']==baseline['opening_event_count']==707
    _,facets,operative,candidates=inventory(new,pin(OPENING))
    counts=dict(parents=63,facet_ids=len(facets),full_variants=sum(len(f['variants'])for f in facets.values()),
        operative_facet_ids=len(operative),facet_parent_incidences=sum(len(f['parents'])for f in facets.values()),
        operative_parent_facet_incidences=sum(len(v)for v in operative.values()),candidate_packets=len(candidates),
        CP_tests=9,P_tests=9,projector_actions=5,pending_cross_line_routes=2,
        parent_source_context_records=sum(len(q.get('source_context_refs',[]))+len(q.get('historical_source_context_refs',[]))for q in new['questions']))
    assert counts==baseline['inherited_counts']
    assigned=[cid for batch in new['execution_batches']for cid in batch['commitment_ids']]
    assert len(assigned)==len(set(assigned))==63 and set(assigned)==set(oldq)
    advisory=read('campaign-code/theory366/continuity/opening-advisory-packet-v1.json')
    for batch in new['execution_batches']:
        assert batch['commitment_ids']==advisory['recommended_clusters'][batch['name']]['primary_parents']
        assert batch['all_current_facet_interpretations_mandatory'] is True
        verify_pin(batch['advisory_origin'])
    aliases={a for q in new['questions']for a in q.get('source_ids',[])}
    for q in new['questions']:
        available={r['source_id']for key in ('source_context_refs','historical_source_context_refs')for r in q.get(key,[])}
        assert set(q['source_ids'])<=available,q['commitment_id']
    assert len(aliases)==86
    for _,row in walk(new):
        if 'automatic_promotions' in row:assert type(row['automatic_promotions'])is int and row['automatic_promotions']==0
    receipt=dict(schema='Theory366IndependentOpeningReadback-v1',status='PASS',automatic_promotions=0,
        predecessor=pin(PREDECESSOR),opening=pin(OPENING),baseline=pin(BASELINE),qualification=pin(QUALIFICATION),
        current_pointer=pin('research-frontier-current.json'),actual_HEAD=head,
        complete_parent_record_equalities=63,question_order_and_original_tests_actions_unchanged=True,
        counts=counts,ledger_event_count=707,ledger_prefix_unchanged=ledger_ref,
        requested_source_aliases=86,all_aliases_resolve_within_own_parent=True,
        exclusive_parent_assignments={b['name']:len(b['commitment_ids'])for b in new['execution_batches']},
        current_search_documentation_unchanged=True,original_pointer_matches_committed_predecessor=True,
        initial_clean_observation_authority='Root baseline reports an actual empty git status before new opening files/agents. This bounded auditor confirms the committed predecessor HEAD and preserved predecessor records; it does not retrospectively reobserve that earlier status.',
        current_tracked_git_status=tracked_status,
        source_search_constructor_calls=0,mathematical_test_replays=0,global_mutations=0,
        authority='Independent record/metadata readback only; mathematical admissions and campaign completion remain root obligations.')
    with (OWN/'opening-readback-receipt-v1.json').open('x')as h:
        json.dump(receipt,h,sort_keys=True,indent=2);h.write('\n')
    print(json.dumps(dict(status='PASS',counts=counts,receipt=pin(str((OWN/'opening-readback-receipt-v1.json').relative_to(ROOT)))),sort_keys=True))


if __name__=='__main__':main()
